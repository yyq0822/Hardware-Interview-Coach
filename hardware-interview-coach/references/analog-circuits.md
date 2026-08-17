# Circuit Fundamentals and Analog

Coverage: KCL/KVL, equivalents, impedance, RC/RLC, devices, bias, op-amps, filters, ADC/DAC front ends, references, sensors, noise, drift, grounding.

Checks:

- State ideal assumptions and real-device limits; verify operating point before small-signal analysis.
- Track source/load impedance, common-mode range, input/output swing, GBW, slew rate, stability, tolerance and noise bandwidth.
- For ADC chains include range, source settling, anti-aliasing, reference, ENOB, protection, layout and validation.
- Connect each noise source to bandwidth, gain distribution and measurement.

Common failures: assuming op-amp inputs are always equal; ignoring rails/common mode; giving cutoff equations without loading/tolerance; adding capacitors without frequency/return-path reasoning.

Follow-up: requirement → bias → transfer function → non-ideal limits → tolerance/noise → layout → measurement.
