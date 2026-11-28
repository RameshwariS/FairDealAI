# Buyer suite: groq_qwen38_smoke

**Local LLM buyers, not the hidden leaderboard.** Model `qwen/qwen3.8-27b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0] × 2 personas × 1 negotiations per persona per seed = 2 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 2, llm_accept 1, llm_bid 7, turns 10; example: llm_bid 7, turns 7

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 82.7 ± 0.0 | 100.0 ± 0.0 | 82.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.0 ± 0.0 |
| overall | example | 74.1 ± 0.0 | 100.0 ± 0.0 | 74.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.5 ± 0.0 |
| tuning personas | fairdeal | 82.7 ± 0.0 | 100.0 ± 0.0 | 82.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.0 ± 0.0 |
| tuning personas | example | 74.1 ± 0.0 | 100.0 ± 0.0 | 74.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.5 ± 0.0 |
| cooperative | fairdeal | 97.6 ± 0.0 | 100.0 ± 0.0 | 97.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
| cooperative | example | 97.6 ± 0.0 | 100.0 ± 0.0 | 97.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
| hard_bargainer | fairdeal | 67.9 ± 0.0 | 100.0 ± 0.0 | 67.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| hard_bargainer | example | 50.6 ± 0.0 | 100.0 ± 0.0 | 50.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.0 ± 0.0 |
