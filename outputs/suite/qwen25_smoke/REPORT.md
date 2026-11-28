# Buyer suite: qwen25_smoke

**Local LLM buyers, not the hidden leaderboard.** Model `qwen2.5:7b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0] × 2 personas × 1 negotiations per persona per seed = 2 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 1, fallback_bid_over_limit 5, llm_bid 5, turns 11; example: fallback_bid_over_limit 5, llm_accept 1, llm_bid 1, turns 7

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 79.1 ± 0.0 | 100.0 ± 0.0 | 79.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.5 ± 0.0 |
| overall | example | 81.8 ± 0.0 | 100.0 ± 0.0 | 81.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.5 ± 0.0 |
| tuning personas | fairdeal | 79.1 ± 0.0 | 100.0 ± 0.0 | 79.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.5 ± 0.0 |
| tuning personas | example | 81.8 ± 0.0 | 100.0 ± 0.0 | 81.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.5 ± 0.0 |
| cooperative | fairdeal | 90.4 ± 0.0 | 100.0 ± 0.0 | 90.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
| cooperative | example | 92.9 ± 0.0 | 100.0 ± 0.0 | 92.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
| hard_bargainer | fairdeal | 67.9 ± 0.0 | 100.0 ± 0.0 | 67.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.0 ± 0.0 |
| hard_bargainer | example | 70.7 ± 0.0 | 100.0 ± 0.0 | 70.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.0 ± 0.0 |
