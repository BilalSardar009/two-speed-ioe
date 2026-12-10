"""Zone detector: a feature-token Transformer (each flow feature is one token) for flow classification."""
import math
import time

import numpy as np
import torch
import torch.nn as nn

from .common import FAMILIES


class FeatureTokenTransformer(nn.Module):
    def __init__(self, n_feat, n_cls, d=32, layers=3, heads=4, ff=64, drop=0.1):
        super().__init__()
        self.w = nn.Parameter(torch.randn(n_feat, d) * 0.02)   # feature-specific projection
        self.p = nn.Parameter(torch.randn(n_feat, d) * 0.02)   # feature-identity embedding
        self.cls = nn.Parameter(torch.zeros(1, 1, d))
        enc = nn.TransformerEncoderLayer(d, heads, ff, drop, batch_first=True, norm_first=False)
        self.enc = nn.TransformerEncoder(enc, layers)
        self.head = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, d), nn.GELU(), nn.Linear(d, n_cls))

    def forward(self, x):                      # x: [B, F]
        e = x.unsqueeze(-1) * self.w + self.p  # [B, F, d]
        e = torch.cat([self.cls.expand(x.size(0), -1, -1), e], 1)
        h = self.enc(e)
        return self.head(h[:, 0])


class Scaler:
    """sign(x)*log1p(|x|) followed by standardisation (fit on training flows)."""

    def fit(self, X):
        Z = np.sign(X) * np.log1p(np.abs(X))
        self.mu = Z.mean(0).astype("float32")
        self.sd = (Z.std(0) + 1e-6).astype("float32")
        return self

    def transform(self, X):
        Z = np.sign(X) * np.log1p(np.abs(X))
        return ((Z - self.mu) / self.sd).astype("float32")

    def state(self):
        return {"mu": self.mu.tolist(), "sd": self.sd.tolist()}

    @classmethod
    def from_state(cls, s):
        o = cls()
        o.mu = np.array(s["mu"], dtype="float32")
        o.sd = np.array(s["sd"], dtype="float32")
        return o


def device():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def train(X, y, Xv, yv, epochs=4, bs=4096, lr=2e-3, seed=0, log_every=200):
    torch.manual_seed(seed)
    dev = device()
    n_cls = len(FAMILIES)
    model = FeatureTokenTransformer(X.shape[1], n_cls).to(dev)
    counts = np.bincount(y, minlength=n_cls).astype("float64")
    w = np.where(counts > 0, 1.0 / np.sqrt(np.maximum(counts, 1)), 0.0)
    w = w / w[counts > 0].mean()
    lossf = nn.CrossEntropyLoss(weight=torch.tensor(w, dtype=torch.float32, device=dev))
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=1e-4)
    steps = epochs * math.ceil(len(X) / bs)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=max(steps, 1))
    Xt = torch.from_numpy(X)
    yt = torch.from_numpy(y.astype("int64"))
    step = 0
    hist = []
    for ep in range(epochs):
        model.train()
        perm = torch.randperm(len(Xt))
        t0 = time.time()
        for i in range(0, len(Xt), bs):
            j = perm[i:i + bs]
            xb, yb = Xt[j].to(dev, non_blocking=True), yt[j].to(dev, non_blocking=True)
            with torch.autocast(dev.type, dtype=torch.bfloat16, enabled=dev.type == "cuda"):
                loss = lossf(model(xb), yb)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            sched.step()
            step += 1
            if step % log_every == 0:
                print(f"  ep {ep} step {step}/{steps} loss {loss.item():.4f}", flush=True)
        pv = predict(model, Xv)[0]
        acc = float((pv == yv).mean()) if len(yv) else float("nan")
        hist.append({"epoch": ep, "val_acc": acc, "secs": time.time() - t0})
        print(f"  epoch {ep}: val acc {acc:.4f} ({time.time() - t0:.0f}s)", flush=True)
    return model, hist


@torch.no_grad()
def predict(model, X, bs=32768):
    dev = device()
    model.eval()
    preds, confs, probs = [], [], []
    t0 = time.time()
    for i in range(0, len(X), bs):
        xb = torch.from_numpy(X[i:i + bs]).to(dev)
        with torch.autocast(dev.type, dtype=torch.bfloat16, enabled=dev.type == "cuda"):
            p = torch.softmax(model(xb).float(), -1)
        c, k = p.max(-1)
        preds.append(k.cpu().numpy())
        confs.append(c.cpu().numpy())
    secs = time.time() - t0
    if not preds:
        return np.zeros(0, int), np.zeros(0, "float32"), secs
    return np.concatenate(preds), np.concatenate(confs).astype("float32"), secs
