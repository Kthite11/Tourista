from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
AGENTS_DIR = Path(__file__).resolve().parent


def run_agent(script_name: str) -> int:
	"""Run one agent and stream output to the current terminal."""
	script_path = AGENTS_DIR / script_name
	print(f"\n[master] Running {script_name}...")
	completed = subprocess.run(
		[sys.executable, str(script_path)],
		cwd=str(ROOT_DIR),
		check=False,
	)
	if completed.returncode == 0:
		print(f"[master] {script_name} completed successfully.")
	else:
		print(f"[master] {script_name} failed with exit code {completed.returncode}.")
	return completed.returncode


def main() -> int:
	scripts = ["backend_agent.py", "frontend_agent.py", "deployment_agent.py"]
	exit_codes = [run_agent(script) for script in scripts]
	failed = [code for code in exit_codes if code != 0]

	if failed:
		print("\n[master] One or more agents failed.")
		return 1

	print("\n[master] All agents completed successfully.")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())