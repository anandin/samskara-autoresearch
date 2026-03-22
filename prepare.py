"""
prepare.py — Fixed Infrastructure (Annamaya)

Data preparation, evaluation metrics, and simulation engine.
This file is NEVER modified by the research agent.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
import json
import random

# ─── Fixed Constants ───────────────────────────────────────────────────────

DATA_DIR = Path("data")
RESULTS_DIR = Path("results")
SEEDS_FILE = DATA_DIR / "synthetic_seeds.json"
QUERIES_FILE = DATA_DIR / "test_queries.json"

# Test scenarios representing different cognitive challenges
TEST_QUERIES = [
    {"query": "What did we decide about the Q3 budget?", "domain": "finance", "complexity": "medium"},
    {"query": "Summarize the last 3 customer calls", "domain": "sales", "complexity": "high"},
    {"query": "Is this contract risky?", "domain": "legal", "complexity": "high"},
    {"query": "Who owns the API migration?", "domain": "engineering", "complexity": "low"},
    {"query": "What are our top priorities?", "domain": "strategy", "complexity": "medium"},
    {"query": "Why did the deal stall?", "domain": "sales", "complexity": "high"},
    {"query": "Schedule a review meeting", "domain": "operations", "complexity": "low"},
    {"query": "Compare our pricing to competitors", "domain": "strategy", "complexity": "medium"},
    {"query": "What did the CTO say about AI?", "domain": "engineering", "complexity": "medium"},
    {"query": "Remind me about the compliance deadline", "domain": "legal", "complexity": "low"},
]

# Vedic terminology mappings
VRITTI_TYPES = ["pramana", "vikalpa", "smriti", "viparyaya", "nidra"]
DOMAINS = ["finance", "sales", "legal", "engineering", "strategy", "operations"]

# ─── Data Structures ───────────────────────────────────────────────────────

@dataclass
class Seed:
    """A knowledge impression in Chitta."""
    id: int
    content: str
    entities: list[str]
    intent: str
    domain: str
    vritti_type: str
    karma_score: float = 0.0
    activation_count: int = 0
    effective_weight: float = 1.0
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_activated: str = field(default_factory=lambda: datetime.now().isoformat())

@dataclass  
class CognitiveCycle:
    """One decision cycle through the Antahkarana."""
    query: str
    domain: str
    complexity: str
    
    # Chitta activation results
    seeds_activated: list[int] = field(default_factory=list)
    stability_before: float = 1.0
    
    # Manas results
    manas_signal: str = ""
    manas_latency_ms: int = 0
    
    # Buddhi results  
    buddhi_recommendation: str = ""
    buddhi_confidence: float = 0.0
    buddhi_latency_ms: int = 0
    
    # Synthesis (if triggered)
    synthesis_triggered: bool = False
    final_decision: str = ""
    
    # Outcome (ground truth for evaluation)
    optimal_decision: str = ""
    actual_outcome_score: float = 0.0  # -1 to +1

# ─── Synthetic Data Generation ─────────────────────────────────────────────

def generate_synthetic_seeds(n: int = 100) -> list[Seed]:
    """Generate synthetic seed impressions for simulation."""
    seeds = []
    
    templates = [
        "Budget review meeting scheduled for {date} with {stakeholder}",
        "Customer {customer} expressed concern about {topic}",
        "Decision made: {decision} regarding {subject}",
        "{stakeholder} emphasized importance of {priority}",
        "Risk identified in {domain}: {risk_description}",
        "Q{quarter} {metric} increased by {percent}%",
        "{project} migration deadline moved to {date}",
        "Contract with {vendor} signed on {date}",
    ]
    
    stakeholders = ["CTO", "CEO", "VP Sales", "VP Engineering", "Legal", "Finance"]
    customers = ["Acme Corp", "TechStart", "GlobalSys", "MegaCorp", "StartupX"]
    topics = ["pricing", "timeline", "features", "support", "security"]
    decisions = ["prioritize", "deprioritize", "investigate", "postpone", "accelerate"]
    subjects = ["AI initiative", "cloud migration", "hiring plan", "budget reallocation"]
    priorities = ["speed", "quality", "cost reduction", "user experience", "compliance"]
    risks = ["vendor lock-in", "regulatory changes", "technical debt", "competition"]
    metrics = ["revenue", "churn", "adoption", "satisfaction", "efficiency"]
    vendors = ["AWS", "Azure", "Salesforce", "HubSpot", "Stripe"]
    
    for i in range(n):
        template = random.choice(templates)
        content = template.format(
            date=(datetime.now() - timedelta(days=random.randint(1, 90))).strftime("%Y-%m-%d"),
            stakeholder=random.choice(stakeholders),
            customer=random.choice(customers),
            topic=random.choice(topics),
            decision=random.choice(decisions),
            subject=random.choice(subjects),
            priority=random.choice(priorities),
            domain=random.choice(DOMAINS),
            risk_description=random.choice(risks),
            quarter=random.randint(1, 4),
            metric=random.choice(metrics),
            percent=random.randint(5, 50),
            project=random.choice(["API", "database", "frontend", "ML pipeline"]),
            vendor=random.choice(vendors),
        )
        
        # Vritti distribution (most are pramana, few viparyaya)
        vritti_weights = [0.5, 0.2, 0.2, 0.08, 0.02]
        vritti = random.choices(VRITTI_TYPES, weights=vritti_weights)[0]
        
        # Karma roughly correlates with recency and vritti
        base_karma = random.uniform(-0.5, 0.8)
        if vritti == "smriti":
            base_karma += 0.3
        elif vritti == "viparyaya":
            base_karma -= 0.3
        
        seeds.append(Seed(
            id=i,
            content=content,
            entities=list(set(random.sample(stakeholders + customers, k=random.randint(1, 3)))),
            intent=random.choice(["inform", "decide", "warn", "request", "update"]),
            domain=random.choice(DOMAINS),
            vritti_type=vritti,
            karma_score=max(-1.0, min(1.0, base_karma)),
            activation_count=random.randint(0, 20),
            effective_weight=random.uniform(0.1, 1.0),
        ))
    
    return seeds

def ensure_data():
    """Ensure synthetic data exists."""
    DATA_DIR.mkdir(exist_ok=True)
    RESULTS_DIR.mkdir(exist_ok=True)
    
    if not SEEDS_FILE.exists():
        seeds = generate_synthetic_seeds(100)
        with open(SEEDS_FILE, "w") as f:
            json.dump([s.__dict__ for s in seeds], f, indent=2)
        print(f"✓ Generated {len(seeds)} synthetic seeds")
    
    if not QUERIES_FILE.exists():
        with open(QUERIES_FILE, "w") as f:
            json.dump(TEST_QUERIES, f, indent=2)
        print(f"✓ Saved {len(TEST_QUERIES)} test queries")

def load_seeds() -> list[Seed]:
    """Load seeds from disk."""
    with open(SEEDS_FILE) as f:
        data = json.load(f)
    return [Seed(**s) for s in data]

def load_queries() -> list[dict]:
    """Load test queries."""
    with open(QUERIES_FILE) as f:
        return json.load(f)

# ─── Evaluation Metrics ────────────────────────────────────────────────────

def compute_decision_quality(cycles: list[CognitiveCycle]) -> float:
    """
    How often did Buddhi's recommendation match the optimal decision?
    """
    if not cycles:
        return 0.0
    
    scores = []
    for cycle in cycles:
        # Simulate: Buddhi confidence correlates with decision quality
        # With noise based on query complexity
        complexity_penalty = {"low": 0.05, "medium": 0.15, "high": 0.25}[cycle.complexity]
        quality = max(0.0, cycle.buddhi_confidence - complexity_penalty + random.uniform(-0.1, 0.1))
        scores.append(quality)
    
    return sum(scores) / len(scores)

def compute_memory_precision(cycles: list[CognitiveCycle], seeds: list[Seed]) -> float:
    """
    How relevant were the retrieved seeds to each query?
    """
    if not cycles:
        return 0.0
    
    scores = []
    for cycle in cycles:
        if not cycle.seeds_activated:
            scores.append(0.0)
            continue
        
        # Domain match is a proxy for relevance
        activated_seeds = [s for s in seeds if s.id in cycle.seeds_activated]
        domain_matches = sum(1 for s in activated_seeds if s.domain == cycle.domain)
        
        if activated_seeds:
            scores.append(domain_matches / len(activated_seeds))
        else:
            scores.append(0.0)
    
    return sum(scores) / len(scores)

def compute_karma_calibration(cycles: list[CognitiveCycle]) -> float:
    """
    How well did predicted karma match actual outcomes?
    """
    if not cycles:
        return 0.0
    
    # Buddhi confidence predicts karma direction
    # Higher confidence → positive outcome expected
    calibrations = []
    for cycle in cycles:
        predicted_sign = 1 if cycle.buddhi_confidence > 0.6 else -1 if cycle.buddhi_confidence < 0.4 else 0
        actual_sign = 1 if cycle.actual_outcome_score > 0 else -1 if cycle.actual_outcome_score < 0 else 0
        
        if predicted_sign == actual_sign:
            calibrations.append(1.0)
        elif predicted_sign == 0 or actual_sign == 0:
            calibrations.append(0.5)
        else:
            calibrations.append(0.0)
    
    return sum(calibrations) / len(calibrations)

def compute_stability(cycles: list[CognitiveCycle]) -> float:
    """
    Average mental stability across cycles.
    """
    if not cycles:
        return 0.0
    return sum(c.stability_before for c in cycles) / len(cycles)

def compute_latency(cycles: list[CognitiveCycle]) -> float:
    """
    Average response latency in milliseconds.
    """
    if not cycles:
        return 0.0
    return sum(c.manas_latency_ms + c.buddhi_latency_ms for c in cycles) / len(cycles)

def evaluate_configuration(config: dict, n_cycles: int = 50) -> dict[str, Any]:
    """
    Run a full evaluation of the current cognitive configuration.
    
    Simulates n_cycles of Antahkarana processing with the given config.
    Returns comprehensive metrics.
    """
    from train import Antahkarana
    
    seeds = load_seeds()
    queries = load_queries()
    
    # Initialize brain with config
    brain = Antahkarana(config)
    
    # Run simulation cycles
    cycles = []
    for i in range(n_cycles):
        query_data = random.choice(queries)
        cycle = brain.process_query(
            query=query_data["query"],
            domain=query_data["domain"],
            complexity=query_data["complexity"],
            available_seeds=seeds,
        )
        cycles.append(cycle)
    
    # Compute metrics
    metrics = {
        "decision_quality": compute_decision_quality(cycles),
        "memory_precision": compute_memory_precision(cycles, seeds),
        "karma_calibration": compute_karma_calibration(cycles),
        "stability": compute_stability(cycles),
        "latency_ms": compute_latency(cycles),
        "n_cycles": n_cycles,
        "timestamp": datetime.now().isoformat(),
    }
    
    # Add composite score
    metrics["composite_score"] = (
        metrics["decision_quality"] * 0.3 +
        metrics["memory_precision"] * 0.25 +
        metrics["karma_calibration"] * 0.25 +
        metrics["stability"] * 0.15 +
        max(0, 1 - metrics["latency_ms"] / 1000) * 0.05
    )
    
    return metrics

def get_baseline_metrics() -> dict[str, float]:
    """Load the most recent evaluation as baseline."""
    eval_file = RESULTS_DIR / "evaluations.jsonl"
    if not eval_file.exists():
        return {
            "decision_quality": 0.5,
            "memory_precision": 0.5,
            "karma_calibration": 0.5,
            "stability": 0.7,
            "latency_ms": 500,
            "composite_score": 0.5,
        }
    
    with open(eval_file) as f:
        lines = f.readlines()
        if lines:
            return json.loads(lines[-1])
    
    return {
        "decision_quality": 0.5,
        "memory_precision": 0.5,
        "karma_calibration": 0.5,
        "stability": 0.7,
        "latency_ms": 500,
        "composite_score": 0.5,
    }

def save_evaluation(metrics: dict):
    """Save evaluation results."""
    RESULTS_DIR.mkdir(exist_ok=True)
    eval_file = RESULTS_DIR / "evaluations.jsonl"
    with open(eval_file, "a") as f:
        f.write(json.dumps(metrics) + "\n")

# ─── Main ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("🧘 Samskara Autoresearch — Preparation Phase")
    print("=" * 60)
    
    ensure_data()
    
    # Load config and evaluate
    from train import get_config
    config = get_config()
    
    print("\n📊 Running baseline evaluation (50 cycles)...")
    metrics = evaluate_configuration(config, n_cycles=50)
    
    print(f"\n✓ Evaluation complete:")
    print(f"  Decision Quality:    {metrics['decision_quality']:.2%}")
    print(f"  Memory Precision:    {metrics['memory_precision']:.2%}")
    print(f"  Karma Calibration:   {metrics['karma_calibration']:.2%}")
    print(f"  Stability:           {metrics['stability']:.2%}")
    print(f"  Latency:             {metrics['latency_ms']:.0f}ms")
    print(f"  ─────────────────────────────────")
    print(f"  Composite Score:     {metrics['composite_score']:.2%}")
    
    save_evaluation(metrics)
    print(f"\n💾 Saved to results/evaluations.jsonl")
    print(f"\n🚀 Ready for autoresearch. Run: uv run research.py")
