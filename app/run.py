import os, argparse, logging, json, time
from dotenv import load_dotenv
from .graph import graph, initial_state

load_dotenv()
logging.basicConfig(level=logging.INFO)
log = logging.getLogger("runner")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--goal", default="status", help="User goal, e.g., 'DCA $2k on Arbitrum into wstETH'")
    parser.add_argument("--chain", default="arbitrum")
    args = parser.parse_args()

    state = initial_state(goal=args.goal, chain=args.chain)
    log.info("Starting graph with goal=%s chain=%s", args.goal, args.chain)
    out = graph.invoke(state)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
