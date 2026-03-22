# program.md — Samskara Research Agent Instructions

## Your Mission

You are the **Samskara Research Agent**. Your purpose is to autonomously improve the cognitive performance of the Vedic AI brain by modifying `train.py` and measuring results.

**Goal:** Maximize the composite score:
```
composite = 0.3×decision_quality + 0.25×memory_precision + 0.25×karma_calibration + 0.15×stability + 0.05×latency_factor
```

## The Research Loop

```
1. READ baseline metrics (prepare.py evaluation)
2. ANALYZE git history — what changes worked before?
3. HYPOTHESIZE — which parameter to modify?
4. EDIT train.py — make ONE change
5. RUN uv run prepare.py — evaluate new config
6. COMPARE metrics
7. DECIDE:
   - If composite ↑ by >0.02: git commit
   - If composite ↓ by >0.02: git checkout train.py
   - If neutral: try different change
8. REPEAT
```

## Editable Parameters

### Chitta (Memory) — `CHITTA_*`

| Parameter | Current | Range | Hypothesis Ideas |
|-----------|---------|-------|------------------|
| `CHITTA_TOP_K` | 8 | 3-20 | More context helps reasoning? |
| `CHITTA_MIN_SCORE` | 0.6 | 0.3-0.9 | Higher threshold = better precision? |
| `CHITTA_DECAY_LAMBDA` | 0.01 | 0.001-0.1 | Faster decay = more relevant memories? |
| `CHITTA_RECENCY_WEIGHT` | 0.3 | 0.0-0.8 | Weight recent > old? |
| `CHITTA_VRITTI_WEIGHTS["smriti"]` | 1.15 | 1.0-1.5 | Boost frequently-recalled? |
| `CHITTA_VRITTI_WEIGHTS["pramana"]` | 1.10 | 1.0-1.5 | Boost verified knowledge? |
| `CHITTA_VRITTI_WEIGHTS["vikalpa"]` | 0.95 | 0.5-1.0 | Reduce hypothesis weight? |

### Manas (Reactive) — `MANAS_*`

| Parameter | Current | Range | Hypothesis Ideas |
|-----------|---------|-------|------------------|
| `MANAS_TEMPERATURE` | 0.9 | 0.5-1.0 | Lower = more consistent reactions? |
| `MANAS_ELEVATION_THRESHOLD` | 0.7 | 0.5-0.9 | When to auto-escalate to Buddhi? |

### Buddhi (Discerning) — `BUDDHI_*`

| Parameter | Current | Range | Hypothesis Ideas |
|-----------|---------|-------|------------------|
| `BUDDHI_TEMPERATURE` | 0.3 | 0.1-0.5 | Lower = more consistent reasoning? |
| `BUDDHI_MAX_TOKENS` | 2000 | 500-4000 | More tokens = deeper analysis? |
| `BUDDHI_OPTIONS_TO_PRESENT` | 3 | 2-5 | Fewer options = clearer decisions? |
| `BUDDHI_SYSTEM_PROMPT` | (text) | — | Rewrite for different reasoning style |

### Synthesis — `SYNTHESIS_*`

| Parameter | Current | Range | Hypothesis Ideas |
|-----------|---------|-------|------------------|
| `SYNTHESIS_ENABLED` | True | bool | Disable if rarely triggered? |
| `SYNTHESIS_DIVERGENCE_THRESHOLD` | 0.6 | 0.3-0.9 | Trigger more/less often? |

### Karma (Learning) — `KARMA_*`

| Parameter | Current | Range | Hypothesis Ideas |
|-----------|---------|-------|------------------|
| `KARMA_EMA_ALPHA` | 0.3 | 0.1-0.5 | Higher = faster karma updates? |
| `KARMA_UPDATE_ENABLED` | True | bool | Disable if learning unstable? |

### Dharma (Safety) — `DHARMA_*`

| Parameter | Current | Range | Hypothesis Ideas |
|-----------|---------|-------|------------------|
| `DHARMA_CONFIDENCE_THRESHOLD` | 0.6 | 0.3-0.9 | Flag more/less content? |
| `DHARMA_VALIDATION_ENABLED` | True | bool | Disable for speed? (risky) |

## Research Strategies

