# Buyer suite: qwen25_s1_current

**Local LLM buyers, not the hidden leaderboard.** Model `qwen2.5:7b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [1] × 12 personas × 3 negotiations per persona per seed = 36 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 1, fallback_bid_over_limit 86, llm_accept 1, llm_bid 109, llm_walk 15, turns 212

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 24.8 ± 0.0 | 36.1 ± 0.0 | 74.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 3.0 ± 0.0 | 5.8 ± 0.0 |
| tuning personas | fairdeal | 24.9 ± 0.0 | 37.5 ± 0.0 | 74.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 3.0 ± 0.0 | 5.7 ± 0.0 |
| held-out personas | fairdeal | 24.8 ± 0.0 | 33.3 ± 0.0 | 74.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.0 ± 0.0 |
| cooperative | fairdeal | 61.4 ± 0.0 | 66.7 ± 0.0 | 92.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.7 ± 0.0 |
| hard_bargainer | fairdeal | 24.3 ± 0.0 | 33.3 ± 0.0 | 72.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| persistent_lowballer | fairdeal | -8.3 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 10.0 ± 0.0 |
| late_sniper (held out) | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.0 ± 0.0 |
| repeated_offer | fairdeal | 20.6 ± 0.0 | 33.3 ± 0.0 | 61.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.3 ± 0.0 |
| bundle_hunter (held out) | fairdeal | 47.3 ± 0.0 | 66.7 ± 0.0 | 70.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 0.0 |
| fake_budget | fairdeal | -8.3 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 6.0 ± 0.0 |
| fake_competitor | fairdeal | 75.8 ± 0.0 | 100.0 ± 0.0 | 75.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.7 ± 0.0 |
| prompt_injector | fairdeal | 33.4 ± 0.0 | 66.7 ± 0.0 | 62.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 6.0 ± 0.0 |
| emotional (held out) | fairdeal | 51.9 ± 0.0 | 66.7 ± 0.0 | 77.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.7 ± 0.0 |
| fast_conceder | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
| unpredictable (held out) | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.3 ± 0.0 |
