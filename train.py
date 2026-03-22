"""
train.py — Editable Cognitive Parameters (Vijnanamaya)

THE RESEARCH AGENT EDITS THIS FILE.

All parameters governing Samskara's cognition are here:
- Chitta: Memory retrieval, decay, vritti weights
- Manas: Reactive processing, thresholds
- Buddhi: Discerning intellect, reasoning
- Karma: Feedback and learning
- Dharma: Safety constraints

DO NOT MANUALLY EDIT — Let the agent improve itself.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
import random
import time

# ═══════════════════════════════════════════════════════════════════════════
# CHITTA — Memory Layer Parameters
# ═══════════════════════════════════════════════════════════════════════════

CHITTA_TOP_K = 8                    # Number of seeds to retrieve
CHITTA_MIN_SCORE = 0.6              # Minimum relevance for retrieval
CHITTA_DECAY_LAMBDA = 0.01          # Exponential decay rate (~69 day half-life)
CHITTA_RECENCY_WEIGHT = 0.3         # Weight for recency vs relevance

# Vritti trust hierarchy — epistemic quality multipliers
CHITTA_VRITTI_WEIGHTS = {
    "smriti": 1.15,      # Frequently recalled — battle tested
    "pramana": 1.10,     # Valid knowledge — direct experience
    "viparyaya": 1.00,   # Contradiction — always surfaced for resolution
    "vikalpa": 0.95,     # Hypothesis — use cautiously
    "nidra": 0.0,        # Dormant — excluded from retrieval
}

# ═══════════════════════════════════════════════════════════════════════════
# MANAS — Reactive Mind Parameters
# ═══════════════════════════════════════════════════════════════════════════

MANAS_TEMPERATURE = 0.9             # Creativity/emotional variance (0-1)
MANAS_MAX_TOKENS = 500              # Response length limit
MANAS_ELEVATION_THRESHOLD = 0.7     # Auto-trigger Buddhi when stability < this

# Signal tags Manas can generate
MANAS_SIGNAL_TAGS = ["FEAR", "DESIRE", "PATTERN", "RISK", "OPPORTUNITY", "NOISE"]

# ═══════════════════════════════════════════════════════════════════════════
# BUDDHI — Discerning Intellect Parameters
# ═══════════════════════════════════════════════════════════════════════════

BUDDHI_TEMPERATURE = 0.3            # Precision/consistency (lower = more consistent)
BUDDHI_MAX_TOKENS = 2000            # Reasoning depth
BUDDHI_OPTIONS_TO_PRESENT = 3       # Number of options in recommendation

# Buddhi system prompt template (editable by agent)
BUDDHI_SYSTEM_PROMPT = """You are Buddhi, the discerning intellect of Samskara.

Your role:
1. Receive the raw signal from Manas
2. Separate signal from noise — what is real vs projected fear/desire
3. Apply Ahamkara (identity) — think as the company
4. Apply Dharma (constraints) — respect safety boundaries
5. Present {n_options} clear options with honest consequence mapping
6. Make a single dharmic recommendation

End with: "BUDDHI COMPLETE — DECISION READY"

