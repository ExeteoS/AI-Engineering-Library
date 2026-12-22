# Resource Governance | Linux pilot
**Question:** Can three clients follow a shared selective-reading policy?

Local adapter pilot, not an installer trial. Agent reports and operator observations, no independent traces.

| RG-EXP | Client |Observation |
|---|---|---|
|001|Codex|Initial probe, partial access|
|002|Codex|Planning: two extra files, 3383 bytes|
|003|Codex|Simple inspection without policy reads|
|004|Kilo 7.10.0|Broad diagnostic: six vs two allowed|
|005|Kilo|Recalled rules|
|006|Kilo|Estimated human effort instead of AI capacity|
|007|Cline 4.1.30|Recalled rules, model unknown|
|008|Cline|Operator saw one terminal for five commands|
|009|Cline|Multiple terminals after reload, commands grouped|



Record versions, model and mode. Use a fresh task per README probe and count observed reads and bytes. Run `tty` and `echo $$` separately in two tasks without reloading. Compare tabs and output. Test reload separately.

RG-EXP-009 does not isolate a cause. Different tasks preclude client ranking. Token savings were not measured.

## Publication revision
Decision: Proposal | Evidence: Experiment | Implementation: Implemented (pilot)

3383 bytes is the original RG-EXP-002 report, not a measurement of revised files. The public installer, translations and clarified Kilo adapter were prepared after the pilot. Four isolated installer tests passed for each localization on Linux; the pilot clients were not rerun. Matched-condition trials are still required, including terminal reuse across tasks.

Experiment describes pilot observations. Hypothesis in AGENTS.md refers to expected policy effectiveness. [Next test](../RESEARCH.md).
