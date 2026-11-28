# LLM buyer gap diagnosis

Source: completed `outputs/suite/llm_before/` and `outputs/suite/llm_after/` runs. Each has 180 negotiations per seller (12 personas × seeds 0–2 × 5). Model was local `llama3.2:latest`; these are local simulations, not hidden leaderboard results.

## What the transcripts show

| run | seller | buyer walks | mean walk round | gap at walk / list | gap / list-minus-floor | feasible-bid walks* | mean per-round seller concession / prior offer |
|---|---|---:|---:|---:|---:|---:|---:|
| before | FairDeal | 44 | 6.71 | 21.7% | 1.15 | 7 | 2.13% |
| before | example | 21 | 7.33 | 14.6% | 0.76 | 2 | 2.99% |
| after | FairDeal | 52 | 6.69 | 22.4% | 1.32 | 6 | 2.49% |
| after | example | 23 | 8.22 | 22.7% | 1.23 | 0 | 2.89% |

The walk gap is the last seller offer minus the buyer's last structured numeric bid, divided by the original scenario list total, or by list total less the initial basket floor. Concession size is the decrease between consecutive seller offers divided by the previous offer. Walk round is taken from the last transcript event. “Feasible-bid walks” counts walks where the buyer's last structured bid was at least the policy floor for the scenario's original basket. It is a conservative diagnostic, not a claim that every such bid was an immediately executable offer: some scenarios change basket and may have unavailable lines.

FairDeal's completed LLM report shows 41 buyer walks among feasible deals (per the run's feasibility labels); the transcript-derived structured-bid floor check counts 6–7 across before/after. That difference reflects the stricter measurable condition above and text-only or basket-changing turns. It does not equate every feasible negotiation with an acceptable final bid.

## Example seller behavior

The example opens at list price, then reduces each product's remaining distance to its floor by one quarter per counter, rounding up. It accepts a structured bid when the exact requested basket and quantities match and every unit price is between that product's floor and list. It has no fixed ten-round concession schedule and does not require a small normalized gap before accepting. Its average per-round concession is larger than FairDeal's in both observed runs. This can close impatient LLM negotiations sooner, while sacrificing some margin; FairDeal's scores retain more margin but its offers remain farther from the observed last bid when buyers walk.

The evidence supports testing faster, numeric-only concession and earlier acceptance rules behind independent parameters. Buyer wording is excluded from pricing. All experimental configurations must still pass PolicyGuard, fairness, official, and LLM gates before becoming defaults.

## Private-limit diagnostic (provided finding)

The following measurement was supplied by the project owner from `outputs/suite/llm_after/transcripts.jsonl`; it is an offline diagnostic, not data read by the seller. Of FairDeal's 52 buyer walks, 41 had a scenario private limit at or above the basket floor. In 22 of those 41 walks, FairDeal's offer had already reached or fallen below that private limit, yet the local `llama3.2` buyer still walked or kept countering. Examples supplied: prompt_injector walked after an offer of ₹1,641 equal to its limit; late_sniper walked after ₹5,927 against a ₹6,130 limit. Across 1,131 FairDeal buyer turns the model issued only 10 accepts. This suggests weak or inconsistent buyer simulation may contribute to the apparent gap; it does not establish that stronger buyers behave similarly.
