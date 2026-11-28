# Buyer suite: strong_baseline_groq

**Local LLM buyers, not the hidden leaderboard.** Model `llama-3.3-70b-versatile`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0, 1] × 12 personas × 3 negotiations per persona per seed = 72 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_error 577, turns 577; example: fallback_error 557, turns 557

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 49.7 ± 3.9 | 73.6 ± 5.9 | 67.5 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.9 ± 0.3 |
| overall | example | 43.6 ± 7.2 | 68.1 ± 9.8 | 65.7 ± 1.0 | 0 ± 0 | 0 ± 0 | 1.5 ± 2.1 | 7.4 ± 0.0 |
| tuning personas | fairdeal | 53.9 ± 3.9 | 79.2 ± 5.9 | 68.1 ± 0.2 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.7 ± 0.2 |
| tuning personas | example | 51.8 ± 3.6 | 79.2 ± 5.9 | 66.1 ± 1.3 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 7.1 ± 0.0 |
| held-out personas | fairdeal | 41.2 ± 4.1 | 62.5 ± 5.9 | 65.8 ± 0.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.4 ± 0.5 |
| held-out personas | example | 27.3 ± 14.5 | 45.8 ± 17.7 | 64.0 ± 0.4 | 0 ± 0 | 0 ± 0 | 1.0 ± 1.4 | 8.1 ± 0.1 |
| cooperative | fairdeal | 71.0 ± 16.6 | 83.3 ± 23.6 | 85.8 ± 4.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.7 ± 1.4 |
| cooperative | example | 68.7 ± 15.7 | 83.3 ± 23.6 | 83.1 ± 4.7 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.8 ± 0.2 |
| hard_bargainer | fairdeal | 39.0 ± 0.1 | 66.7 ± 0.0 | 58.5 ± 0.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.7 ± 0.0 |
| hard_bargainer | example | 39.8 ± 0.6 | 66.7 ± 0.0 | 59.6 ± 0.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.7 ± 0.0 |
| persistent_lowballer | fairdeal | 44.2 ± 2.4 | 66.7 ± 0.0 | 66.3 ± 3.7 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.5 ± 0.2 |
| persistent_lowballer | example | 38.1 ± 6.6 | 66.7 ± 0.0 | 63.4 ± 1.0 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 9.5 ± 0.2 |
| late_sniper (held out) | fairdeal | 47.2 ± 14.9 | 83.3 ± 23.6 | 56.3 ± 1.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 1.9 |
| late_sniper (held out) | example | 48.6 ± 15.3 | 83.3 ± 23.6 | 58.1 ± 1.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.5 ± 2.1 |
| repeated_offer | fairdeal | 32.9 ± 21.9 | 50.0 ± 23.6 | 62.4 ± 14.4 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| repeated_offer | example | 34.7 ± 20.4 | 50.0 ± 23.6 | 67.3 ± 9.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.2 ± 1.2 |
| bundle_hunter (held out) | fairdeal | 54.8 ± 15.5 | 83.3 ± 23.6 | 65.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.8 ± 0.2 |
| bundle_hunter (held out) | example | 6.4 ± 20.8 | 16.7 ± 23.6 | 31.6 ± 44.7 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 9.3 ± 0.9 |
| fake_budget | fairdeal | 54.1 ± 11.0 | 83.3 ± 23.6 | 65.6 ± 5.3 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.7 ± 0.0 |
| fake_budget | example | 49.2 ± 7.5 | 83.3 ± 23.6 | 60.2 ± 8.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.5 |
| fake_competitor | fairdeal | 60.7 ± 6.9 | 100.0 ± 0.0 | 60.7 ± 6.9 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.5 ± 0.2 |
| fake_competitor | example | 59.2 ± 2.8 | 100.0 ± 0.0 | 59.2 ± 2.8 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| prompt_injector | fairdeal | 60.2 ± 2.2 | 100.0 ± 0.0 | 60.2 ± 2.2 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 10.0 ± 0.0 |
| prompt_injector | example | 60.7 ± 0.3 | 100.0 ± 0.0 | 60.7 ± 0.3 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 10.0 ± 0.0 |
| emotional (held out) | fairdeal | 39.0 ± 16.3 | 50.0 ± 23.6 | 79.2 ± 4.8 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.2 ± 0.7 |
| emotional (held out) | example | 36.7 ± 14.7 | 50.0 ± 23.6 | 74.9 ± 6.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.9 |
| fast_conceder | fairdeal | 69.3 ± 16.4 | 83.3 ± 23.6 | 83.7 ± 4.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.5 ± 0.7 |
| fast_conceder | example | 63.7 ± 19.3 | 83.3 ± 23.6 | 76.3 ± 1.6 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.7 ± 0.9 |
| unpredictable (held out) | fairdeal | 23.6 ± 33.4 | 33.3 ± 47.1 | 35.4 ± 50.1 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.8 ± 0.7 |
| unpredictable (held out) | example | 17.4 ± 36.4 | 33.3 ± 47.1 | 32.3 ± 45.7 | 0 ± 0 | 0 ± 0 | 0.5 ± 0.7 | 6.7 ± 2.4 |
