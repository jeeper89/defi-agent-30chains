import logging
log = logging.getLogger("risk")

def _score(metrics: dict) -> tuple[int, dict]:
    # Simple demo scoring; replace with real scanners + heuristics
    score = 100
    breakdown = {}

    if metrics.get("proxy_upgradable"): 
        score -= 20; breakdown["proxy_upgradable"] = -20
    if metrics.get("can_mint"):
        score -= 20; breakdown["can_mint"] = -20
    if metrics.get("lp_usd", 0) < 1_000_000:
        score -= 15; breakdown["lp_depth"] = -15
    if metrics.get("tvl_30d_change", 0) < -0.5:
        score -= 15; breakdown["tvl_drawdown"] = -15
    if metrics.get("volatility_7d", 0) > 0.8:
        score -= 10; breakdown["volatility"] = -10

    return max(0, score), breakdown

def risk_step(state: dict) -> dict:
    metrics = state.get("metrics", {})
    score, breakdown = _score(metrics)
    state["safety_score"] = score
    state["safety_breakdown"] = breakdown
    return state
