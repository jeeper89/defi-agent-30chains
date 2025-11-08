import logging
log = logging.getLogger("notify")

def notify_step(state: dict) -> dict:
    # Demo notifier: just add a message
    state["notifications"] = [f"Executed plan on {state.get('chain')}: tx {state.get('tx_hash')}"]
    return state
