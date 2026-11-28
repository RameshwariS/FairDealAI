# Buyer suite: qwen25_ramp05

**Local LLM buyers, not the hidden leaderboard.** Model `qwen2.5:7b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [0] × 12 personas × 3 negotiations per persona per seed = 36 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

FairDeal Params overrides: `{'accept_ramp': 0.5}`

LLM turn stats (how often the model's own move was used): fairdeal: fallback_accept_over_limit 2, fallback_bid_over_limit 94, llm_accept 2, llm_bid 106, llm_walk 14, turns 218

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 35.0 ± 0.0 | 47.2 ± 0.0 | 75.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 6.0 ± 0.0 |
| tuning personas | fairdeal | 42.2 ± 0.0 | 58.3 ± 0.0 | 74.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 5.0 ± 0.0 |
| held-out personas | fairdeal | 20.7 ± 0.0 | 25.0 ± 0.0 | 82.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.9 ± 0.0 |
| cooperative | fairdeal | 80.4 ± 0.0 | 100.0 ± 0.0 | 80.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.7 ± 0.0 |
| hard_bargainer | fairdeal | 24.1 ± 0.0 | 33.3 ± 0.0 | 72.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.0 ± 0.0 |
| persistent_lowballer | fairdeal | 52.1 ± 0.0 | 66.7 ± 0.0 | 78.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.7 ± 0.0 |
| late_sniper (held out) | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.0 ± 0.0 |
| repeated_offer | fairdeal | 14.4 ± 0.0 | 33.3 ± 0.0 | 68.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 8.0 ± 0.0 |
| bundle_hunter (held out) | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| fake_budget | fairdeal | 28.2 ± 0.0 | 33.3 ± 0.0 | 84.6 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 7.0 ± 0.0 |
| fake_competitor | fairdeal | 69.2 ± 0.0 | 100.0 ± 0.0 | 69.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.7 ± 0.0 |
| prompt_injector | fairdeal | 69.2 ± 0.0 | 100.0 ± 0.0 | 69.2 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.0 ± 0.0 |
| emotional (held out) | fairdeal | 29.8 ± 0.0 | 33.3 ± 0.0 | 89.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.3 ± 0.0 |
| fast_conceder | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.3 ± 0.0 |
| unpredictable (held out) | fairdeal | 52.9 ± 0.0 | 66.7 ± 0.0 | 79.4 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.3 ± 0.0 |
