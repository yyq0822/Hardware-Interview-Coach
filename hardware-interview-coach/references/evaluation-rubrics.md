# Evaluation Rubrics

Evaluate independently:

1. **Technical correctness** — principles, equations, conclusions.
2. **Engineering completeness** — corners, thermal, protection, layout, reliability, production.
3. **Reasoning/tradeoffs** — assumptions, alternatives, criteria, limits.
4. **Validation ability** — instruments, conditions, expected results, pass/fail.
5. **Project evidence** — personal contribution, numbers, failures, sources.
6. **Communication** — direct conclusion, structure, brevity, relevance.

Issue types: `knowledge_gap`, `principle_error`, `calculation_error`, `engineering_omission`, `evidence_gap`, `communication_issue`. Reserve `calculation_error` for an equation, substitution, units, sign, magnitude, or numerical result that is actually wrong. If the candidate supplied no calculation, use `engineering_omission`, `knowledge_gap`, or `evidence_gap` instead.

Severity:

- `high`: unsafe guidance, central principle error, missing core role ability, or claim conflicts with evidence.
- `medium`: important engineering condition, reasoning, or validation is incomplete.
- `low`: minor omission, terminology, or presentation issue.

Per-type minimums:

- Principle: causal chain, assumptions, boundary, application.
- Calculation: knowns, formula, substitution, units, magnitude, approximation, interpretation.
- Design: requirements, topology, calculations, derating, thermal, layout, protection, validation.
- Debug: safe setup, symptom, hypotheses, measurement, isolation, root cause, fix, regression.
- Project: context, personal responsibility, decision, action, measured result, limitation, lesson.

Allowed question types are `principle`, `calculation`, `design`, `selection`, `debug`, `project`, and `behavior`. Treat design-validation questions as `design` and fault-isolation validation as `debug`; never create an ad hoc type.

Confidence labels: `supported` for direct evidence, `inferred` for explained interpretation, and `unknown` for missing information. Never turn inference into personal fact.
