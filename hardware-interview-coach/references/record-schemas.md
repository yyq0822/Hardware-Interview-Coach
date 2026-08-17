# Persistent Record Schemas

Store UTF-8 JSON below `<workspace>/.interview-coach/`. Preserve original source text separately from analysis.

## Project fact

```json
{"id":"project-tinysdr","name":"TinySDR","verifiedFacts":[{"fact":"Used nRF54L15","source":"resume:path-or-id"}],"unverifiedClaims":[{"claim":"Improved performance 30%","reason":"measurement missing"}],"missingFacts":["PCB stackup"],"experienceLevel":"debugged","updatedAt":"2026-08-17T00:00:00Z"}
```

## Interview question

```json
{"id":"q-001","question":"Why this sampling rate?","answer":"...","followUps":[],"domains":["mcu-embedded-hardware"],"type":"selection","sourceEvidence":"exact excerpt","confirmed":true}
```

Types: `principle`, `calculation`, `design`, `selection`, `debug`, `project`, `behavior`.

## Weakness

```json
{"id":"weakness-sampling","key":"system-design:sampling-rate-rationale","category":"engineering_omission","title":"Cannot justify sampling-rate selection","description":"Missing bandwidth and throughput tradeoff.","severity":"medium","status":"active","occurrenceCount":1,"firstSeenAt":"2026-08-17T00:00:00Z","lastSeenAt":"2026-08-17T00:00:00Z","evidence":[{"interviewId":"interview-001","questionId":"q-001","excerpt":"..."}]}
```

Categories: `knowledge_gap`, `principle_error`, `calculation_error`, `engineering_omission`, `evidence_gap`, `communication_issue`. Statuses: `active`, `reviewing`, `to_verify`, `mastered`.

Use stable `<domain>:<specific-concept>` keys. Never merge only because categories match.

## Review task

```json
{"id":"task-001","weaknessId":"weakness-sampling","type":"verbal-answer","title":"Explain sampling-rate selection","instruction":"Cover bandwidth, aliasing and throughput.","completionCriteria":"Includes assumptions, tradeoff and validation.","status":"todo","createdAt":"2026-08-17T00:00:00Z"}
```

Task statuses: `todo`, `doing`, `to_verify`, `mastered`, `skipped`.

Update rules: preserve IDs/timestamps; append evidence; increment only for a new confirmed question; never mark mastered after one reading; keep AI conclusions separate from verified facts.
