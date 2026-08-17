# Test, Measurement, and Debug

Coverage: DMM, scope/probes, logic analyzer, load/supply, spectrum analyzer, VNA, bring-up, fault trees, isolation and regression.

Checks:

- Start unsafe/overcurrent cases with current limiting and damage prevention.
- Confirm symptom/setup before hypotheses.
- State expected result, instrument, probe point, bandwidth/sample limits and pass/fail.
- Consider loading, ground loops, aliasing, probe inductance, calibration and fixtures.
- Change one variable where possible; distinguish correlation, workaround, root cause, fix and regression.

Common failures: “check with a scope” without point/settings; random part replacement; trusting ringing with a long ground lead; claiming root cause after uncontrolled change.

Follow-up: safety → reproduce → expected/actual → hypotheses → setup → isolate → root cause → fix → regression/prevention.
