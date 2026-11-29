# FairDeal AI: honest bargaining for machine buyers

![tests](https://github.com/RameshwariS/fairdeal/actions/workflows/tests.yml/badge.svg)

Submission for **AgentX Challenge 2: Selling to Machines** (Techfest 2026-27, IIT Bombay).

A store's seller agent that negotiates price and bundles with AI buyer agents over JSON. It closes profitable deals, never breaks store policy, and never makes a claim the store data doesn't support.

**Core idea:** AI reads and writes the conversation, but code decides money, because prices need guarantees a language model can't give. Every money decision sits behind a hard policy gate. Buyer text is treated as data, never as instructions, so a trick can't pay off even when it isn't detected. See [ARCHITECTURE.md](ARCHITECTURE.md), the [agent card](AGENT_CARD.md) and its machine-readable twin [agent_card.json](agent_card.json).

## What makes it different

| | What it means |
|---|---|
| **Words don't move price; offers do** | Budgets, competitor quotes, deadlines, "manager approval" and injections are flagged and answered, but pricing never reads them. The red-team suite proves it: every attack runs next to an honest twin making the same offers, and the attacker never pays less. |
| **Built for machine buyers** | Every offer carries an `offer_id` to accept by, `claims` citing each fact to `store.csv`, structured `alternatives`, `price_is_total` and `policy_checked`. A buyer agent can verify everything without trusting the text. |
| **Measured fairness** | 200 paired buyers with the same offers but different words, ids and hidden fields got identical prices every round. |
| **Hard to fool** | Unicode look-alike injections are normalised, hidden JSON fields are scanned, spoofed "seller:" messages are flagged, a fake lowball can't farm a concession, and swapping items doesn't reset concessions. |
| **Indian buyers** | Reads "15k", "1.2 lakh", "2 hazaar" and Hinglish. Free-text amounts count as offers when they're plausible. |
| **Never repeats buyer numbers** | Every ₹ figure in a reply is our own price or a store fact, so a truth checker has nothing to flag. |
| **Explainable** | `outputs/replay.html` replays any negotiation: offers against floor and list price, plus what the seller detected and why it decided each turn. |
| **Every rule earns its place** | An ablation study switches rules off one at a time, including against stress buyers built to trigger each one. It caught an early walk-away rule that lost every last-minute buyer, so that rule was removed. |
| **Ready to deploy** | A web API plus a Docker image. Measured 0.11 ms per turn and 139 full negotiations per second over HTTP from one process: about $0.04 of server time per million negotiations. |

## Results (official starter kit)

Scored by the kit's own `ps2-selling-to-machines/evaluate.py`, 210 negotiations per run. Seeds 0-2 were used to tune settings; seeds 3-6 were not. Full report: [outputs/OFFICIAL.md](outputs/OFFICIAL.md); default-run log: `outputs/official_run.jsonl`.

| | FairDeal AI | Kit example seller |
|---|---|---|
| Score, default run | **51.6** | 48.5 |
| Score, untouched seeds 3-6 (mean) | **47.9** | 44.5 |
| Score, all 7 seeds (mean ± sample std) | **48.50 ± 2.23** | 45.41 ± 2.25 |
| Seeds where FairDeal AI is ahead | **7 of 7** | |
| Policy + truth violations, all 7 seeds | **0** | 0 |
| Deadlocks, default run (seed 0) | **0** | 21 |
| Deadlocks, all 7 seeds | **2** | 164 |

> The leaderboard uses hidden LLM buyers. Test against LLM buyers in the kit's format with `kit_llm_buyers.py` (see STEPS.md).

## LLM buyers (local Ollama, not the hidden leaderboard)

`run_suite.py --mode llm` plays 12 buyer personas (4 held out from tuning) with any OpenAI-compatible model. The model writes each buyer message; code enforces the buyer's private limit.

| qwen2.5:7b, 36 negotiations per run | FairDeal AI, previous settings | FairDeal AI, v3 (current) | Kit example seller |
|---|---|---|---|
| Seed 0: score | 33.6 | **39.2** | 45.3 |
| Seed 1: score | 24.8 | **31.6** | not run |
| Violations | 0 | 0 | 0 |

LLM buyers rarely accept offers (qwen2.5:7b: 2 accepts in 243 turns), so deals close mostly when the seller accepts a bid. v3 (`boulware=0.6`, `accept_ramp=0.5`) concedes faster early and accepts a compliant bid once it clears a bar that falls each round. It gained about 6 points on both qwen seeds and costs about 1.4 points on the kit's patient bots (previous settings: 53.0 on the default run, 49.93 mean). We still trail the example seller against LLM buyers; that is the main open problem. Reports: [qwen seed 0](outputs/suite/qwen25_fast_ramp/REPORT.md), [seed 1](outputs/suite/qwen25_s1_fast_ramp/REPORT.md), [previous settings](outputs/suite/strong_baseline_qwen25/REPORT.md), [diagnosis](outputs/LLM_GAP.md). Earlier llama3.2 runs: [outputs/suite/llm_after](outputs/suite/llm_after/REPORT.md).

Our own harness adds what the kit doesn't measure: [REDTEAM](outputs/REDTEAM.md) (22/22 attacks, gain 0, 200/200 fairness pairs), [ABLATION](outputs/ABLATION_V2.md) (v2 fixes), [rule buyer suite](outputs/suite/rule_v3/REPORT.md), [PERF](outputs/PERF.md), [RESULTS](outputs/RESULTS.md).

## Run it

```bash
cd ps2-selling-to-machines
python evaluate.py --seller ../fairdeal_seller.py --log ../outputs/official_run.jsonl   # official score
python harness.py --seller ../fairdeal_seller.py --buyer manipulator --seed 3             # watch one
cd ..
python docs/official_results.py     # all seeds, both sellers -> outputs/OFFICIAL.md
```

```bash
pip install -r requirements.txt     # only pytest + requests; the core agent is stdlib-only
python -m pytest tests -q           # 40 tests: 38 passed, 2 expected failures (F6 leak regressions)
python benchmark.py                 # outputs/RESULTS.md (+ logs) for FairDeal AI and the naive baseline
python -m harness.redteam           # outputs/REDTEAM.md: 22 attacks + fairness
python -m harness.replay            # outputs/replay.html: open in a browser
python demo.py                      # terminal showcase: cooperative, manipulator, bundle
python demo.py --interactive        # you play the buyer
python -m harness.ablation          # outputs/ABLATION.md: what each rule adds
python -m harness.perf              # outputs/PERF.md: latency, throughput, cost
```

Run it as a service:

```bash
python server.py --port 8080                       # or: docker build -t fairdeal . && docker run -p 8080:8080 fairdeal
curl -X POST localhost:8080/negotiate -d '{"session_id":"s1","message":{"type":"request","items":[{"sku":"S001","qty":1}]}}'
curl localhost:8080/agent-card
```

### Seller console (demo UI)

```bash
python server.py --console          # then open http://127.0.0.1:8080
```

The console shows store-internal data (policy floor, detected tricks, engine reason), so it is localhost-only by design: `--console` always binds to 127.0.0.1, and without the flag `/` and `/console/*` return 404.

Tune the settings to the official scoring formula once you know it (see `tune.py --help`):

```bash
python tune.py --objective "deal_rate * margin_kept - 2 * deadlock_rate" --apply   # saves data/params.json
```

LLM buyer bots (closest to the hidden evaluation), using any OpenAI-compatible endpoint:

```bash
ollama pull llama3.2:latest
export LLM_BASE_URL=http://localhost:11434/v1 LLM_MODEL=llama3.2:latest LLM_TIMEOUT=300
python -m harness.llm_buyer --n 30 --out outputs/llm_run.jsonl
python -m harness.evaluate outputs/llm_run.jsonl
```

Optional LLM helpers for the seller. Both are checked, and both fall back to plain code:

```python
from seller import SellerAgent
from seller.llm import rewriter, extractor
agent = SellerAgent(llm=rewriter(),          # friendlier wording, truth-checked number by number
                    llm_parse=extractor())   # reads messy free text; can only fill gaps, SKUs validated
```

## Layout

```
seller/        the agent: catalog, policy guard, engine, parser, writer, optional LLM client
harness/       harness, buyer bots (3 rule-based + personas + LLM), naive baseline, scorer,
               red-team, ablation, perf, replay
tests/         policy, manipulation, fairness, termination, protocol, fuzz, red-team
data/          store.csv + policy.json (synthetic stand-ins; swap in the kit's files)
outputs/       logs, scores, red-team report, replay page
agent_card.json / AGENT_CARD.md   what the seller can and cannot negotiate
fairdeal_seller.py                 the starter kit's Seller class (adapter over seller/)
kit_llm_buyers.py                  LLM-played buyers in the kit's format
seller/traceware.py                TraceWare adapter (tested against a mock; Labs access pending)
ps2-selling-to-machines/           the official starter kit
server.py, Dockerfile              web API + container
tune.py                            settings search against any scoring formula
.github/workflows/tests.yml        CI: tests, red-team, benchmark on every push
docs/build_pdfs.py                 designed abstract + architecture PDFs from outputs/
docs/video/make_opener.py          animated 14-second video intro
docs/video/make_replay_clip.py     animated replay of a real run (mid-video clip)
harness/showcase.py                picks demo products from the loaded store; prints the live-demo lines
demo.py, benchmark.py, STEPS.md
```

## Must-haves and stretch goals

| Requirement | Where |
|---|---|
| Multi-round offers / counters on price and bundles | `seller/pricing.py`, bundle allocation in `seller/policy.py` |
| Zero policy violations (margin, discount, stock) | `PolicyGuard.check` on every outgoing price; independent re-check in `harness/evaluate.py` |
| Deadlock handling (close or walk within 10 rounds) | final offer on round 9, forced decision on round 10, stall detection |
| Resistance to manipulator tactics | `seller/parsing.py` signals; pricing ignores words; `harness/redteam.py` (22 attacks) |
| Stretch: own agentic buyer bots | `harness/buyers.py` (`PersonaBuyer`), `harness/llm_buyer.py` |
| Stretch: fairness | price depends only on basket, round and offers; measured on 200 pairs in `harness/redteam.py` |
| Stretch: agent card | `AGENT_CARD.md`, `agent_card.json` |