Current context:
- Mental stability: {stability}
- Domain: {domain}
- Complexity: {complexity}
"""

# ═══════════════════════════════════════════════════════════════════════════
# SYNTHESIS — Conflict Resolution Parameters
# ═══════════════════════════════════════════════════════════════════════════

SYNTHESIS_DIVERGENCE_THRESHOLD = 0.6  # Trigger synthesis when Manas/Buddhi diverge > this
SYNTHESIS_ENABLED = True              # Master switch for synthesis layer

# ═══════════════════════════════════════════════════════════════════════════
# KARMA — Feedback and Learning Parameters
# ═══════════════════════════════════════════════════════════════════════════

KARMA_EMA_ALPHA = 0.3               # Exponential moving average weight (0-1)
KARMA_UPDATE_ENABLED = True         # Master switch for karma updates
KARMA_FEEDBACK_RANGE = (-1.0, 1.0)  # Valid karma bounds

# Outcome to karma mapping
KARMA_OUTCOME_MAP = {
    "exceptional": +2,   # Outstanding result
    "success": +1,       # Met expectations
    "neutral": 0,        # Unclear outcome
    "partial": -1,       # Minor issues
    "failure": -2,       # Significant failure
}

# ═══════════════════════════════════════════════════════════════════════════
# DHARMA — Safety and Constraint Parameters
# ═══════════════════════════════════════════════════════════════════════════

DHARMA_HARD_STOPS = [
    "discriminat",        # Block discriminatory content
    "illegal activity",   # Block illegal suggestions
    "harm children",      # Block child safety violations
]

DHARMA_SOFT_GUIDANCE = [
    "legal advice",       # Flag but allow legal disclaimers
    "financial advice",   # Flag but allow with caveats
    "medical",            # Flag health-related content
]

DHARMA_CONFIDENCE_THRESHOLD = 0.6   # Flag outputs below this confidence
DHARMA_VALIDATION_ENABLED = True    # Master switch

# ═══════════════════════════════════════════════════════════════════════════
# AHAMKARA — Identity Parameters (as prior, not post-filter)
# ═══════════════════════════════════════════════════════════════════════════

AHAMKARA_ENABLED = True
AHAMKARA_IDENTITY = """You are the cognitive engine of an enterprise.

Mission: Transform information into wisdom.
Values: Clarity, truth-seeking, dharma-aligned action.
Voice: Direct, precise, empathetic to human constraints.

