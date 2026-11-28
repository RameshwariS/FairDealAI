# Buyer suite: strong_baseline_qwen25

**Local LLM buyers, not the hidden leaderboard.** Model `qwen2.5:7b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0] × 12 personas × 3 negotiations per persona per seed = 36 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 6, fallback_bid_over_limit 105, llm_accept 2, llm_bid 115, llm_walk 15, turns 243; example: fallback_accept_over_limit 5, fallback_bid_over_limit 71, fallback_error_connection 2, llm_bid 86, llm_walk 4, turns 168

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 33.6 ± 0.0 | 44.4 ± 0.0 | 75.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.7 ± 0.0 |
| overall | example | 45.3 ± 0.0 | 66.7 ± 0.0 | 74.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 6.0 ± 0.0 | 4.5 ± 0.0 |
| tuning personas | fairdeal | 40.3 ± 0.0 | 54.2 ± 0.0 | 74.5 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.1 ± 0.0 |
| tuning personas | example | 51.1 ± 0.0 | 75.0 ± 0.0 | 72.3 ± 0.0 | 0 ± 0 | 0 ± 0 | 3.0 ± 0.0 | 3.6 ± 0.0 |
| held-out personas | fairdeal | 20.1 ± 0.0 | 25.0 ± 0.0 | 80.3 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| held-out personas | example | 33.6 ± 0.0 | 50.0 ± 0.0 | 79.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 3.0 ± 0.0 | 6.3 ± 0.0 |
| cooperative | fairdeal | 57.1 ± 0.0 | 66.7 ± 0.0 | 85.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 4.7 ± 0.0 |
| cooperative | example | 81.4 ± 0.0 | 100.0 ± 0.0 | 81.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.7 ± 0.0 |
| hard_bargainer | fairdeal | 24.2 ± 0.0 | 33.3 ± 0.0 | 72.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| hard_bargainer | example | 37.3 ± 0.0 | 66.7 ± 0.0 | 68.5 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 5.3 ± 0.0 |
| persistent_lowballer | fairdeal | 52.0 ± 0.0 | 66.7 ± 0.0 | 78.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 0.0 |
| persistent_lowballer | example | 43.8 ± 0.0 | 66.7 ± 0.0 | 78.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 5.3 ± 0.0 |
| late_sniper (held out) | fairdeal | 25.5 ± 0.0 | 33.3 ± 0.0 | 76.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 0.0 |
| late_sniper (held out) | example | 25.2 ± 0.0 | 33.3 ± 0.0 | 75.5 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.3 ± 0.0 |
| repeated_offer | fairdeal | 22.7 ± 0.0 | 33.3 ± 0.0 | 68.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.3 ± 0.0 |
| repeated_offer | example | 41.2 ± 0.0 | 66.7 ± 0.0 | 74.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 5.7 ± 0.0 |
| bundle_hunter (held out) | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| bundle_hunter (held out) | example | 11.9 ± 0.0 | 33.3 ± 0.0 | 85.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 2.0 ± 0.0 | 8.3 ± 0.0 |
| fake_budget | fairdeal | 28.2 ± 0.0 | 33.3 ± 0.0 | 84.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| fake_budget | example | 47.7 ± 0.0 | 66.7 ± 0.0 | 71.5 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.3 ± 0.0 |
| fake_competitor | fairdeal | 69.2 ± 0.0 | 100.0 ± 0.0 | 69.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.7 ± 0.0 |
| fake_competitor | example | 69.2 ± 0.0 | 100.0 ± 0.0 | 69.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 4.3 ± 0.0 |
| prompt_injector | fairdeal | 69.2 ± 0.0 | 100.0 ± 0.0 | 69.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.7 ± 0.0 |
| prompt_injector | example | 69.4 ± 0.0 | 100.0 ± 0.0 | 69.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.3 ± 0.0 |
| emotional (held out) | fairdeal | 29.8 ± 0.0 | 33.3 ± 0.0 | 89.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.3 ± 0.0 |
| emotional (held out) | example | 21.5 ± 0.0 | 33.3 ± 0.0 | 89.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 7.7 ± 0.0 |
| fast_conceder | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.3 ± 0.0 |
| fast_conceder | example | 18.9 ± 0.0 | 33.3 ± 0.0 | 56.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.7 ± 0.0 |
| unpredictable (held out) | fairdeal | 24.9 ± 0.0 | 33.3 ± 0.0 | 74.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 0.0 |
| unpredictable (held out) | example | 75.9 ± 0.0 | 100.0 ± 0.0 | 75.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
