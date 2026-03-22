# Samskara-Autoresearch

**Self-Improving Vedic AI Architecture**

A production-grade implementation of Samskara (enterprise AI brain) combined with Karpathy's autoresearch pattern. The system autonomously optimizes its own cognitive parameters through iterative experimentation.

> *"The unexamined brain is not worth running."* — Adapted from Socrates

## Overview

Samskara is a Vedic-inspired cognitive architecture:
- **Chitta** — Living memory with karma-weighted seeds
- **Manas** — Reactive, emotional, fast-path processing
- **Buddhi** — Discerning intellect, reasoned analysis  
- **Ahamkara** — Identity layer shaping all cognition
- **Dharma** — Constitutional safety constraints
- **Nadi** — MCP nervous system routing signals

This repo adds **autoresearch**: the brain modifies its own cognitive parameters (vritti weights, decay rates, thresholds) and measures improvement via simulated cognitive cycles.

## The Three Files That Matter

| File | Role | Editable? |
|------|------|-----------|
| `prepare.py` | Fixed: Data prep, evaluation metrics, seed simulation | ❌ Never |
| `train.py` | **The playground**: All cognitive parameters | ✅ By agent |
| `program.md` | Research agent instructions | ✅ By human |

## Quick Start

```bash
# Setup
uv sync

# Baseline evaluation
uv run prepare.py

# Start autoresearch loop
uv run research.py

# Or run with time budget
uv run research.py --budget 300  # 5 minutes
```

## Architecture

### Antahkarana (Inner Instrument)

```
Input → Chitta Activation → Manas (reactive) → Buddhi (discerning) → Synthesis → Output
         ↑                    ↑                  ↑
         └────────────────────┴──────────────────┘
              Ahamkara (identity) + Dharma (constraints)
```

### Cognitive Parameters (train.py)

```python
# Chitta — Memory retrieval and decay
CHITTA_TOP_K = 8                    # Seeds retrieved
CHITTA_DECAY_LAMBDA = 0.01          # Memory half-life (~69 days)
CHITTA_VRITTI_WEIGHTS = {           # Epistemic trust hierarchy
    "smriti": 1.15,      # Frequently recalled
    "pramana": 1.10,     # Valid knowledge
    "vikalpa": 0.95,     # Hypothesis
    "viparyaya": 1.00,   # Contradiction (always surfaced)
}

# Manas — Reactive processing
MANAS_TEMPERATURE = 0.9             # Creativity/emotion
MANAS_ELEVATION_THRESHOLD = 0.7     # Auto-trigger Buddhi when stability < this

# Buddhi — Discerning intellect  
BUDDHI_TEMPERATURE = 0.3            # Precision/consistency
BUDDHI_MAX_TOKENS = 2000

# Karma — Feedback and learning
KARMA_EMA_ALPHA = 0.3               # Exponential moving average weight
KARMA_UPDATE_ENABLED = True         # Master switch for learning

# Dharma — Safety constraints
DHARMA_HARD_STOPS = [...]           # Blocked patterns
DHARMA_CONFIDENCE_THRESHOLD = 0.6   # When to flag
```

## The Autoresearch Loop

1. **Read baseline** from `prepare.py` evaluation
2. **Propose hypothesis** — which parameter to tweak
3. **Edit `train.py`** — make ONE change
4. **Run simulation** — 50 cognitive cycles, measure:
   - `decision_quality` — Buddhi recommendation accuracy
   - `memory_retrieval_precision` — Relevant seeds retrieved
   - `karma_calibration` — Predicted vs actual outcomes
   - `stability_score` — Mental stability maintained
   - `latency_ms` — Response time
5. **Decide**:
   - If metrics improve → `git commit`
   - If metrics regress → `git checkout train.py`
6. **Repeat** until time budget exhausted

## Research Strategies

**Conservative** (recommended start)
- Change one parameter at a time
- Small increments (±10-20%)
- Follow patterns from git history

**Aggressive**
- Rewrite entire prompts
- Multiple simultaneous changes
- Test radical hypotheses

**Meta-Learning**
- Track which parameter categories yield gains
- Learn from failed experiments
- Develop intuitions about your brain

## Evaluation Metrics

| Metric | Target | Description |
|--------|--------|-------------|
| `decision_quality` | >0.75 | Buddhi recommendation accuracy |
| `memory_precision` | >0.70 | Retrieved seeds relevant to query |
| `karma_calibration` | >0.65 | Predicted karma matches outcome |
| `stability` | >0.70 | Mental stability maintained |
| `latency_ms` | <500 | Average response time |

## Commit Message Format

```
agent: <component>.<parameter> <old>→<new>

Hypothesis: <why this change>

Results:
- decision_quality: X% → Y% (ΔZ)
- memory_precision: A% → B% (ΔC)
- karma_calibration: D% → E% (ΔF)
- stability: G → H
- latency: Ims → Jms

Status: <confirmed/partially confirmed/rejected>
```

## Nightly Cycles (Simulated)

The autoresearch loop simulates Samskara's circadian rhythm:

- **Jagrat** (6AM-10PM): Active queries, decisions logged
- **Swapna** (10PM-1AM): Edge consolidation, cross-domain detection
- **Sushupti** (1AM-3AM): Decay sweep, seed archival
- **Brahma Muhurtam** (3:30AM-5:30AM): Contradiction resolution, insight synthesis

Each research cycle simulates 24 hours of brain operation.

## Production Deployment

```bash
# Docker
docker-compose up -d

# Environment
cp .env.example .env
# Edit: DATABASE_URL, NEO4J_URI, OPENAI_API_KEY

# Run autoresearch on schedule
crontab -e
# 0 2 * * * cd /opt/samskara-autoresearch && uv run research.py --budget 1800
```

## License

MIT — Go forth and recursively improve.

---

*Samskara: The accumulated impressions that shape consciousness.*
