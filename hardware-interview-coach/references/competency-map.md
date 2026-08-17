# Electronic Hardware Competency Map

Use for resume/JD alignment. Evaluate evidence, not keyword presence.

| Area | Foundation | Applied | Strong evidence |
|---|---|---|---|
| Analog | bias, gain, impedance, filters | noise, ADC front ends, stability | calculations match measurements |
| Digital | logic levels, timing, buses | level shifting, clocks, interfaces | margin analysis and waveforms |
| Power | LDO, buck/boost, efficiency | compensation, sequencing, protection | transient and thermal validation |
| MCU | clock, reset, boot, GPIO | interfaces, memory, low power | bring-up and fault isolation |
| PCB/SI/PI | stackup, return, decoupling | impedance, crosstalk, PDN | justified and measured constraints |
| EMC/ESD | coupling, filtering, grounding | protection/layout controls | pre-compliance debug evidence |
| RF | matching, S-parameters | RF layout, link budget, antennas | calibrated RF measurements |
| Optoelectronics/OFDR | sources, detectors, fiber optics, interferometry | optical/electrical budgets, TIA/ADC, sweep synchronization | calibrated range/resolution/noise measurements |
| FPGA | synchronous logic, timing | CDC, constraints, interfaces | timing closure and hardware debug |
| Components | ratings, tolerance, derating | alternates, thermal, lifecycle | qualification/failure analysis |
| Test/debug | instrument basics | hypothesis-driven isolation | root cause, fix, regression proof |
| Manufacturing | DFM/DFT, tolerance | yield, fixtures, process limits | production issue closure |
| System | requirement decomposition | architecture/tradeoffs | traceable verification and lessons |

Evidence levels: `mentioned`, `used`, `designed`, `debugged`, `owned-to-production`. Never promote without explicit evidence.
