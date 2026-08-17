# Optoelectronics, Fiber Sensing, and OFDR

Coverage: optical sources and drivers, photodiodes/APDs and analog front ends, fiber components and links, interferometry, optical sensing, optomechanics, acquisition/synchronization, calibration, and Optical Frequency Domain Reflectometry (OFDR).

Use the canonical domain key `optoelectronics-ofdr` in interview records.

## Core hardware checks

- Trace the complete signal chain: optical source → launch/coupling → device or fiber under test → receiver optics → photodetector → TIA/filter → ADC/FPGA or processor.
- State wavelength, optical power, linewidth/coherence, sweep range/rate, polarization, connector/fiber type, insertion/return loss, detector responsivity/bandwidth, electrical bandwidth, sampling rate, and dynamic-range requirements.
- Separate optical power, irradiance, photocurrent, voltage, and digital magnitude; keep dB, dBm, linear ratios, and reference planes consistent.
- Build a noise and saturation budget including shot noise, detector dark current, TIA thermal/current/voltage noise, laser RIN, ambient light, ADC noise, quantization, and receiver overload.
- Check laser current-driver noise, TEC stability, detector bias, TIA stability/capacitance, anti-alias filtering, ADC input drive, clock jitter, grounding, shielding, and power-rail coupling.
- Include connector cleanliness, bend loss, reflections, polarization sensitivity, temperature drift, mechanical alignment, eye safety, ESD, and calibration fixtures in validation.

## OFDR-specific checks

- Explain the swept-frequency coherent/interferometric principle: optical path delay becomes an electrical beat frequency; processing maps frequency or wavenumber samples to distance.
- Relate spatial resolution primarily to optical sweep bandwidth. State the convention and refractive/group index before using a formula such as `Δz ≈ c / (2 n_g Δf)`.
- Treat usable range, resolution, sweep rate, sampling rate, coherence length, linewidth, receiver bandwidth, and dynamic range as coupled design constraints.
- Address sweep nonlinearity. Describe reference-interferometer, k-clock, auxiliary-clock, or calibrated resampling methods rather than assuming uniform optical-frequency sampling.
- Define trigger and timing relationships among laser sweep, reference channel, measurement channel, ADC, FPGA/DMA, and processing. Quantify permissible latency, jitter, and clock drift when evidence exists.
- Explain balanced detection when used: common-mode/RIN rejection, optical balance, detector matching, CMRR, saturation, and the noise tradeoff.
- Consider polarization fading, multiple reflections, coherent artifacts, windowing, dispersion, temperature/strain cross-sensitivity, and calibration/reference traces.
- Validate with known reflectors or delay paths, repeatability tests, temperature sweeps, dynamic-range/linearity tests, and comparison against an independent length or event-position reference.

## Interview evaluation

Strong answers connect requirements to a defensible optical/electrical architecture, budgets, component choices, PCB/layout constraints, calibration, measured results, failure modes, and personal ownership. Do not accept algorithm-only descriptions when the role or project claim concerns hardware design.

Common failures:

- Describing OFDR as ordinary pulse time-of-flight reflectometry.
- Quoting resolution or range without sweep bandwidth, refractive index, sampling, or measurement conditions.
- Ignoring laser sweep linearity, coherence, polarization fading, receiver saturation, or calibration plane.
- Listing a photodiode, TIA, and ADC without bandwidth/noise/dynamic-range calculations.
- Claiming measured strain, temperature, or distance accuracy without reference method, uncertainty, repeatability, and cross-sensitivity controls.

Follow-up path:

```text
measurement requirement → optical principle → link/interferometer architecture
→ source and detector budgets → analog front end and sampling
→ synchronization/resampling → PCB/power/thermal/mechanical constraints
→ calibration → measured performance → failure analysis and redesign
```
