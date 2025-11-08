import os
from typing import Dict, Any
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI

from .nodes.monitor_chain import monitor_step
from .nodes.risk_checks import risk_step
from .nodes.policy_gate import policy_step
from .nodes.planner import plan_step
from .nodes.executor import exec_step
from .nodes.ledger import ledger_step
from .nodes.notifier import notify_step

def initial_state(goal: str, chain: str) -> Dict[str, Any]:
    return {
        "user_goal": goal,
        "chain": chain,
        "policies": {},
        "adapters": {},
        "use_safe": True,
        "pnl_method": "FIFO"
    }

def build_graph():
    g = StateGraph(dict)
    g.add_node("monitor", monitor_step)
    g.add_node("risk", risk_step)
    g.add_node("policy", policy_step)
    g.add_node("plan", plan_step)
    g.add_node("exec", exec_step)
    g.add_node("ledger", ledger_step)
    g.add_node("notify", notify_step)
    g.add_edge("monitor","risk")
    g.add_edge("risk","policy")
    g.add_edge("policy","plan")
    g.add_conditional_edges("plan", lambda s: "exec" if s.get("approved") else "notify", {"exec":"exec","notify":"notify"})
    g.add_edge("exec","ledger")
    g.add_edge("ledger","notify")
    g.set_entry_point("monitor")
    return g.compile()

graph = build_graph()
