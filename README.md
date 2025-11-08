# DeFi Agent — 30 Chains (LangGraph)

A production-minded scaffold for a multi-chain DeFi agent with:
- Safety Score (0–100) + explainable breakdown
- Policy Gate (BLOCK/ALLOW + mitigations)
- WalletConnect + Gnosis Safe execution
- Gas-aware P&L (per-lot FIFO/LIFO)
- Alerts & approvals (Telegram/webhooks)
- Adapters for ~30 chains (EVM + non-EVM)

## Quick start
```bash
git clone <your-fork-url>
cd defi-agent-30chains
cp config/.env.template .env  # fill keys
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m app.run --goal "status"
```
or with Docker:
```bash
make up
```

## Config
- `config/chains.yaml` — 30 chains, router/wallet/exporter per chain
- `config/policies.yaml` — risk weights, hard blocks, mitigations, limits
- `.env` — API keys (OpenAI, RPCs, routers, Telegram)

## LangGraph flow
`monitor -> risk -> policy -> plan -> exec -> ledger -> notify`

## Deploy
- Local Docker (this repo)
- LangSmith Deployment (optional): set `LANGSMITH_API_KEY` and `LANGCHAIN_PROJECT` in `.env`
