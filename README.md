![MonQuantum-TraderX cover](assets/cover.png)

# MonQuantum-TraderX 🤖⛓️⚛️

**The merge of Bearish-Bull + Quantum-TraderX + AI-Muse-Trading-Advanced-Elite-Agent + 0mni-B0t + sandbox-api + HoneypotX + WEB3-insp3ct — one merged agent, named by Darion Kellar (2026-12-04).**

**Fully Functional All-in-One Monad Agent — ERC-8004 Identity, x402 Micropayments, secp256k1-Signed Receipts, BEAR Regime Hedging, Multi-Asset Routing & a Muse Portfolio Brain, plus 16 deduplicated image knowledge layers** — by Darion Kellar

**Fully functional all-in-one Monad agent. Live paths activate on your own credentials (env); the offline demo + test-vector suite verifies every flow without them.**

## 🏷️ Tech Stack Badges — Updated

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero%20%7C%20Stdlib%20Only-2ea44f)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repo-181717?logo=github&logoColor=white)
![Chain](https://img.shields.io/badge/Chain-Monad%20eip155%3A143-836EF9)
![Identity](https://img.shields.io/badge/Identity-ERC--8004-blue)
![Payments](https://img.shields.io/badge/Payments-x402%20exact-orange)
![Crypto](https://img.shields.io/badge/Crypto-secp256k1%20%2B%20keccak--256-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)
![pytest](https://img.shields.io/badge/pytest-72%20passed-2ea44f)
![CHECKS](https://img.shields.io/badge/CHECKS-102%2F102-2ea44f)
![Capabilities](https://img.shields.io/badge/Capabilities-6-blue)
![Registries](https://img.shields.io/badge/Registries-455%20unique%20entries-2ea44f)
![Duplicates Removed](https://img.shields.io/badge/Duplicates%20Removed-38-orange)
![Features](https://img.shields.io/badge/Features-32%20unique%2C%200%20copies-2ea44f)
![Deterministic](https://img.shields.io/badge/Demo-Deterministic%20Byte--Identical-2ea44f)

> ✅ Every badge URL above was fetched and verified live (HTTP 200) on 2026-12-04 before being included.

## 📖 What is this about?

📖 **MonQuantum-TraderX is about one thing: turning seven separate trading/security projects and sixteen knowledge images into ONE agent with ZERO duplicate features.**

- 🐻 **Bearish-Bull** (`Monad-Bearish-Bull`) — the regime engine: Nationwide Sentiment Index (NSI) + the BEAR inverse token on Monad.
- ⚛️ **Quantum-TraderX** — the multi-asset execution engine across crypto, equities, forex and prediction markets.
- 🧠 **AI-Muse-Trading-Advanced-Elite-Agent** — the Muse-brain / portfolio layer: NL intent parsing, rebalancing, 24/7 risk manager, and a working Coinbase client (classic exchange-style HMAC-SHA256 auth, stated honestly).
- 📣 **0mni-B0t** — the omnichannel voice/broadcast layer: transcripts feed the intent parser; broadcasts post for real when the four `REDDIT_*` env vars are configured, and queue otherwise.
- 🧪 **sandbox-api** — Darion's fleet chamber, merged **verbatim** as `sandbox_api.py` (sha256 `28b3365c0466027079a4985520840f6532d7d9a0c5b4239b840e561f06de54b0`, byte-identical, no edits): every incoming gateway payload is statically triaged in the chamber **before** routing — and payloads the chamber approves execute for real through the gateway.
- 🍯 **HoneypotX** — honeyroot-x engine shape over gateway attack logs, **plus a real bait listener** (`honeypot-listen`, stdlib `http.server`) that serves decoy responses and grades every attempt with the same classifier.
- 🔍 **WEB3-insp3ct** — the offline RPC trace inspector **plus live RPC monitoring** via `MONAD_RPC_URL`.

🏛️ **House council components:** **Gemini Argon 4 Extended Thinking (DECIDER seat)** — MAP → MODEL → STRESS → DECIDE, sha256 trace, tiers 2048/8192/32768, `GEMINI_API_KEY` read at call time only through the 🔑 **Gemini live door** (see Requirements) wired into this one seat; its power is a **per-trade risk veto** (it can block one specific bad trade; it cannot disable a feature). Plus **both Google flows**: the **Gemini-FlowX planner** (9 subtasks / 5 levels / 3 agents / queue 0) and the **Google Flow video seat** (plan-only, `rendered = False`), and the Muse advisor seat.

🌉 On top sits the **MoltForest gateway**: ERC-8004 on-chain identity & reputation, x402 HTTP 402 micropayments, signed execution receipts, and multi-capability routing (**payments, defi, research, data, trading, mcp**). Pure-Python **keccak-256 and secp256k1** (RFC6979 deterministic ECDSA, EIP-55, ecrecover) are implemented from scratch and verified against published test vectors.

🚫 **No feature is a refuse-stub.** Every live path is implemented end-to-end: the x402 facilitator client (verify + settle), ERC-8004 registration and reputation feedback (hand-built ABI calldata, EIP-155 signed transaction, `eth_sendRawTransaction`), the HFT bridge dispatch (real HTTP POST of the capped order), the Coinbase client, the Reddit broadcaster (OAuth password grant + `/api/submit`), live RPC monitoring, and the honeypot listener. Live paths activate **automatically** when the required credentials are present as env vars. Without them, a live call fails with a precise **CONFIG-MISSING** report naming exactly which env vars are missing — never a generic refusal, never fake success. What remains is **risk management, not feature blocks**: notional/slippage/per-trade caps that clamp, the drawdown kill-switch, chamber triage, receipt verification, and the council's per-trade veto. One source invariant also remains: in Monad-Bearish-Bull, BEAR's supply is exactly 1 and there is no mint function to enable.

> **Verification scope (honest note):** live settlement, registration, trades and posts are implemented end-to-end and unit-tested against known crypto test vectors (keccak-256, secp256k1, EIP-55) and injected fake transports. A real-money call requires Darion's funded wallet + keys in env, which only he can supply — the demo therefore runs every flow with a labelled **TEST KEY (private key = 1)** and in-process test doubles, deterministically and offline (double-run byte-identical, verified).

## 🎯 What this does

| 🎯 Capability | ⚙️ What happens |
|---|---|
| 📉 Regime detection | NSI blends crypto 30 / stocks 30 / forex 20 / prediction 20 → regime + BEAR inverse price |
| 🐻 Inverse hedging | In a BEARISH regime, exposure routes to the BEAR inverse token (supply exactly 1, no mint) |
| 🔀 Multi-asset routing | Signals route across crypto, equities, forex, prediction markets with per-order caps |
| 🧠 Portfolio brain | Natural-language intent → rebalance plan → risk check → optional live Coinbase execution |
| 🧪 Payload triage | Every gateway payload is statically detonated in the sandbox chamber BEFORE routing |
| 🍯 Honeypot defense | Attack logs classified; a real bait listener serves decoys and grades every attempt |
| 🔍 RPC inspection | Offline traces graded clean/flagged; live Monad RPC monitoring when configured |
| 💳 Paid gateway | x402: no payment header → exact HTTP 402 shape; paid → facilitator verify + settle |
| 🪪 On-chain identity | ERC-8004 registration + reputation feedback, hand-built calldata, EIP-155 signed |
| ✍️ Signed receipts | Every execution returns a secp256k1-signed receipt anyone can verify / recover |
| 📣 Broadcast | Results queue or post live to Reddit when the four `REDDIT_*` vars are set |
| 🗂️ Knowledge layers | 16 image layers as deduped registries: 493 raw → **455 unique**, 38 duplicates removed |
| 🎛️ Feature discipline | **32 unique features, 38 CLI modes, zero duplicate copies of any feature** |

## ⚙️ How does this work? — step by step

1. 📥 **Intake** — a request, an order intent, or a voice transcript arrives (`handle_execute` / `voice_command`).
2. 🧪 **Sandbox triage first** — the payload is statically analysed in the verbatim `sandbox_api.py` chamber (`triage_payload`): data only, never executed, step/time budgets enforced, network attempts = 0 by design. ❌ Held payloads are refused **before** any routing.
3. 📉 **Regime check** — `regime_report` computes the NSI and classifies BULLISH / BEARISH; the kNN classifier (`classify_features`) cross-checks agreement — it mirrors the policy, it is not a second detector.
4. 🐻 **Hedge decision** — `hedge_decision` applies the Regime & Inverse Hedging rules: in BEARISH regime, capped exposure routes to BEAR (`bear_pricing`).
5. 🔀 **Multi-asset routing** — `route_signal` routes the signal; `dispatch_to_monad_hft` POSTs the capped order to the HFT bridge when configured.
6. 🛡️ **Risk rails** — `risk_check_order` clamps notional/slippage; the drawdown `kill_switch` halts when the limit trips. These clamp and halt — they never silently fake a fill.
7. 🏛️ **Council veto** — `argon4_decide` (Gemini Argon 4) runs MAP → MODEL → STRESS → DECIDE and may veto **that one trade**; the Muse advisor seat advises. Neither can disable a feature.
8. 🍯 **Threat grading in parallel** — `honeypotx_report` classifies attack-log entries and `inspect_rpc_trace` grades RPC traces, so hostile traffic is scored, not trusted.
9. 💳 **x402 payment gate** — no payment header → HTTP 402 with the exact x402 shape; with a header, `facilitator_verify` then `facilitator_settle` run against the facilitator.
10. 🪪 **Identity** — the agent acts under its ERC-8004 identity (`erc8004_register` / `erc8004_reputation_feedback` on Monad `eip155:143`).
11. ✍️ **Signed receipt** — `sign_receipt` produces a secp256k1 (RFC6979) signed receipt over the result hash; `verify_receipt` / ecrecover let anyone check it.
12. 📣 **Broadcast** — `broadcast_report` posts the outcome live to Reddit when configured, otherwise queues it — one pipeline, the Grok Bot team roles (img 2) map onto it, nothing ships without the quality gate.
13. 🗂️ **Knowledge lookup (any step)** — the 16 image layers answer through their ONE registry lookups (`trading_repos_report`, `frameworks_report`, `orchestration_report`, …) — they reference the engines above, they never re-implement them.

## 📋 Requirements

- 🐍 **Python 3.12** — runtime is **pure standard library, zero dependencies** (`requirements.txt` says so).
- 🧪 **pytest** — dev/test only (`pip install pytest`).
- 🖼️ **Pillow** — build-time only, only for regenerating the cover (`python3 make_cover.py`); never needed to run the agent.
- 🐳 **Docker** (optional) — to build/run the image `credkellar/monquantum-traderx:latest`.
- 🔐 **Your own env credentials** (names only — values are read at runtime, never printed):

| 🔐 Env group | Names |
|---|---|
| 🌉 Gateway / x402 | `PORT`, `AGENT_PAY_TO`, `USDC_MONAD`, `PRICE_ATOMIC`, `AGENT_SIGNER_KEY` |
| 🪙 Coinbase | `COINBASE_API_KEY`, `COINBASE_API_SECRET` |
| 📣 Reddit broadcast | `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, `REDDIT_USERNAME`, `REDDIT_PASSWORD` |
| ⛓️ Monad RPC | `MONAD_RPC_URL` |
| ⚡ HFT bridge | `HFT_BRIDGE_URL` |
| 🍯 Honeypot listener | `HONEYPOT_HOST`, `HONEYPOT_PORT` |
| 🏛️ Council / 🔑 Gemini live door (optional) | `GEMINI_API_KEY`, `GEMINI_MODEL` (optional model override) |

> ⚠️ Without the env for a live path, that path returns a precise **CONFIG-MISSING** report naming the missing vars. The offline demo and the full test suite need **no credentials at all**.

### 🔑 Gemini live door — the decider's live provider

> 🚪 **One door, one seat.** The Gemini API integration is wired **into the existing council DECIDER seat** (`argon4_decide`) as its live provider path (`gemini_generate`) — it is **not** a second Gemini feature, per the no-extra-copies rule. Feature count stays **32 unique**.

- 🔐 **Key:** set `GEMINI_API_KEY` — as a **repo secret** on GitHub (Settings → Secrets and variables → Actions → New repository secret, name only: `GEMINI_API_KEY`) or as a **local environment variable** (`export GEMINI_API_KEY=...` in your shell). The value lives **only** in the environment: it is read at call time, never written to any file, never printed, and receipts/results stamp **hashes only**.
- 🤖 **Model:** default `gemini-2.5-flash`, overridable with the `GEMINI_MODEL` env var. Endpoint: `https://generativelanguage.googleapis.com/v1beta` (`:generateContent`), called with pure-stdlib `urllib`.
- ⚫ **NO key = OFF:** with no `GEMINI_API_KEY` in the environment the door is **OFF and makes zero network attempts** (proven in CHECKS + pytest with a network opener that raises if touched), and the decider runs its existing deterministic offline logic exactly as before.
- 🧪 **Honest status: live-capable, key-gated / NOT verified-live.** No real call has been made with a real key yet; the response parser is verified with **MOCKED** responses only, labelled as mocked. A network/API failure is reported as `ERROR` — never replaced with invented text.
- ⌨️ **Try it:** `python3 main.py gemini` prints the door status; `python3 main.py gemini "your prompt"` makes the live call when the key is set.

## 👥 Who is this for?

- 👨‍💻 **Darion Kellar** — the builder/operator: one interface for his seven merged projects instead of seven repos to babysit.
- 🤖 **Agent builders on Monad / MoltForest** — who need an ERC-8004-identified, x402-paid agent with signed receipts out of the box.
- 📊 **Multi-asset traders** — who want regime-aware inverse hedging and capped, risk-railed execution instead of raw order firing.
- 🛡️ **Security-minded operators** — who want every payload chamber-triaged and every RPC trace / honeypot hit graded before trust.
- 🔬 **Researchers** — the 455-entry deduped registries (trading repos, frameworks, patterns, tools) are queryable from the CLI.

## 🛡️ Who is this against?

> 🛡️ "Against" = the threats and hostile actors the actual engines in this build defend against — nothing more is claimed.

- 🍯 **Honeypot tokens & trap contracts** — `honeypotx_report` classifies trap attempts; the img-6 "before you buy" honeypot check resolves to this ONE implementation.
- 🕳️ **Wallet drainers & bait endpoints** — the honeypot bait listener (`honeypot_listen`) serves decoys to probing attackers and grades every attempt instead of exposing the real agent.
- 💉 **Malicious / malformed gateway payloads** — the sandbox chamber detonates payloads statically (never executes them) and holds them before routing.
- 🔍 **Dirty RPC traces & chain anomalies** — `inspect_rpc_trace` flags traces (demo set: 6 clean / 4 flagged) instead of trusting them.
- 📉 **Bear-regime drawdowns** — the BEAR inverse hedge + drawdown kill-switch exist specifically to blunt risk-off market regimes.
- 🧨 **Rug-style & scam launches** — the 41-site registry (img 6) catalogues the check-before-you-buy workflow (honeypot / ownership / risk-score sites) as reference data for the engines above.
- 🤖 **Rogue automation against the agent itself** — x402 payment gating, receipt verification, and the council's per-trade veto keep unauthenticated or bad orders from executing.

## 📍 Where to install this

- 💻 **Locally** — any machine with Python 3.12: clone the repo and run `python3 main.py` (see 💻 How to install).
- 🐳 **In Docker** — `docker build` from the repo root; the image runs the deterministic demo by default.
- ☁️ **On a server / VPS** — same clone + env vars; run the gateway modes behind your own process manager.
- 🧪 **In CI** — the `workflows-pack/ci.yml` pack runs pytest + checks + demo on every push (paste step, see Honest notes).

## 💻 How to install this

```bash
# 1️⃣ Clone
git clone https://github.com/kimanicollier44-cmyk/MonQuantum-TraderX.git
cd MonQuantum-TraderX

# 2️⃣ (Optional) test tooling — the agent itself needs NOTHING installed
pip install pytest

# 3️⃣ Verify the build (no credentials needed)
python3 main.py checks        # CHECKS 102/102
python3 main.py demo          # full deterministic demo, byte-identical
pytest -q                     # 72 passed

# 4️⃣ Configure YOUR live credentials (names only — use your own values)
export AGENT_PAY_TO="<your Monad address>"
export USDC_MONAD="0x754704Bc059F8C67012fEd69BC8A327a5aafb603"
export PRICE_ATOMIC="10000"
export AGENT_SIGNER_KEY="<your signer key>"
export MONAD_RPC_URL="<your Monad RPC URL>"
# …plus COINBASE_* / REDDIT_* / HFT_BRIDGE_URL only for the paths you use

# 5️⃣ Run it
python3 main.py               # demo
python3 main.py live-status   # LIVE-READY / NEEDS CONFIG per feature
python3 main.py regime        # NSI + BEAR report
```

🐳 **Docker route:**

```bash
docker build -t credkellar/monquantum-traderx:latest .
docker run --rm credkellar/monquantum-traderx:latest   # runs the demo
```

🖼️ **Regenerate the cover (optional, build-time only):**

```bash
pip install pillow
python3 make_cover.py         # writes assets/cover.png (2736x912, deterministic)
```

## 🗂️ The 16 image knowledge layers (2026-12-04) — deduplicated

Darion sent 16 images on 2026-12-04. Each is folded in as a **catalog / registry / reference layer in code + this README — NOT as copied third-party code.** Where an image describes a feature this build already implements, the layer **references the single existing implementation** (see Feature Inventory) — it never re-implements it.

| # | Image | Layer in code | CLI mode |
|---|-------|---------------|----------|
| 1 | Top 24 private fintechs, $5B+ / $100M+ rev | `fintechs_report` — 24 entries with valuation, sector, revenue note | `fintechs` |
| 2 | Grok Bot social media team 24/7 | `social_team_report` — Chief of Staff + Scout/Strategist/Writer/Designer/Publisher/Analyst, quality gate (nothing ships without approval); role map over the ONE `broadcast_report` pipeline | `social-team` |
| 3–5 | Google agent patterns 01–10 | `patterns_report` + `orchestration_report` — each pattern exactly once (see dedupe) | `patterns`, `orchestration` |
| 6 | 41 free crypto whale sites | `crypto_sites_report` — 41 sites in 8 categories + 3 combo procedures | `crypto-sites` |
| 7 | Modern AI Ecosystem — tools | `ecosystem_report` — 11 categories, 78 unique tools | `ecosystem` |
| 8 | Microsoft Copilot Ecosystem | `copilot_report` — 12 rows, 80 unique products | `copilot` |
| 9 | Trading Agents — 20 repos / one agent | merged into the unified trading registry (below) | `trading-repos` |
| 10 | 50 AI Tools to Make Money 2026 | `ai_tools_report` — 50 tools in 8 categories | `ai-tools` |
| 11 | 26 Essential Skills | `skills_report` — Visual/Docs/Growth/Code/QA | `skills` |
| 12 | Top 100 most-starred trading & quant repos | merged into the unified trading registry (below) | `trading-repos` |
| 13 | AI Agent Architecture — 8 layers | `architecture_report` — each layer mapped to the ONE existing implementation in this build | `architecture` |
| 14 | DeepMind Polaris — where frontier coding models fail | `polaris_report` — research note; its lesson is served by the ONE stress control `argon4_stress_test` | `polaris` |
| 15 | Agent frameworks Nov 2026 — orchestration comparison | merged into the unified framework registry (below) | `frameworks` |
| 16 | Gemini 4 Repo Loop | `gemini_loop_report` — Argon/Neon/Hydrogen/Carbon + 10 Google repos + Plan→Research→Build→Connect→Ship→Learn→Repeat; Argon references the ONE existing decider `argon4_decide` | `gemini-loop` |

**Top-100 transcription note (honest):** image 12 ranks 100 repos; **98 names are legible in the image as received** — those 98 are transcribed with their printed star counts. No names were invented to fill the count to 100. Kronos (48.5k in image 9) is kept from image 9.

## 🧹 Remove duplicates — the dedupe ledger

Darion's explicit order (2026-12-04): *"Merge all of this — remove duplicates"* and *"Make sure there's no extra copies of features."* Every registry is built from the RAW entries as they appear across **all** images that mention an item, then deduplicated by normalized name, keeping the richest metadata (stars from the Top-100 image, role from the 20-repos image, orchestration/use-when from the frameworks image). Enforced by an automated check in the suite (`dedupe_report`, CHECKS `v2_*`, `tests/test_v2_merge.py`).

| Registry | Raw seen | Unique kept | Duplicates removed |
|----------|---------:|------------:|-------------------:|
| Fintechs Top 24 (img 1) | 24 | 24 | 0 |
| Social team (img 2) | 7 | 7 | 0 |
| Agent patterns 01–10 (imgs 3,4,5) | 13 | **10** | **3** (07 Coordinator, 08 Hierarchical Team, 09 Swarm each appeared in two images) |
| Crypto sites (img 6) | 41 | 41 | 0 |
| **Trading repos unified (imgs 9 + 12)** | 119 | **103** | **16** (15 repos in both images + Kronos double-entry) |
| **Frameworks unified (imgs 7 + 13 + 15)** | 19 | **13** | **6** (LangGraph ×3, CrewAI ×3, MS Agent Framework ×2, Strands ×2) |
| Ecosystem tools (img 7) | 80 | 78 | 2 (Chroma, Redis each in two categories) |
| Copilot ecosystem (img 8) | 90 | 80 | 10 (Teams/Loop/SharePoint/Viva/Power BI/Fabric/Edge/Copilot Studio/Azure AI Foundry/Azure AI Agent Service repeat across rows) |
| AI tools (imgs 10 + 7 LLM overlap) | 51 | 50 | 1 (Claude) |
| Essential skills 26 (img 11) | 26 | 26 | 0 |
| Architecture layers (img 13) | 8 | 8 | 0 |
| Gemini 4 models (img 16) | 4 | 4 | 0 |
| Gemini 4 repos (img 16) | 10 | 10 | 0 |
| Polaris note (img 14) | 1 | 1 | 0 |
| **TOTAL** | **493** | **455** | **38** |

Run it yourself: `python3 main.py dedupe`

## 🎛️ Feature inventory — every feature exactly once

One function/module/CLI mode per capability. No parallel re-implementations under different names. Enforced by `feature_inventory_report` (asserts no duplicate normalized feature names and no duplicate CLI modes) in CHECKS and pytest.

| Feature | The one implementation |
|---------|------------------------|
| Market regime detection (NSI) | `regime_report` |
| BEAR inverse pricing | `bear_pricing` |
| Regime & inverse hedging | `hedge_decision` |
| Multi-asset signal routing | `route_signal` |
| HFT bridge dispatch | `dispatch_to_monad_hft` |
| NL intent parsing | `parse_intent` |
| Portfolio rebalancing | `rebalance_plan` |
| Risk limits + drawdown kill-switch | `risk_check_order` + `kill_switch` |
| Coinbase client | `coinbase_request` |
| Sandbox chamber triage | `sandbox_api.py` verbatim, via `triage_payload` |
| Honeypot classification | `honeypotx_report` |
| Honeypot bait listener | `honeypot_listen` |
| x402 gateway | `handle_execute` |
| x402 facilitator verify/settle | `facilitator_verify` + `facilitator_settle` |
| Signed execution receipts | `sign_receipt` |
| ERC-8004 registration | `erc8004_register` |
| ERC-8004 reputation feedback | `erc8004_reputation_feedback` |
| Social / broadcast pipeline | `broadcast_report` |
| Voice command intake | `voice_command` |
| Web3 RPC trace inspection | `inspect_rpc_trace` |
| Live RPC monitoring | `rpc_live_monitor` |
| Regime classifier (kNN agreement check) | `classify_features` — mirrors `regime_report` policy, not a second detector |
| Council decider (Argon 4) | `argon4_decide` |
| Council stress control | `argon4_stress_test` |
| Muse advisor seat | `claude_advisor` |
| FlowX subtask planner | `flowx_plan` |
| Orchestration patterns runner | `orchestration_report` — patterns are catalog compositions of the engines above |
| Trading-repo registry lookup | `trading_repos_report` |
| Framework registry lookup | `frameworks_report` |
| Dedupe ledger | `dedupe_report` |
| Feature inventory check | `feature_inventory_report` |
| Verification suite | `run_checks` |

**32 unique features, 38 CLI modes, zero duplicates of either.**

### 🔀 Features merged from multiple sources into one implementation

| Feature | Merged from | Kept |
|---------|-------------|------|
| Risk limits + kill-switch | AI-Muse 24/7 risk manager · Argon 4 veto rails · Bearish-Bull hedge caps · pattern 10 Human-in-the-Loop pause | `risk_check_order` + `kill_switch` |
| Social / broadcast pipeline | 0mni-B0t broadcast · Grok Bot team role map (img 2) · Social content skill (img 11) | `broadcast_report` |
| Orchestration patterns runner | Google patterns 01–10 · frameworks comparison (img 15) · architecture planning layer (img 13) · Gemini 4 Repo Loop chain (img 16) | `orchestration_report` over `flowx_plan` |
| Trading-repo registry lookup | Trading Agents 20 (img 9) · Top 100 (img 12) | `trading_repos_report` |
| Framework registry lookup | Ecosystem agentic list (img 7) · architecture planning (img 13) · frameworks comparison (img 15) | `frameworks_report` |
| Honeypot classification | HoneypotX source · honeypot.is "before you buy" check (img 6) | `honeypotx_report` |
| Council decider | House Argon 4 seat · Gemini 4 Argon (img 16) | `argon4_decide` |
| Signed execution receipts | x402 gateway receipts · ERC-8004 reputation evidence · architecture state/data layer (img 13) | `sign_receipt` |

## 🧰 Tech Stack

- 🐍 Python 3.12, pure standard library — zero dependencies; offline demo deterministic (double-run byte-identical)
- 🔐 Crypto core from scratch: keccak-256 + secp256k1 (RFC6979, EIP-55, ecrecover), verified against published vectors
- 🇺🇸 Regime core: NSI blend crypto 30 / stocks 30 / forex 20 / prediction 20 → NSI **−53.47**, BEARISH_REGIME; BEAR price **$180.21** at supply exactly 1
- ⛓️ Monad mainnet `eip155:143`; x402 `monad-mainnet`, scheme `exact`, Monad USDC `0x754704Bc059F8C67012fEd69BC8A327a5aafb603`, price `10000` atomic (0.01 USDC)
- 🪪 ERC-8004: Identity Registry `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`, Reputation Registry `0x8004BAa17C55a88189AE136b182e5fdA19dE9b63`
- 🔐 Env names only (values read at runtime, never printed): `PORT`, `AGENT_PAY_TO`, `USDC_MONAD`, `PRICE_ATOMIC`, `AGENT_SIGNER_KEY` · `COINBASE_API_KEY`, `COINBASE_API_SECRET` · `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, `REDDIT_USERNAME`, `REDDIT_PASSWORD` · `MONAD_RPC_URL` · `HFT_BRIDGE_URL` · `HONEYPOT_HOST`, `HONEYPOT_PORT`

```mermaid
flowchart TD
    A[Incoming request / transcript] --> B[sandbox-api chamber<br/>triage_payload - verbatim]
    B -->|ALLOW| C[x402 gateway<br/>handle_execute]
    B -->|HELD| X[Refused before routing]
    C --> D{Capability}
    D -->|trading| E[route_signal + dispatch_to_monad_hft]
    D -->|payments / defi / research / data / mcp| F[Engine dispatch]
    E --> G[Risk rails<br/>risk_check_order + kill_switch]
    F --> G
    G --> H[Argon 4 decider<br/>argon4_decide - per-trade veto]
    H --> I[Signed receipt<br/>sign_receipt]
    I --> J[broadcast_report<br/>queue or Reddit post]
    R[Regime engine<br/>regime_report / hedge_decision] --> E
    K[16 image layers] -.->|reference only| L[Deduped registries<br/>455 unique entries]
    L -.-> M[orchestration_report<br/>patterns over existing engines]
    M -.-> C
```

## 🚀 Modes / CLI

```bash
python3 main.py                 # full deterministic demo (byte-identical)
python3 main.py checks          # CHECKS suite: 102/102
python3 main.py live-status     # LIVE-READY / NEEDS CONFIG per feature
python3 main.py regime          # NSI + BEAR report
python3 main.py hedge           # Regime & Inverse Hedging report
python3 main.py gateway         # x402 gateway full-flow report
python3 main.py agent-card      # ERC-8004 agent card (agent-card.json)
python3 main.py muse            # Muse portfolio layer (--live for Coinbase)
python3 main.py sandbox         # chamber triage report
python3 main.py honeypot        # HoneypotX log analysis
python3 main.py honeypot-listen # real bait listener (127.0.0.1:8410 default)
python3 main.py broadcast       # 0mni-B0t broadcast report
python3 main.py voice <file>    # transcript -> intent parser
python3 main.py inspect         # WEB3-insp3ct offline trace grading
python3 main.py rpc-live        # live RPC monitoring (needs MONAD_RPC_URL)
python3 main.py register        # ERC-8004 registration (needs env)
python3 main.py feedback        # ERC-8004 reputation feedback (needs env)
python3 main.py classify        # kNN regime classifier agreement check
python3 main.py flowx           # Gemini-FlowX subtask plan
python3 main.py brains          # council seats report
python3 main.py gemini          # Gemini live-door status (append a prompt to call it)
# 2026-12-04 image layers:
python3 main.py fintechs        # Top 24 private fintechs
python3 main.py social-team     # Grok Bot team + quality gate
python3 main.py patterns        # Google patterns 01-10, each once
python3 main.py orchestration   # patterns mapped to existing engines
python3 main.py crypto-sites    # 41 free crypto sites by category
python3 main.py trading-repos   # unified trading registry (103 repos)
python3 main.py frameworks      # unified framework registry (13)
python3 main.py ecosystem       # Modern AI ecosystem tools (78)
python3 main.py copilot         # Microsoft Copilot ecosystem (80)
python3 main.py ai-tools        # 50 AI money tools
python3 main.py skills          # 26 essential skills
python3 main.py architecture    # AI agent architecture, 8 layers
python3 main.py polaris         # DeepMind Polaris research note
python3 main.py gemini-loop     # Gemini 4 Repo Loop
python3 main.py dedupe          # the dedupe ledger (493 / 455 / 38)
python3 main.py features        # feature inventory - each feature once
```

## 🐳 Docker

```bash
docker build -t credkellar/monquantum-traderx:latest .
docker run --rm credkellar/monquantum-traderx:latest   # runs the demo
```

## 📜 Per-script flowchart diagrams

### 🐍 `main.py` — the ONE merged agent (4,924 lines, pure stdlib)

```mermaid
flowchart TD
    S([CLI argv]) --> M{Mode dispatch - 38 modes}
    M -->|demo / checks| V[run_checks + deterministic demo<br/>TEST KEY pk=1 + fake transports]
    M -->|regime / hedge| R[compute_nsi -> regime_for_nsi<br/>-> bear_pricing -> hedge_decision]
    M -->|gateway| G[handle_execute]
    M -->|muse| P[parse_intent -> rebalance_plan<br/>-> risk_check_order -> coinbase_request]
    M -->|sandbox| T[triage_payload -> sandbox_api.Chamber]
    M -->|honeypot / honeypot-listen| H[honeypotx_report / honeypot_listen<br/>http.server bait + classifier]
    M -->|inspect / rpc-live| I[inspect_rpc_trace / rpc_live_monitor]
    M -->|register / feedback| E[build calldata -> build_signed_legacy_tx<br/>-> eth_sendRawTransaction]
    M -->|broadcast / voice| B[voice_command -> parse_intent<br/>broadcast_report -> Reddit or queue]
    M -->|brains / flowx| C[argon4_decide + argon4_stress_test<br/>claude_advisor + flowx_plan]
    M -->|16 layer modes| L[Deduped registry reports<br/>fintechs ... gemini-loop, dedupe, features]
    G --> T2[triage_payload FIRST]
    T2 -->|ALLOW| PAY{Payment header?}
    T2 -->|HELD| X[Refused before routing]
    PAY -->|no| R402[HTTP 402 exact x402 shape]
    PAY -->|yes| FV[facilitator_verify -> run_capability<br/>-> facilitator_settle]
    FV --> SR[sign_receipt - secp256k1 RFC6979]
    R --> KR[keccak256 + secp256k1 core<br/>sign / verify / ecrecover]
    SR --> KR
    E --> KR
```

### 🧪 `sandbox_api.py` — the verbatim sandbox chamber (Darion's sandbox-api, sha256 `28b3365c…`)

```mermaid
flowchart TD
    A[detonate_static<br/>name, data, analyse_fn] --> B[Chamber.run<br/>fresh temp dir]
    B --> C[Write sample.bin as DATA<br/>never executed - no exec / eval / subprocess]
    C --> D[_step: analyse_start<br/>step budget 100,000]
    D --> E[analyse_fn data<br/>static analysis only]
    E -->|BudgetExceeded| ERR[error recorded]
    E -->|ok| F[_step: analyse_done<br/>bytes_read = len data]
    F --> G{Elapsed > 5.0s?}
    ERR --> G
    G -->|yes| TE[time-budget error]
    G -->|no| H[FS diff: files created in temp dir]
    TE --> H
    H --> I[Telemetry: sha256, trie reads simulated,<br/>fingerprint hits, trace, steps,<br/>network_attempts = 0 by design,<br/>executed_sample_code = False]
    I --> J([report + telemetry dict])
```

### 🖼️ `make_cover.py` — deterministic cover generator (Pillow, build-time only)

```mermaid
flowchart TD
    A([python3 make_cover.py - optional out path]) --> B[Create 2736x912 RGB canvas]
    B --> C[background: navy -> Monad-purple<br/>vertical gradient + faint grid]
    C --> D[candlesticks: random.Random 20261204<br/>fixed seed - green / red candles]
    D --> E[quantum_orbits: 3 rings + gold core<br/>+ 4 orbit nodes]
    E --> F[Title MonQuantum-TraderX<br/>subtitle + gold dedupe tagline]
    F --> G[7 source-name pills<br/>4 on row 1, 3 on row 2]
    G --> H[Save PNG - assets/cover.png<br/>byte-identical on re-run]
    H --> I([cover written: 2736x912])
```

### 🧭 `conftest.py` — pytest path setup (3 lines)

```mermaid
flowchart TD
    A([pytest starts]) --> B[conftest.py imported first]
    B --> C[Resolve project root<br/>from this file's path]
    C --> D[Insert root at sys.path position 0]
    D --> E([tests can import main + sandbox_api])
```

### 🧪 `tests/test_main.py` — engine test suite (58 tests)

```mermaid
flowchart TD
    A([pytest collects test_main.py]) --> B[Crypto vectors<br/>keccak / secp256k1 / EIP-55 / ECDSA sign-verify-recover]
    B --> C[Regime + BEAR<br/>NSI sample, pricing, mint/burn invariant, hedge branches]
    C --> D[Routing + HFT<br/>clamps, CONFIG-MISSING, live via bridge double]
    D --> E[Muse layer<br/>intent, rebalance math, risk, Coinbase signature + doubles]
    E --> F[Chamber + Honeypot<br/>triage counts, verbatim sha, listener handler logic]
    F --> G[Gateway<br/>402 shape, all 6 capabilities, facilitator paths,<br/>chamber-blocks-first, receipt signing]
    G --> H[ERC-8004 + Broadcast<br/>calldata byte-exact, register via fake RPC,<br/>Reddit queue / send via fake transport]
    H --> I[Inspector + classifier + seats<br/>trace counts, kNN agreement, Argon trace recompute]
    I --> J[CLI + demo<br/>checks command, live-status, agent-card match,<br/>demo deterministic double-run]
    J --> K([all pass / fail with exact test name])
```

### 🧹 `tests/test_v2_merge.py` — dedupe + feature-once test suite (10 tests)

```mermaid
flowchart TD
    A([pytest collects test_v2_merge.py]) --> B[Exactly 7 merged sources, in order<br/>sol-plex absent]
    B --> C[Patterns 01-10 each exactly once]
    C --> D[Unified trading registry<br/>103 repos, TradingAgents once with stars + role]
    D --> E[Unified framework registry - 13]
    E --> F[Every registry: no duplicate normalized keys]
    F --> G[Counts: raw 493 / unique 455 / removed 38]
    G --> H[Feature inventory: 32 features once,<br/>38 CLI modes, no duplicates]
    H --> I[Merged features reference the<br/>ONE kept implementation]
    I --> J[Layers reference, never re-implement]
    J --> K[All 16 layer CLI modes run]
    K --> L([all pass / fail with exact test name])
```

### 🐳 `Dockerfile` — container build flow

```mermaid
flowchart TD
    A([docker build -t credkellar/monquantum-traderx:latest .]) --> B[FROM python:3.12-slim]
    B --> C[WORKDIR /app]
    C --> D[COPY . . - whole project<br/>respecting .dockerignore]
    D --> E[Image ready - zero pip installs<br/>pure stdlib runtime]
    E --> F([docker run: CMD python3 main.py demo])
```

## 🗂️ Full project structure

```
MonQuantum-TraderX/
├── 📸 assets/
│   └── cover.png                  # 🖼️ 2736x912 banner (make_cover.py) — Darion uploads this binary
├── 🐍 main.py                     # 🤖 the ONE merged agent — 7 engines + council + gateway + 16 layers
├── 🧪 sandbox_api.py              # 🔒 verbatim sandbox chamber (sha256 28b3365c…)
├── 🖼️ make_cover.py               # 🎨 deterministic cover generator (Pillow, build-time only)
├── 🪪 agent-card.json             # ⛓️ ERC-8004 agent card (regenerated by main.py)
├── 📖 README.md                   # 📚 this file
├── 📝 ABOUT.txt                   # ✍️ 350-char project description
├── 🐳 Dockerfile                  # 📦 python:3.12-slim, CMD = demo
├── 📋 requirements.txt            # ✅ zero runtime dependencies (pytest = dev only)
├── 🧭 conftest.py                 # 🧪 puts project root on sys.path for pytest
├── 🧪 tests/
│   ├── test_main.py               # ⚙️ 58 engine tests
│   └── test_v2_merge.py           # 🧹 10 dedupe / feature-once tests
└── ⚙️ workflows-pack/             # 📦 Darion pastes these into .github/workflows/ (App can't push workflows)
    ├── ci.yml                     # ✅ pytest + checks + demo
    └── docker-publish.yml         # 🐳 tags: credkellar/monquantum-traderx:latest
```

## ✅ Verification (this build, run before delivery)

- `pytest` — **72 passed** (68 prior tests + 4 new Gemini live-door tests: no-key OFF with zero network attempts, MOCKED response parse, error reported-not-faked, single-decider wiring)
- `python3 main.py checks` — **CHECKS 102/102** (98 prior + 4 new `gemini_*` live-door checks)
- `python3 main.py demo` — exit 0, **double-run byte-identical**
- `python3 main.py dedupe` — raw **493** / unique **455** / removed **38**, all registries clean
- `sandbox_api.py` sha256 `28b3365c0466027079a4985520840f6532d7d9a0c5b4239b840e561f06de54b0` — verbatim, unchanged
- `main.py` sha256 — see delivery report (computed on the final file)
- 🖼️ Cover: `python3 make_cover.py` → `assets/cover.png`, **2736×912 PNG, byte-identical on re-run** (sha256 in the delivery report)

## 📝 Honest notes

- The 16 image layers are **catalogs/references**, not copied third-party code, and not new engines: every capability they describe resolves to the one existing implementation in the Feature Inventory.
- Top-100 registry: 98 of 100 names legible in the image as received; nothing invented to fill the count.
- A few site/repo names in the images are small-print; they are transcribed as legibly as the images allow (e.g. `laevitas.ch`, `pumpdata.fun`).
- 🖼️ The cover (`assets/cover.png`) is generated locally by `make_cover.py` and verified (2736×912, deterministic). Binary files cannot ride the GitHub App connector push, so **Darion uploads `cover.png` himself** — the README already points line 1 at `assets/cover.png`, so it renders the moment the file lands.
- ⚙️ Workflows ship as a pack in `workflows-pack/` (`ci.yml` + `docker-publish.yml`, tags line verified against `credkellar/monquantum-traderx:latest`): the GitHub App cannot write `.github/workflows/` files, so **Darion pastes both workflows + adds the 2 DOCKERHUB secrets** on the repo.
- Docker image: `credkellar/monquantum-traderx:latest`.

MIT — Darion Kellar