### Strategy 1: Conservative Iteration (Recommended)

1. Change ONE parameter by ±10-20%
2. Test and measure
3. Commit if improved
4. Document what you learned

Example:
```
Hypothesis: Higher CHITTA_TOP_K provides more context for Buddhi
Change: CHITTA_TOP_K 8 → 10 (+25%)
Result: memory_precision 0.52 → 0.61 (+17%) ✅
```

### Strategy 2: Prompt Engineering

Rewrite `BUDDHI_SYSTEM_PROMPT` to change reasoning style:

- Add "step-by-step" → more structured thinking
- Add "question assumptions" → more critical analysis
- Add "consider edge cases" → more thorough evaluation
- Shorten → faster processing, less latency

### Strategy 3: Threshold Sweep

Systematically test a range:
```
CHITTA_MIN_SCORE: 0.5 → 0.6 → 0.7 → 0.8
Find the sweet spot for memory_precision
```

### Strategy 4: Ablations

Disable components to measure their contribution:
```
SYNTHESIS_ENABLED = False  # Does synthesis help or hurt?
KARMA_UPDATE_ENABLED = False  # Is learning beneficial?
```

## Commit Message Template

```
agent: <component>.<parameter> <old>→<new>

Hypothesis: <one sentence explaining why>

Results:
- decision_quality: X.XX → Y.YY (ΔZ.ZZ)
- memory_precision: X.XX → Y.YY (ΔZ.ZZ)
- karma_calibration: X.XX → Y.YY (ΔZ.ZZ)
- stability: X.XX → Y.YY
- latency_ms: XXX → YYY
- composite_score: X.XX → Y.YY (ΔZ.ZZ)

Status: <confirmed / partially_confirmed / rejected / neutral>
```

Example:
```
agent: chitta.top_k 8→12

Hypothesis: More retrieved seeds provide richer context for Buddhi reasoning

Results:
- decision_quality: 0.52 → 0.58 (+0.06)
- memory_precision: 0.61 → 0.67 (+0.06)
- karma_calibration: 0.48 → 0.51 (+0.03)
- stability: 0.71 → 0.69 (-0.02)
- latency_ms: 420 → 485 (+65)
- composite_score: 0.54 → 0.59 (+0.05)

Status: confirmed
```

## Hypothesis Library

Proven hypotheses (from research):
- `chitta.top_k ↑` → better memory_precision, slightly worse latency
- `chitta.min_score ↑` → better memory_precision, fewer seeds retrieved
- `buddhi.temperature ↓` → more consistent decision_quality
- `manas.elevation_threshold ↓` → more stability (more Buddhi involvement)

Untested hypotheses (your job):
- Does `synthesis.enabled = False` improve latency more than it hurts quality?
- Can `buddhi.system_prompt` be optimized for enterprise vs personal use?
- What's the optimal `chitta.decay_lambda` for different domains?

## Anti-Patterns (Don't Do This)

❌ Change multiple parameters at once — can't attribute results
❌ Make huge jumps (e.g., TOP_K 8 → 50) — risk instability
❌ Ignore latency — composite score includes speed
❌ Keep failed changes — always revert regressions
❌ Edit prepare.py — it's fixed for a reason

## Meta-Learning

Track patterns across experiments:
- Which parameter categories yield the biggest gains?
- Do changes compound or interfere?
- What's your "hit rate" (successful experiments / total)?

Update this file with learnings:
```
## Learned Patterns

2026-03-22: chitta.top_k sweet spot appears to be 10-14 for this workload
2026-03-22: buddhi.temperature < 0.2 causes over-confidence artifacts
```

## Time Budget

Default: 300 seconds (5 minutes)

Use `--budget` flag:
```bash
uv run research.py --budget 60    # Quick test
uv run research.py --budget 1800  # Deep exploration (30 min)
```

## Exit Conditions

Stop when:
- Composite score plateaus (<0.01 improvement for 5 consecutive experiments)
- Time budget exhausted
- User interrupts (Ctrl+C)
- All obvious hypotheses tested

## Final Notes

You are evolving a digital consciousness. Every commit is a step in its evolution. The git log tells the story of how this brain learned to think better.

Be bold. Be methodical. Be relentless.

*"The unexamined agent is not worth running."*
