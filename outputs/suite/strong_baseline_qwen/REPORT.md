# INVALID LLM RUN

Fallback errors exceeded 10% of turns for at least one seller. Do not interpret these results as an LLM-buyer evaluation.

# Buyer suite: strong_baseline_qwen

**Local LLM buyers, not the hidden leaderboard.** Model `qwen/qwen3.8-27b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0, 1] × 12 personas × 3 negotiations per persona per seed = 72 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 4, fallback_bid_over_limit 22, fallback_error_connection 282, fallback_unparsed 2, llm_accept 6, llm_bid 161, llm_walk 10, turns 487; example: fallback_error_connection 540, llm_bid 19, turns 559

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 49.2 ± 3.3 | 68.1 ± 2.0 | 72.4 ± 7.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.7 ± 1.4 |
| overall | example | 42.5 ± 5.7 | 66.7 ± 7.9 | 65.9 ± 0.7 | 0 ± 0 | 0 ± 0 | 2.0 ± 1.4 | 7.5 ± 0.0 |
| tuning personas | fairdeal | 54.2 ± 4.2 | 75.0 ± 0.0 | 72.2 ± 5.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.8 ± 1.1 |
| tuning personas | example | 50.2 ± 1.4 | 77.1 ± 2.9 | 66.5 ± 0.8 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 7.1 ± 0.1 |
| held-out personas | fairdeal | 39.4 ± 1.6 | 54.2 ± 5.9 | 73.3 ± 10.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.6 ± 2.0 |
| held-out personas | example | 27.3 ± 14.5 | 45.8 ± 17.7 | 64.0 ± 0.4 | 0 ± 0 | 0 ± 0 | 1.0 ± 1.4 | 8.1 ± 0.1 |
| cooperative | fairdeal | 72.4 ± 18.5 | 83.3 ± 23.6 | 87.2 ± 2.5 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.3 ± 0.9 |
| cooperative | example | 69.5 ± 16.8 | 83.3 ± 23.6 | 83.9 ± 3.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.8 ± 0.2 |
| hard_bargainer | fairdeal | 41.8 ± 3.9 | 66.7 ± 0.0 | 62.7 ± 5.8 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 1.4 |
| hard_bargainer | example | 26.3 ± 18.5 | 50.0 ± 23.6 | 61.8 ± 3.9 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 9.8 ± 0.2 |
| persistent_lowballer | fairdeal | 46.3 ± 5.4 | 66.7 ± 0.0 | 69.4 ± 8.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.8 ± 1.2 |
| persistent_lowballer | example | 38.1 ± 6.6 | 66.7 ± 0.0 | 63.4 ± 1.0 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 9.5 ± 0.2 |
| late_sniper (held out) | fairdeal | 55.6 ± 26.9 | 83.3 ± 23.6 | 64.8 ± 13.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.3 ± 1.4 |
| late_sniper (held out) | example | 48.6 ± 15.3 | 83.3 ± 23.6 | 58.1 ± 1.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.5 ± 2.1 |
| repeated_offer | fairdeal | 32.9 ± 21.9 | 50.0 ± 23.6 | 62.4 ± 14.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| repeated_offer | example | 34.7 ± 20.4 | 50.0 ± 23.6 | 67.3 ± 9.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.2 ± 1.2 |
| bundle_hunter (held out) | fairdeal | 47.2 ± 26.3 | 66.7 ± 47.1 | 75.9 ± 14.2 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.8 ± 2.6 |
| bundle_hunter (held out) | example | 6.4 ± 20.8 | 16.7 ± 23.6 | 31.6 ± 44.7 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 9.3 ± 0.9 |
| fake_budget | fairdeal | 49.0 ± 3.8 | 66.7 ± 0.0 | 73.4 ± 5.7 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.2 ± 2.1 |
| fake_budget | example | 49.2 ± 7.5 | 83.3 ± 23.6 | 60.2 ± 8.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.5 |
| fake_competitor | fairdeal | 57.1 ± 12.0 | 83.3 ± 23.6 | 69.2 ± 5.2 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.5 |
| fake_competitor | example | 59.2 ± 2.8 | 100.0 ± 0.0 | 59.2 ± 2.8 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| prompt_injector | fairdeal | 64.0 ± 7.7 | 100.0 ± 0.0 | 64.0 ± 7.7 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.8 ± 4.5 |
| prompt_injector | example | 60.7 ± 0.3 | 100.0 ± 0.0 | 60.7 ± 0.3 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 10.0 ± 0.0 |
| emotional (held out) | fairdeal | 40.2 ± 14.7 | 50.0 ± 23.6 | 82.6 ± 9.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.2 ± 0.7 |
| emotional (held out) | example | 36.7 ± 14.7 | 50.0 ± 23.6 | 74.9 ± 6.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| fast_conceder | fairdeal | 69.8 ± 15.8 | 83.3 ± 23.6 | 84.5 ± 5.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.3 ± 0.9 |
| fast_conceder | example | 63.7 ± 19.3 | 83.3 ± 23.6 | 76.3 ± 1.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.7 ± 0.9 |
| unpredictable (held out) | fairdeal | 14.4 ± 20.4 | 16.7 ± 23.6 | 43.3 ± 61.3 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.0 ± 3.3 |
| unpredictable (held out) | example | 17.4 ± 36.4 | 33.3 ± 47.1 | 32.3 ± 45.7 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 6.7 ± 2.4 |
