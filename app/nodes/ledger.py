import logging, time
log = logging.getLogger("ledger")

def ledger_step(state: dict) -> dict:
    # Demo ledger: record one fill with a pretend gas+fee
    fills = [{
        "tx": state.get("tx_hash"),
        "amount_usd": 498.25,
        "gas_usd": 1.12,
        "dex_fee_usd": 0.30,
        "timestamp": int(time.time())
    }]
    state["fills"] = fills
    state["pnl_summary"] = {
        "realized_usd": -1.17,
        "unrealized_usd": 0.00,
        "fees_usd": 1.42
    }
    return state
