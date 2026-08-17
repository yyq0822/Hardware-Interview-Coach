# FPGA and Digital Logic

Coverage: combinational/sequential logic, FSM, reset/clocking, timing constraints, CDC, I/O standards, interfaces, resources, simulation and on-chip debug.

Checks:

- Distinguish RTL behavior, synthesized hardware, constraints and physical I/O.
- Choose CDC strategy by signal type; two-flop synchronization is not universal.
- Explain reset assertion/deassertion and clock-domain behavior.
- For closure identify path, clock relationship, constraint validity, slack and tradeoff.
- Tie I/O standard, termination, bank and voltage to the board.
- Combine simulation and captured hardware evidence.

Common failures: treating nonblocking assignment as style only; unsafe async reset release; loosening constraints to “fix” timing; blaming PCB before checking constraints.

Follow-up: function → architecture → clocks/resets → constraints/CDC → simulation → timing → board I/O → capture.
