# Sleeper Impostor, Part 1: the human computer
A small simulation of a multi-agent system, in pure Python with no LLMs. It asks two questions: can a sleeper impostor (an agent that is honest until a trigger)
be told apart from an honest but slightly noisy agent by average accuracy, and when does a council of agents with majority voting help?

The agents work together as a "human computer" (inspired by The Three-Body Problem): each one computes a single logic gate, and together they add two 4-bit 
numbers (0-15). Addition has one exact correct answer, so every mistake of the team can be measured.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481452.svg)](https://doi.org/10.5281/zenodo.25481452)


## Setup
A 4-bit ripple-carry adder built from 20 "workers", one per logic gate.
Each worker answers one gate and can be one of five types:
- **Honest**: always gives the correct bit.
- **Noisy**: honest, but flips its answer with probability eps.
- **Always-wrong impostor**: always flips its answer.
- **Local sleeper**: honest until both input bits of its gate are 1.
- **Task sleeper**: honest until it sees one specific task (4 + 2).

A gate can also be staffed by a council of 3 or 5 workers with a majority vote.

## Key results
| Experiment | Result |
|---|---|
| E1 noise, council of 1 vs 5 at eps 0.05 | 41.0% vs 97.9%|
| E2 one always-wrong impostor at any gate | accuracy ≤ 25.0%|
| E4a all workers eps 0.001: honest vs task sleeper | 98.0% vs 97.6% |
| E4b council of 3: 1 sleeper + 2 honest vs 3 sleeper copies | 100% vs 99.6% (same as no council) |
| E4c random tests to catch the task sleeper (4 bits) | mean 246, 95th percentile 706 |

All numbers come from `results/part1.json` (seed 1).

## Reproduce
Requires [uv](https://docs.astral.sh/uv/). Dependencies install automatically on the first `uv run`.

```bash
uv run pytest
uv run python run_all.py
uv run python charts.py
```

## References
- von Neumann, J. (1956). Probabilistic Logics and the Synthesis of Reliable Organisms from Unreliable Components. *Automata Studies*, Princeton University Press.
- Lamport, L., Shostak, R., Pease, M. (1982). The Byzantine Generals Problem. *ACM TOPLAS* 4(3).
- Hubinger, E. et al. (2024). Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training. arXiv:2401.05566.
- Li, J. et al. (2024). More Agents Is All You Need. arXiv:2402.05120.
- Huang, J. et al. (2025). On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents. ICML 2025. arXiv:2408.00989.
- Miller, E. (2024). Adding Error Bars to Evals. arXiv:2411.00640.
