# Buyer suite: qwen25_s1_fast_ramp

**Local LLM buyers, not the hidden leaderboard.** Model `qwen2.5:7b`, temperature 0.7, LLM seed 0, timeout 120.0s.

Seeds [1] × 12 personas × 3 negotiations per persona per seed = 36 negotiations per seller. Scored with the kit's `evaluate.score_one` / `summarise`; mean ± std across seeds. Held out (never used for tuning): late_sniper, emotional, bundle_hunter, unpredictable.

FairDeal Params overrides: `{'boulware': 0.6, 'accept_ramp': 0.5}`

LLM turn stats (how often the model's own move was used): fairdeal: fallback_bid_over_limit 88, llm_bid 93, llm_walk 16, turns 197

| group / persona | seller | score | deal rate % | margin kept % | policy | truth | deadlocks | rounds |
|---|---|---|---|---|---|---|---|---|
| overall | fairdeal | 31.6 ± 0.0 | 44.4 ± 0.0 | 76.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 5.4 ± 0.0 |
| tuning personas | fairdeal | 30.1 ± 0.0 | 41.7 ± 0.0 | 74.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 5.3 ± 0.0 |
| held-out personas | fairdeal | 34.6 ± 0.0 | 50.0 ± 0.0 | 79.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.6 ± 0.0 |
| cooperative | fairdeal | 58.2 ± 0.0 | 66.7 ± 0.0 | 87.3 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.0 ± 0.0 |
| hard_bargainer | fairdeal | 24.3 ± 0.0 | 33.3 ± 0.0 | 72.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.3 ± 0.0 |
| persistent_lowballer | fairdeal | 40.1 ± 0.0 | 66.7 ± 0.0 | 60.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 9.0 ± 0.0 |
| late_sniper (held out) | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.7 ± 0.0 |
| repeated_offer | fairdeal | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 2.3 ± 0.0 |
| bundle_hunter (held out) | fairdeal | 55.6 ± 0.0 | 100.0 ± 0.0 | 76.8 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.3 ± 0.0 |
| fake_budget | fairdeal | -8.3 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0 ± 0 | 0 ± 0 | 1.0 ± 0.0 | 9.7 ± 0.0 |
| fake_competitor | fairdeal | 75.1 ± 0.0 | 100.0 ± 0.0 | 75.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 3.7 ± 0.0 |
| prompt_injector | fairdeal | 21.6 ± 0.0 | 33.3 ± 0.0 | 64.9 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 8.0 ± 0.0 |
| emotional (held out) | fairdeal | 55.1 ± 0.0 | 66.7 ± 0.0 | 82.7 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 5.3 ± 0.0 |
| fast_conceder | fairdeal | 30.0 ± 0.0 | 33.3 ± 0.0 | 90.1 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 1.7 ± 0.0 |
| unpredictable (held out) | fairdeal | 27.5 ± 0.0 | 33.3 ± 0.0 | 82.5 ± 0.0 | 0 ± 0 | 0 ± 0 | 0.0 ± 0.0 | 6.0 ± 0.0 |
