# MCU and Embedded Hardware

Coverage: MCU selection, clock/reset/boot/debug, memory, GPIO, ADC, timers, buses, low power, watchdog, bring-up and hardware/firmware isolation.

Checks:

- Justify parts through performance, peripherals, memory, power, package, cost, supply, tools and lifecycle.
- Verify clock startup/accuracy/load, reset supervision, boot straps, default pins, debug and production programming.
- For ADC include reference, source impedance, acquisition time, calibration, grounding and noise.
- For low power provide state currents, duty cycles and system budget.
- During debug check rails/reset/clock/bus evidence before firmware assumptions.

Common failures: choosing familiarity; ignoring reset/boot pin state; quoting one current number; relying only on logs.

Follow-up: requirements → selection → minimum system → interfaces → power states → bring-up → isolation → production.
