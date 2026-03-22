"""
research.py — Autoresearch Entry Point

The research agent runs this to execute the improvement loop.
"""

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

def run_evaluation() -> dict:
    """Run prepare.py and extract metrics."""
    result = subprocess.run(
        ["python", "prepare.py"],
        capture_output=True,
        text=True,
    )
    
    if result.returncode != 0:
        print(f"❌ Evaluation failed: {result.stderr}")
        return None
    
    # Load the saved metrics
    from prepare import get_baseline_metrics
    return get_baseline_metrics()

def git_commit(message: str):
    """Commit the current changes."""
    subprocess.run(["git", "add", "train.py"])
    subprocess.run(["git", "commit", "-m", message])

def git_revert():
    """Revert train.py to last committed state."""
    subprocess.run(["git", "checkout", "train.py"])

def format_delta(new: float, old: float) -> str:
    """Format a delta with sign and color indicator."""
    delta = new - old
    sign = "+" if delta >= 0 else ""
    return f"{sign}{delta:.3f}"

def run_experiment(budget_seconds: int = 300):
    """Run the autoresearch loop."""
    print("🔬 Samskara Autoresearch Agent")
    print("=" * 60)
    print(f"Time budget: {budget_seconds}s ({budget_seconds//60}m)")
    print()
    
    # Get baseline
    print("📊 Establishing baseline...")
    baseline = run_evaluation()
    if not baseline:
        print("❌ Failed to establish baseline")
        return
    
    print(f"Baseline composite score: {baseline['composite_score']:.3f}")
    print()
    
    # Research loop
    start_time = time.time()
    experiment_count = 0
    improvements = 0
    regressions = 0
    
    print("🧪 Starting research loop...")
    print("=" * 60)
    print()
    print("INSTRUCTIONS FOR RESEARCH AGENT:")
    print("1. Read train.py to understand current configuration")
    print("2. Form a hypothesis about which parameter to change")
    print("3. Edit train.py with ONE modification")
    print("4. Run 'uv run prepare.py' to evaluate")
    print("5. Compare results to baseline above")
    print("6. Commit if improved, revert if regressed")
    print("7. Repeat until time budget exhausted")
    print()
    print("Type 'done' when finished, or Ctrl+C to exit")
    print("=" * 60)
    print()
    
    # Interactive loop (in real usage, an AI agent would automate this)
    while time.time() - start_time < budget_seconds:
        elapsed = time.time() - start_time
        remaining = budget_seconds - elapsed
        
        print(f"\n⏱️  Time remaining: {remaining:.0f}s | "
              f"Experiments: {experiment_count} | "
              f"Improvements: {improvements} | "
              f"Regressions: {regressions}")
        
        cmd = input("\nCommand (eval/commit/revert/status/done): ").strip().lower()
        
        if cmd == "done" or cmd == "exit":
            break
        elif cmd == "eval" or cmd == "evaluate":
            print("\n📊 Running evaluation...")
            metrics = run_evaluation()
            if metrics:
                print(f"\nResults:")
                print(f"  decision_quality:  {baseline['decision_quality']:.3f} → {metrics['decision_quality']:.3f} ({format_delta(metrics['decision_quality'], baseline['decision_quality'])})")
                print(f"  memory_precision:  {baseline['memory_precision']:.3f} → {metrics['memory_precision']:.3f} ({format_delta(metrics['memory_precision'], baseline['memory_precision'])})")
                print(f"  karma_calibration: {baseline['karma_calibration']:.3f} → {metrics['karma_calibration']:.3f} ({format_delta(metrics['karma_calibration'], baseline['karma_calibration'])})")
                print(f"  stability:         {baseline['stability']:.3f} → {metrics['stability']:.3f} ({format_delta(metrics['stability'], baseline['stability'])})")
                print(f"  latency_ms:        {baseline['latency_ms']:.0f} → {metrics['latency_ms']:.0f} ({format_delta(metrics['latency_ms'], baseline['latency_ms'])})")
                print(f"  ─────────────────────────────────────")
                print(f"  composite_score:   {baseline['composite_score']:.3f} → {metrics['composite_score']:.3f} ({format_delta(metrics['composite_score'], baseline['composite_score'])})")
                
                experiment_count += 1
                if metrics['composite_score'] > baseline['composite_score'] + 0.01:
                    print("\n✅ IMPROVEMENT detected")
                elif metrics['composite_score'] < baseline['composite_score'] - 0.01:
                    print("\n❌ REGRESSION detected")
                else:
                    print("\n➖ NEUTRAL change")
        elif cmd == "commit":
            msg = input("Commit message: ").strip()
            if msg:
                git_commit(msg)
                improvements += 1
                print(f"✓ Committed: {msg}")
                # Update baseline after commit
                baseline = run_evaluation()
        elif cmd == "revert":
            git_revert()
            regressions += 1
            print("✓ Reverted train.py")
        elif cmd == "status":
            result = subprocess.run(["git", "status", "--short"], capture_output=True, text=True)
            print(result.stdout or "No changes")
        else:
            print("Unknown command. Use: eval, commit, revert, status, done")
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 RESEARCH SESSION SUMMARY")
    print("=" * 60)
    print(f"Duration: {time.time() - start_time:.0f}s")
    print(f"Experiments: {experiment_count}")
    print(f"Improvements committed: {improvements}")
    print(f"Regressions reverted: {regressions}")
    print()
    
    # Show git log
    result = subprocess.run(
        ["git", "log", "--oneline", "-10"],
        capture_output=True,
        text=True,
    )
    if result.stdout:
        print("Recent commits:")
        print(result.stdout)
    
    print("\n✓ Research session complete")
    print("View full evolution: git log --all --oneline --graph")

def main():
    parser = argparse.ArgumentParser(description="Samskara Autoresearch Agent")
    parser.add_argument(
        "--budget",
        type=int,
        default=300,
        help="Time budget in seconds (default: 300 = 5 minutes)",
    )
    args = parser.parse_args()
    
    try:
        run_experiment(budget_seconds=args.budget)
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        sys.exit(0)

if __name__ == "__main__":
    main()
