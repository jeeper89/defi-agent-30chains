import logging
log = logging.getLogger("monitor")

def monitor_step(state: dict) -> dict:
    # TODO: poll chain + providers; for now, seed demo metrics
    state.setdefault("metrics", {})
    state["metrics"].update({
        "tvl_30d_change": -0.05,
        "volatility_7d": 0.35,
        "lp_usd": 2_500_000,
        "proxy_upgradable": False,
        "can_mint": False,
        "owner_is_eoa": False,
        "timelock_days": 2
    })
    return state
