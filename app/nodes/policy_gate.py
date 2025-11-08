import logging
log = logging.getLogger("policy")

def policy_step(state: dict) -> dict:
    s = state.get("safety_score", 0)
    m = state.get("metrics", {})
    # Hard blocks (demo)
    if m.get("proxy_upgradable") and m.get("can_mint") and m.get("lp_usd",0) < 1_000_000:
        state["policy_decision"] = "BLOCK"
        state["policy_reasons"] = ["proxy+mint+low-liquidity"]
        state["approved"] = False
        return state
    # Allow with mitigations
    mitigs = []
    if s < 75:
        mitigs += ["reduce_allocation:0.5", "tighten_slippage:50%", "require_safe_threshold:2"]
    state["policy_decision"] = "ALLOW"
    state["mitigations"] = mitigs
    state["approved"] = True if s >= 60 else False
    return state
