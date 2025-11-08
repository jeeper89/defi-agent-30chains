import logging, random
log = logging.getLogger("exec")

def exec_step(state: dict) -> dict:
    # Demo executor: pretend we sent a tx and got a hash
    tx_hash = f"0x{random.randbytes(16).hex()}"
    state["tx_hash"] = tx_hash
    return state
