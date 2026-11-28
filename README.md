# M11 — Harness memory intervention and longitudinal rot

M11 studies a preregistered memory intervention inside Claude Code with one pinned model, on fresh original hidden-test tasks, retaining the estimated cost of every attempt, then studies the treatments along sequential feature chains. Openbench already supplies harness comparisons; M11's contribution is the controlled intervention and its separate longitudinal experiment. Codex is an optional secondary system comparison and may remain unrun. Status: not yet measured.

The 2026-11-13 SoftwareFactory conversion allows one offline local journey: `python -m m11 status`, `python -m m11 demo --offline`, and `MetadataStore` reload covered by `tests/test_sfconv_journey.py` (2/2 passed on 2026-11-28 with `PYTHONPATH=src python -m unittest tests.test_sfconv_journey`). That journey is not instrument acceptance. Continuation facts live in the private OUTER `../agentops/CURRENT.md`. P0 remains pending.

Source construction remains under a delegated ruling that permits private construction with P0 pending. The instrument must not admit independent data or claim scientific acceptance until independent P0 passes. The format documents were accepted during the earlier preparation phase; this does not establish instrument acceptance. See the private OUTER `../planning/promoted/PLAN-M11-v1.md` and `../DEFERRED-VALIDATION.md`. Source is published on GitHub.

The integrated format specifications are:

- [Shared harness and treatment contracts](docs/contracts/README.md).
- [Independent admission and custody format](docs/admission/FORMAT.md).
- [Scheduling, authorization, money and longitudinal protocols](docs/protocol/README.md).
- [Analysis and rot metrics](docs/metrics/CONTRACT.md).
- [Escaped reporting and exports](docs/report/CONTRACT.md).

These documents contain no executed admission receipt, independent evaluation data, measured result or verified native capability. Source integration checkpoints remain runtime-unverified. Cross-document reconciliation and the scoped construction ruling are tracked in the private OUTER run records; the promoted plan and recorded ruling control the work.

Design references: openbench, eth-sri/agentbench, SprocketLab/slop-code-bench; no third-party source copied or license asserted.
