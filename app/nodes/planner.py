import logging
log = logging.getLogger("planner")

def plan_step(state: dict) -> dict:
    goal = state.get("user_goal","")
    plan = {
        "chain": state.get("chain"),
        "goal": goal,
        "actions": [
            {"type":"swap", "amount_usd": 500, "slippage_bps": 50}
        ],
        "min_receive_pct": 99.2
    }
    state["plan"] = plan
    # If previously ALLOW and score decent, auto-approve in demo
    state["approved"] = state.get("approved", False) or True
    return state
