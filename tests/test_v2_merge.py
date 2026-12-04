"""V2 merge (2026-12-04): 7 sources + 16 image layers, deduplicated."""
import main as omni


def test_merged_sources_exactly_seven_in_order():
    assert omni.MERGED_SOURCES_V2 == [
        "Bearish-Bull", "Quantum-TraderX",
        "AI-Muse-Trading-Advanced-Elite-Agent", "0mni-B0t",
        "sandbox-api", "HoneypotX", "WEB3-insp3ct"]
    card = omni.agent_card()
    assert card["merged_sources"] == [
        "Monad-Bearish-Bull", "Quantum-TraderX",
        "AI-Muse-Trading-Advanced-Elite-Agent", "0mni-B0t",
        "sandbox-api", "HoneypotX", "WEB3-insp3ct"]


def test_patterns_each_exactly_once():
    assert omni._PATTERN_STATS == {"raw": 13, "unique": 10,
                                   "removed": 3}
    assert [p["number"] for p in omni.AGENT_PATTERNS] == [
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10"]
    names = [omni._norm_key(p["name"]) for p in omni.AGENT_PATTERNS]
    assert len(names) == len(set(names))


def test_trading_repos_unified_registry():
    assert omni._TRADING_STATS == {"raw": 119, "unique": 103,
                                   "removed": 16}
    keys = [omni._norm_key(r["name"]) for r in omni.TRADING_REPOS]
    assert len(keys) == len(set(keys))
    for name in ("TradingAgents", "ccxt", "freqtrade",
                 "hummingbot", "qlib", "vectorbt",
                 "nautilus_trader", "Lean", "jesse", "OpenBB",
                 "yfinance", "ai-hedge-fund", "zipline",
                 "Vibe-Trading", "RD-Agent", "Kronos"):
        hits = [r for r in omni.TRADING_REPOS if r["name"] == name]
        assert len(hits) == 1, name
    ta = [r for r in omni.TRADING_REPOS
          if r["name"] == "TradingAgents"][0]
    assert ta["stars_k"] == 124.0 and ta["org"] == "Tauric Research"
    assert set(ta["sources"]) == {"trading-agents-20-image",
                                  "top100-trading-repos-image"}


def test_frameworks_unified_registry():
    assert omni._FRAMEWORK_STATS == {"raw": 19, "unique": 13,
                                     "removed": 6}
    for name in ("LangGraph", "CrewAI", "Strands Agents",
                 "Microsoft Agent Framework", "Google ADK"):
        hits = [f for f in omni.FRAMEWORKS if f["name"] == name]
        assert len(hits) == 1, name


def test_every_registry_has_no_duplicate_keys():
    dd = omni.dedupe_report()
    assert dd["all_registries_clean"] is True
    assert dd["total"]["raw"] == 493
    assert dd["total"]["unique"] == 455
    assert dd["total"]["removed"] == 38
    assert dd["total"]["raw"] - dd["total"]["removed"] \
        == dd["total"]["unique"]


def test_registries_counts():
    assert omni._FINTECH_STATS["unique"] == 24
    assert omni._CRYPTO_STATS == {"raw": 41, "unique": 41,
                                  "removed": 0}
    assert omni._SKILLS_STATS["unique"] == 26
    assert omni._AI_TOOLS_STATS == {"raw": 51, "unique": 50,
                                    "removed": 1}
    assert len(omni.ARCHITECTURE_LAYERS) == 8
    assert len(omni.GEMINI4_REPOS) == 10
    assert len(omni.GEMINI4_MODELS) == 4


def test_feature_inventory_exactly_once():
    rep = omni.feature_inventory_report()
    assert rep["no_duplicate_feature_names"] is True
    assert rep["no_duplicate_cli_modes"] is True
    assert rep["unique_features"] == len(omni.FEATURE_INVENTORY)
    # one implementation location per feature, by construction:
    # every value names exactly one function/module location
    for feature, location in omni.FEATURE_INVENTORY.items():
        assert location and "(" in location or ".py" in location


def test_feature_merges_reference_single_implementations():
    kept = {m["feature"]: m["kept"] for m in omni.FEATURE_MERGES}
    assert kept["social / broadcast pipeline"].startswith(
        "broadcast_report")
    assert kept["honeypot classification"].startswith(
        "honeypotx_report")
    assert kept["signed execution receipts"].startswith(
        "sign_receipt")
    for m in omni.FEATURE_MERGES:
        assert len(m["merged_from"]) >= 2


def test_layers_reference_not_reimplement():
    assert omni.orchestration_report()["new_engines_created"] == 0
    assert "broadcast_report" in \
        omni.social_team_report()["implementation"]
    assert "argon4_decide" in \
        omni.gemini_loop_report()["implementation"]


def test_cli_layer_modes():
    for mode in ("dedupe", "features", "patterns",
                 "trading-repos", "frameworks", "fintechs",
                 "crypto-sites", "gemini-loop"):
        assert omni.main([mode]) == 0, mode


# ---- Gemini live door (2026-12-04): wired into the ONE decider seat

class _FakeGeminiResp:
    """MOCKED generateContent transport response (not a live call)."""

    def __init__(self, payload):
        self._body = omni.json.dumps(payload).encode()

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_gemini_no_key_off_zero_network(monkeypatch):
    def _raise(*a, **k):
        raise AssertionError("network attempted without a key")

    monkeypatch.setattr(omni.urllib.request, "urlopen", _raise)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    out = omni.gemini_generate("probe")
    assert out["state"] == "OFF"
    assert out["network_attempts"] == 0
    assert out["live_call_made"] is False
    assert out["text"] is None
    status = omni.gemini_status({})
    assert status["key_present"] is False
    assert status["status"] == "live-capable, key-gated"
    assert status["verified_live"] is False


def test_gemini_mocked_response_parses(monkeypatch):
    seen = {}

    def _fake(req, timeout=30):
        seen["url"] = req.full_url
        return _FakeGeminiResp({"candidates": [{"content": {
            "parts": [{"text": "MOCKED reply"}]}}]})

    monkeypatch.setattr(omni.urllib.request, "urlopen", _fake)
    out = omni.gemini_generate(
        "hello", env={"GEMINI_API_KEY": "mock-key"})
    assert out["state"] == "LIVE_RESPONSE"
    assert out["text"] == "MOCKED reply"
    assert out["response_sha256"] == omni.sha256_hex("MOCKED reply")
    assert out["request_sha256"] == omni.sha256_hex("hello")
    assert "mock-key" not in omni.canonical(out)
    assert ":generateContent" in seen["url"]
    assert "gemini-2.5-flash" in seen["url"]


def test_gemini_error_reported_not_faked():
    def _fail(req, timeout=30):
        raise OSError("simulated failure")

    out = omni.gemini_generate(
        "hello", env={"GEMINI_API_KEY": "mock-key"}, opener=_fail)
    assert out["state"] == "ERROR"
    assert out["text"] is None
    assert out["live_call_made"] is False


def test_gemini_wired_into_single_decider_not_a_new_feature():
    rep = omni.feature_inventory_report()
    assert rep["unique_features"] == 32
    assert "gemini_generate" in \
        omni.FEATURE_INVENTORY["council decider (Argon 4)"]
    decider = omni.argon4_decide(env={})
    assert decider["live_provider"]["provider"] == "google-gemini"
    assert decider["live_provider"]["key_present"] is False
    assert omni.main(["gemini"]) == 0
