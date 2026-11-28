# Buyer suite: groq_qwen38_baseline

**Local LLM buyers, not the hidden leaderboard.** Model `qwen/qwen3.8-27b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0, 1] × 12 personas × 3 negotiations per persona per seed = 72 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 2, fallback_bid_over_limit 7, fallback_error 528, fallback_unparsed 2, llm_accept 3, llm_bid 34, llm_walk 1, turns 577; example: fallback_bid_over_limit 2, fallback_error 462, fallback_unparsed 3, llm_accept 8, llm_bid 18, turns 493

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 49.1 ± 5.4 | 72.2 ± 7.9 | 68.0 ± 0.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.9 ± 0.2 |
| overall | example | 46.1 ± 5.9 | 69.4 ± 7.9 | 67.6 ± 0.8 | 0 ± 0 | 0 ± 0 | 1.0 ± 1.4 | 6.6 ± 0.1 |
| tuning personas | fairdeal | 53.1 ± 6.0 | 77.1 ± 8.8 | 68.8 ± 0.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.7 ± 0.1 |
| tuning personas | example | 53.0 ± 3.7 | 79.2 ± 5.9 | 67.6 ± 1.3 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 6.2 ± 0.2 |
| held-out personas | fairdeal | 41.2 ± 4.2 | 62.5 ± 5.9 | 65.9 ± 0.5 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.4 ± 0.5 |
| held-out personas | example | 32.3 ± 10.4 | 50.0 ± 11.8 | 67.6 ± 0.6 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 7.3 ± 0.7 |
| cooperative | fairdeal | 71.0 ± 16.6 | 83.3 ± 23.6 | 85.8 ± 4.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.7 ± 1.4 |
| cooperative | example | 68.2 ± 14.9 | 83.3 ± 23.6 | 82.6 ± 5.5 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.8 ± 0.2 |
| hard_bargainer | fairdeal | 41.2 ± 3.0 | 66.7 ± 0.0 | 61.7 ± 4.5 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.5 ± 0.2 |
| hard_bargainer | example | 42.0 ± 2.5 | 66.7 ± 0.0 | 63.0 ± 3.8 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 1.4 |
| persistent_lowballer | fairdeal | 44.2 ± 2.4 | 66.7 ± 0.0 | 66.3 ± 3.7 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.5 ± 0.2 |
| persistent_lowballer | example | 40.2 ± 9.5 | 66.7 ± 0.0 | 66.6 ± 5.5 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 8.8 ± 1.2 |
| late_sniper (held out) | fairdeal | 47.2 ± 14.9 | 83.3 ± 23.6 | 56.3 ± 1.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 1.9 |
| late_sniper (held out) | example | 51.3 ± 19.1 | 83.3 ± 23.6 | 60.7 ± 5.7 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 0.0 |
| repeated_offer | fairdeal | 33.9 ± 23.3 | 50.0 ± 23.6 | 63.8 ± 16.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| repeated_offer | example | 34.9 ± 20.2 | 50.0 ± 23.6 | 67.8 ± 8.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.0 ± 2.8 |
| bundle_hunter (held out) | fairdeal | 54.8 ± 15.5 | 83.3 ± 23.6 | 65.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.8 ± 0.2 |
| bundle_hunter (held out) | example | 20.2 ± 1.3 | 33.3 ± 0.0 | 66.1 ± 4.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 0.0 |
| fake_budget | fairdeal | 54.6 ± 8.8 | 83.3 ± 23.6 | 66.7 ± 8.3 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 0.5 |
| fake_budget | example | 49.6 ± 8.1 | 83.3 ± 23.6 | 60.6 ± 7.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 1.9 |
| fake_competitor | fairdeal | 60.7 ± 6.9 | 100.0 ± 0.0 | 60.7 ± 6.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.5 ± 0.2 |
| fake_competitor | example | 60.9 ± 5.3 | 100.0 ± 0.0 | 60.9 ± 5.3 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.5 ± 1.6 |
| prompt_injector | fairdeal | 60.4 ± 2.0 | 100.0 ± 0.0 | 60.4 ± 2.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 10.0 ± 0.0 |
| prompt_injector | example | 64.3 ± 3.9 | 100.0 ± 0.0 | 64.3 ± 3.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.5 ± 0.2 |
| emotional (held out) | fairdeal | 39.2 ± 16.0 | 50.0 ± 23.6 | 79.7 ± 5.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.2 ± 0.7 |
| emotional (held out) | example | 40.5 ± 15.1 | 50.0 ± 23.6 | 83.1 ± 9.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 0.5 |
| fast_conceder | fairdeal | 58.6 ± 1.3 | 66.7 ± 0.0 | 88.0 ± 2.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.7 ± 0.9 |
| fast_conceder | example | 63.7 ± 19.3 | 83.3 ± 23.6 | 76.3 ± 1.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.7 ± 0.9 |
| unpredictable (held out) | fairdeal | 23.6 ± 33.4 | 33.3 ± 47.1 | 35.4 ± 50.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.8 ± 0.7 |
| unpredictable (held out) | example | 17.4 ± 36.4 | 33.3 ± 47.1 | 32.3 ± 45.7 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 6.7 ± 2.4 |
