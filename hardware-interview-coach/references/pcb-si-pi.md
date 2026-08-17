# PCB, Signal Integrity, and Power Integrity

Coverage: stackup, planes, return current, impedance, placement, decoupling, vias, differential pairs, crosstalk, termination, PDN and connectors.

Checks:

- Tie rules to edge rate, current path, frequency, geometry or fabrication capability.
- Follow the complete signal-and-return loop; distinguish data rate, rise time, bandwidth and propagation delay.
- For pairs include reference continuity, coupling, skew, vias and breakout.
- For decoupling include target impedance/current transient, loop inductance, bias and placement.
- State how constraints were derived, reviewed and measured.

Common failures: universal spacing rules; “short is always enough”; length matching across plane breaks; capacitor lists without loop reasoning.

Follow-up: interface/edge → stackup → impedance/return → routing → discontinuities → measurement → correction.
