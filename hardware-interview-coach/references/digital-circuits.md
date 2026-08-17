# Digital Circuits and Interfaces

Coverage: CMOS levels, drive, pull-ups, timing, clocks, metastability, SPI/I2C/UART/CAN/USB, level shifting, reset, boot, memory and termination.

Checks:

- Name voltage domains and VIH/VIL/VOH/VOL margins; separate protocol behavior from electrical constraints.
- Balance pull-up rise time, current, capacitance and device limits.
- State reference edges, delays, skew, setup/hold and measurement points.
- For level shifting include direction, speed, startup, power sequencing and back-powering.
- Route high-speed physical questions to PCB/SI/PI too.

Common failures: habitual pull-up values; calling every failure noise; ignoring unpowered leakage; describing a protocol without hardware verification.

Follow-up: protocol → levels → timing budget → topology/termination → layout → waveform → fault behavior.
