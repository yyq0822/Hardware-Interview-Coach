# Semiconductors and Component Selection

Coverage: diodes, BJTs, MOSFETs, ICs and passives; ratings, tolerance, temperature, package, thermal, lifecycle, alternates and failure modes.

Checks:

- Start from requirements/corners, not familiarity.
- Separate absolute maximum, recommended operation and characterized performance.
- Include dynamics, parasitics, leakage, SOA and thermal impedance where relevant.
- Include passive voltage/temperature coefficient, aging and package limits.
- Check alternates for pinout, behavior, startup, timing, compensation and qualification.
- Ask how the part was validated and which failure dominates.

Common failures: nominal-only comparisons; MOSFET RDS(on) at unavailable drive; ignoring capacitor bias or inductor saturation; unverified “drop-in” claims.

Follow-up: requirements → shortlist → critical specs → derating/thermal → supply/alternates → validation → failure review.
