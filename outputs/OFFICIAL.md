# Official starter-kit results

`ps2-selling-to-machines/evaluate.py`, 210 negotiations per seed against the kit's buyer bots. Seeds 0-2 were used to tune FairDeal AI; seeds 3-6 were not. The leaderboard uses hidden LLM buyers instead.

## Default run (seed 0)

| | FairDeal AI | Kit example seller |
|---|---|---|
| score | **51.6** | 48.5 |
| deal rate possible | **1** | 0.981 |
| margin kept | **0.669** | 0.673 |
| value | **0.516** | 0.51 |
| policy violations | **0** | 0 |
| truth violations | **0** | 0 |
| deadlocks | **0** | 21 |

## Every seed (score)

| seed | FairDeal AI | example seller | used for tuning |
|---|---|---|---|
| 0 | 51.6 | 48.5 | yes |
| 1 | 50.3 | 48.3 | yes |
| 2 | 45.9 | 42.9 | yes |
| 3 | 47.8 | 44.4 | no |
| 4 | 46.5 | 43.3 | no |
| 5 | 50.4 | 45.8 | no |
| 6 | 47 | 44.7 | no |

Held-out seeds 3-6: FairDeal AI **47.9** vs 44.5. Across all 7 seeds (1,470 negotiations): 0 violations, 2 deadlocks.

## Previous settings vs v3 (FairDeal AI)

Previous = the saved run in `outputs/baseline/official_results.json` (v1 and v2 score the same here); v3 is the run above: faster early concessions (boulware 0.6) and a falling accept bar (accept_ramp 0.5). v3 was chosen on LLM buyers: qwen2.5:7b scores rose from 33.6 to 39.2 (seed 0) and 24.8 to 31.6 (seed 1), see outputs/suite/. On these patient rule-based bots it costs about 1.4 points and still beats the example seller on every seed. Same official evaluator and seeds.

| seed | previous | v3 | held out |
|---|---:|---:|:---:|
| 0 | 53 | 51.6 | no |
| 1 | 52.2 | 50.3 | no |
| 2 | 47.4 | 45.9 | no |
| 3 | 48.6 | 47.8 | yes |
| 4 | 48.3 | 46.5 | yes |
| 5 | 51.7 | 50.4 | yes |
| 6 | 48.3 | 47 | yes |
| mean ± sample std | 49.93 ± 2.28 | 48.50 ± 2.23 | all |
| held-out mean (seeds 3-6) | 49.23 | 47.92 | yes |
