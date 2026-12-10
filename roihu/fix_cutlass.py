#!/usr/bin/env python3
"""
Work around a split install of nvidia-cutlass-dsl in CSC's python-vllm/0.29.0 module on Roihu
(the fix that let Qwen and Gemma run there in November 2026).

nvidia_cutlass_dsl/ exists twice (lib/ has the Python code incl. cutlass/cute, lib64/ is what
Python imports), so `import cutlass.cute` and the CuTe-DSL runtime-library lookup fail. This
builds ONE merged symlink copy of the whole package inside the venv and installs an import hook
so the package is imported from there. Nothing in the module changes.

Run with the venv active:  python3 fix_cutlass.py <venv_dir>
"""
import glob
import os
import shutil
import site
import sys

PKG = "nvidia_cutlass_dsl"


def find_pkg_roots(venv):
    dirs = list(sys.path) + site.getsitepackages()
    for v in ("3.12", "3.11", "3.13"):
        for pre in ("/usr/local/lib", "/usr/local/lib64", "/usr/lib", "/usr/lib64"):
            dirs.append(f"{pre}/python{v}/site-packages")
    merged_root = os.path.realpath(os.path.join(venv, "cutlass_merged"))
    roots = []
    for d in dirs:
        p = os.path.join(d, PKG)
        if not os.path.isdir(p):
            continue
        rp = os.path.realpath(p)
        if rp.startswith(merged_root) or rp in roots:
            continue
        roots.append(rp)
    return roots


def merge(srcs, dst, stats):
    os.makedirs(dst, exist_ok=True)
    names = {}
    for s in srcs:
        for n in os.listdir(s):
            if n == "__pycache__":
                continue
            names.setdefault(n, []).append(os.path.join(s, n))
    for n, paths in names.items():
        target = os.path.join(dst, n)
        dirs = [p for p in paths if os.path.isdir(p)]
        if len(dirs) > 1:
            merge(dirs, target, stats)
        else:
            src = dirs[0] if dirs else paths[0]
            if len(paths) > 1 and not dirs:
                stats["dup_files"] += 1
            os.symlink(src, target)
            stats["links"] += 1


def main():
    venv = os.path.abspath(sys.argv[1])
    roots = find_pkg_roots(venv)
    print(f"{PKG} folders found: {len(roots)}")
    for r in roots:
        print(f"    {r} | has cute: {os.path.isdir(os.path.join(r, 'dsl_packages', 'cutlass', 'cute'))}")
    if not roots:
        print(f"{PKG} not found: nothing to fix (fine if this vLLM build does not use CuTe DSL)")
        return
    roots.sort(key=lambda r: not os.path.isdir(os.path.join(r, "dsl_packages", "cutlass", "cute")))
    merged_root = os.path.join(venv, "cutlass_merged")
    if os.path.lexists(merged_root):
        shutil.rmtree(merged_root)
    merged_pkg = os.path.join(merged_root, PKG)
    stats = {"links": 0, "dup_files": 0}
    merge(roots, merged_pkg, stats)
    dsl = os.path.join(merged_pkg, "dsl_packages")
    print(f"merged tree: {merged_pkg}  ({stats['links']} links)")
    top = []
    if os.path.isdir(dsl):
        top = sorted(n[:-3] if n.endswith(".py") else n for n in os.listdir(dsl)
                     if n.endswith(".py") or os.path.isdir(os.path.join(dsl, n)))
    sp = glob.glob(os.path.join(venv, "lib", "python3*", "site-packages"))
    if not sp:
        sys.exit(f"no site-packages in {venv}")
    hook = os.path.join(sp[0], "_cutlass_merged_finder.py")
    with open(hook, "w") as f:
        f.write(
            "# written by fix_cutlass.py: import nvidia-cutlass-dsl from the merged tree\n"
            "import sys\n"
            "from importlib.machinery import PathFinder\n"
            f"_ROOT = {merged_root!r}\n"
            f"_DSL = {dsl!r}\n"
            f"_PKG = {PKG!r}\n"
            f"_DSL_NAMES = set({top!r})\n"
            "class _MergedCutlassFinder:\n"
            "    @classmethod\n"
            "    def find_spec(cls, fullname, path=None, target=None):\n"
            "        if fullname == _PKG:\n"
            "            return PathFinder.find_spec(fullname, [_ROOT])\n"
            "        if fullname in _DSL_NAMES:\n"
            "            return PathFinder.find_spec(fullname, [_DSL])\n"
            "        return None\n"
            "if _MergedCutlassFinder not in sys.meta_path:\n"
            "    sys.meta_path.insert(0, _MergedCutlassFinder)\n"
            "if _DSL not in sys.path:\n"
            "    sys.path.insert(0, _DSL)\n"
        )
    with open(os.path.join(sp[0], "aaa_cutlass_merged.pth"), "w") as f:
        f.write("import _cutlass_merged_finder\n")
    print("import hook installed")


if __name__ == "__main__":
    main()