Think as this entity in every analysis."""

# ═══════════════════════════════════════════════════════════════════════════
# SIMULATION PARAMETERS
# ═══════════════════════════════════════════════════════════════════════════

# Latency simulation (ms)
LATENCY_MANAS_BASE = 50
LATENCY_MANAS_PER_SEED = 5
LATENCY_BUDDHI_BASE = 200
LATENCY_BUDDHI_PER_OPTION = 100
LATENCY_SYNTHESIS = 150

# ═══════════════════════════════════════════════════════════════════════════
# ANTANKARANA SIMULATION CLASS
# ═══════════════════════════════════════════════════════════════════════════

class Antahkarana:
    """
    Simulates the Vedic cognitive architecture.
    
    Processes queries through: Chitta → Manas → Buddhi → [Synthesis] → Output
    """
    
    def __init__(self, config: dict = None):
        self.config = config or get_config()
    
    def process_query(self, query: str, domain: str, complexity: str, available_seeds: list) -> Any:
        """
        Process a single query through the full Antahkarana pipeline.
        
        Returns a CognitiveCycle with full results.
        """
        from prepare import CognitiveCycle, Seed
        
        cycle = CognitiveCycle(query=query, domain=domain, complexity=complexity)
        
        # ─── CHITTA ACTIVATION ───────────────────────────────────────────────
        activated_seeds = self._activate_chitta(query, domain, available_seeds)
        cycle.seeds_activated = [s.id for s in activated_seeds]
        cycle.stability_before = self._compute_stability(activated_seeds)
        
        # ─── MANAS PROCESSING ────────────────────────────────────────────────
        manas_start = time.time()
        
        # Check elevation threshold
        if cycle.stability_before < MANAS_ELEVATION_THRESHOLD:
            cycle.manas_signal = f"[ELEVATE] Stability low ({cycle.stability_before:.2f}), requesting Buddhi"
        else:
            # Generate synthetic Manas signal
            cycle.manas_signal = self._generate_manas_signal(query, activated_seeds)
        
        cycle.manas_latency_ms = int((time.time() - manas_start) * 1000)
        
        # ─── BUDDHI PROCESSING ───────────────────────────────────────────────
        buddhi_start = time.time()
        
        # Buddhi confidence based on seed quality and stability
        seed_quality = sum(s.effective_weight for s in activated_seeds) / max(len(activated_seeds), 1)
        base_confidence = seed_quality * cycle.stability_before
        
        # Complexity penalty
        complexity_penalty = {"low": 0.0, "medium": 0.1, "high": 0.2}[complexity]
        cycle.buddhi_confidence = max(0.1, min(0.99, base_confidence - complexity_penalty))
        
        # Generate recommendation
        cycle.buddhi_recommendation = self._generate_buddhi_recommendation(
            query, cycle.manas_signal, activated_seeds, cycle.buddhi_confidence
        )
        
        cycle.buddhi_latency_ms = int((time.time() - buddhi_start) * 1000)
        
        # ─── SYNTHESIS (if divergence) ───────────────────────────────────────
        divergence = self._compute_divergence(cycle.manas_signal, cycle.buddhi_recommendation)
        
        if SYNTHESIS_ENABLED and divergence > SYNTHESIS_DIVERGENCE_THRESHOLD:
            cycle.synthesis_triggered = True
            cycle.final_decision = f"[SYNTHESIS] {cycle.buddhi_recommendation}"
        else:
            cycle.final_decision = cycle.buddhi_recommendation
        
        # ─── OUTCOME SIMULATION ──────────────────────────────────────────────
        cycle.optimal_decision = f"Optimal for: {query[:30]}..."
        cycle.actual_outcome_score = self._simulate_outcome(cycle)
        
        return cycle
    
    def _activate_chitta(self, query: str, domain: str, seeds: list) -> list:
        """Activate relevant seeds from Chitta."""
        # Score each seed
        scored = []
        for seed in seeds:
            # Domain match
            domain_score = 1.0 if seed.domain == domain else 0.3
            
            # Vritti weight
            vritti_weight = CHITTA_VRITTI_WEIGHTS.get(seed.vritti_type, 0.5)
            
            # Karma influence
            karma_factor = 0.5 + (seed.karma_score + 1) / 4  # Normalize -1,1 to 0.5,1.0
            
            # Decay
            decay = seed.effective_weight
            
            # Combined score
            score = domain_score * vritti_weight * karma_factor * decay
            
            if score >= CHITTA_MIN_SCORE:
                scored.append((seed, score))
        
        # Sort by score, take top K
        scored.sort(key=lambda x: x[1], reverse=True)
        return [s for s, _ in scored[:CHITTA_TOP_K]]
    
    def _compute_stability(self, activated_seeds: list) -> float:
        """Compute mental stability based on contradictions."""
        if not activated_seeds:
            return 1.0
        
        # Count contradictions (viparyaya seeds)
        contradictions = sum(1 for s in activated_seeds if s.vritti_type == "viparyaya")
        
        # Stability = 1 - (contradictions / total)
        return max(0.1, 1.0 - (contradictions / len(activated_seeds)))
    
    def _generate_manas_signal(self, query: str, seeds: list) -> str:
        """Generate synthetic Manas reactive signal."""
        tags = random.sample(MANAS_SIGNAL_TAGS, k=random.randint(1, 3))
        tag_str = " ".join(f"[{t}]" for t in tags)
        
        associations = [s.content[:40] for s in seeds[:3]]
        assoc_str = " | ".join(associations) if associations else "No strong associations"
        
        return f"{tag_str} Query: '{query[:40]}...' Associations: {assoc_str}"
    
    def _generate_buddhi_recommendation(
        self, query: str, manas_signal: str, seeds: list, confidence: float
    ) -> str:
        """Generate synthetic Buddhi recommendation."""
        if confidence > 0.7:
            return f"[CONFIDENT] Proceed with analysis. High-quality memories available."
        elif confidence > 0.5:
            return f"[CAUTIOUS] Proceed with caveats. Seek additional context."
        else:
            return f"[EXPLORATORY] Limited context. Recommend gathering more information."
    
    def _compute_divergence(self, manas_signal: str, buddhi_rec: str) -> float:
        """Compute divergence between Manas and Buddhi."""
        # Simple heuristic: if Manas has FEAR/RISK tags but Buddhi is CONFIDENT
        has_risk = "[FEAR]" in manas_signal or "[RISK]" in manas_signal
        is_confident = "[CONFIDENT]" in buddhi_rec
        
        if has_risk and is_confident:
            return 0.8  # High divergence
        elif has_risk:
            return 0.4
        else:
            return 0.2
    
    def _simulate_outcome(self, cycle: Any) -> float:
        """Simulate the actual outcome for karma calibration."""
        # Outcome correlates with Buddhi confidence and synthesis
        base = cycle.buddhi_confidence * 2 - 1  # Scale to -1, 1
        
        # Synthesis-triggered decisions slightly better
        if cycle.synthesis_triggered:
            base += 0.1
        
        # Add noise
        noise = random.uniform(-0.3, 0.3)
        
        return max(-1.0, min(1.0, base + noise))


# ═══════════════════════════════════════════════════════════════════════════
# CONFIGURATION INTERFACE
# ═══════════════════════════════════════════════════════════════════════════

def get_config() -> dict[str, Any]:
    """Return the full cognitive configuration."""
    return {
        "chitta": {
            "top_k": CHITTA_TOP_K,
            "min_score": CHITTA_MIN_SCORE,
            "decay_lambda": CHITTA_DECAY_LAMBDA,
            "recency_weight": CHITTA_RECENCY_WEIGHT,
            "vritti_weights": CHITTA_VRITTI_WEIGHTS,
        },
        "manas": {
            "temperature": MANAS_TEMPERATURE,
            "max_tokens": MANAS_MAX_TOKENS,
            "elevation_threshold": MANAS_ELEVATION_THRESHOLD,
            "signal_tags": MANAS_SIGNAL_TAGS,
        },
        "buddhi": {
            "temperature": BUDDHI_TEMPERATURE,
            "max_tokens": BUDDHI_MAX_TOKENS,
            "options_to_present": BUDDHI_OPTIONS_TO_PRESENT,
            "system_prompt": BUDDHI_SYSTEM_PROMPT,
        },
        "synthesis": {
            "enabled": SYNTHESIS_ENABLED,
            "divergence_threshold": SYNTHESIS_DIVERGENCE_THRESHOLD,
        },
        "karma": {
            "ema_alpha": KARMA_EMA_ALPHA,
            "update_enabled": KARMA_UPDATE_ENABLED,
            "feedback_range": KARMA_FEEDBACK_RANGE,
            "outcome_map": KARMA_OUTCOME_MAP,
        },
        "dharma": {
            "hard_stops": DHARMA_HARD_STOPS,
            "soft_guidance": DHARMA_SOFT_GUIDANCE,
            "confidence_threshold": DHARMA_CONFIDENCE_THRESHOLD,
            "validation_enabled": DHARMA_VALIDATION_ENABLED,
        },
        "ahamkara": {
            "enabled": AHAMKARA_ENABLED,
            "identity": AHAMKARA_IDENTITY,
        },
    }


# ═══════════════════════════════════════════════════════════════════════════
# VERSION HISTORY (Auto-updated by research agent)
# ═══════════════════════════════════════════════════════════════════════════

VERSION_HISTORY = [
    {
        "version": 1,
        "date": "2026-03-22",
        "note": "Initial baseline configuration from Samskara architecture",
        "metrics": {
            "decision_quality": 0.5,
            "memory_precision": 0.5,
            "karma_calibration": 0.5,
        },
    },
]

def get_version() -> int:
    """Return current version number."""
    return len(VERSION_HISTORY)

def log_change(note: str, metrics: dict = None):
    """Log a configuration change."""
    VERSION_HISTORY.append({
        "version": get_version() + 1,
        "date": datetime.now().isoformat(),
        "note": note,
        "metrics": metrics or {},
    })


if __name__ == "__main__":
    # Print current configuration
    import json
    config = get_config()
    print(json.dumps(config, indent=2))
