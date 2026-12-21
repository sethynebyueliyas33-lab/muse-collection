---
name: defect-loop
description: Systematic defect discovery, fixing and verification loop for code audits. Use when auditing a codebase or fixing latent defects.
---
# Defect Loop (adopted 2026-12-14, source Chisiki1/muse-agent-operations-kit MIT, adapted)
Four phases, boundaries strict:
1. Derivation: enumerate population mechanically (files/functions), trace behaviour, check defect classes: state transition, race, persistence, numeric, limits, idempotency. Register anomalies immediately. No fixing in this phase.
2. Preparation: freeze population, materials, and pass definition BEFORE changing anything. Pass definition must not include self-made gates that only the fixer can pass.
3. Fixing: produce changes only against frozen list. New discoveries go back to phase 1 list, not fixed on the fly.
4. Final check: verify frozen candidate as a whole, population derived from target structure, differential equivalence where possible.
Record: each defect = symptom, root cause, fix, verification evidence (command + exit code). No evidence, not done.
