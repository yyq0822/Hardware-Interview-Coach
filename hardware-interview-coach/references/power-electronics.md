# Power Electronics

Coverage: LDO, buck/boost/buck-boost/flyback, power trees, ripple, losses, compensation, sequencing, protection, gate drive, sensing, thermal and batteries.

Checks:

- Start with input range, output/current/tolerance, transient, noise, efficiency, size, cost and isolation.
- Calculate duty, ripple, peak/RMS currents, component stress, loss and temperature where relevant.
- Check inductor saturation, capacitor DC bias/ESR, MOSFET drive/SOA and thermal derating.
- Include startup, inrush, short, reverse current, UVLO/OVP/OCP/OTP as relevant.
- Discuss hot loop, switch node, feedback return and capacitor placement.
- Validate across line, load, temperature, transient, startup and fault cases.

Common failures: selecting from nominal ratings only; unconditioned efficiency claims; copying reference designs without checking conditions.

Follow-up: requirements → topology → calculations → stress → control → layout → thermal/protection → validation.
