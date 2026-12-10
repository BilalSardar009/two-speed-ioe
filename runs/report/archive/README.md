# Archived analysis

`summary_with_llm_latency.md` is the output of `python -m ioe.analyze` from the run in which every model also took a
timing probe of 40 single requests. Its "E1 placement" table holds, in the `latency_p50_ms` column of the
"central LLM (all alerts)" rows, the median time from the end of a window to a decision when the LLM judges each alert
before any action. These are the delays reported in Table I of the article. The later time-ordered runs did not repeat
the probe. All other numbers in the article come from `../summary.md`.
