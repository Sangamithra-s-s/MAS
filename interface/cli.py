import argparse
from main import main as run_main

def cli():
    parser = argparse.ArgumentParser(description="Multi-Agent Autonomous AI System CLI")
    parser.add_argument("command", choices=["run", "server"], help="Command to execute")
    parser.add_argument("--goal", type=str, help="User goal to pass to the agents", default="")
    
    args = parser.parse_args()
    
    if args.command == "run":
        if args.goal:
            # You could pass goal down or just use default main
            print(f"Running custom goal (mocking CLI injection): {args.goal}")
        run_main()
    elif args.command == "server":
        print("Starting FastAPI Server...")
        import subprocess
        # Assumes running from venv
        subprocess.run(["uvicorn", "interface.api_server:app", "--reload", "--host", "0.0.0.0", "--port", "8000"])

if __name__ == "__main__":
    cli()
