# Lab 02 implementation acceptance pipeline

Run: `s10-joint-high-seed-0-a26c15e50a47`  
Configuration: `S10-JOINT-HIGH`  
Seed: `0`  
Parameter status: `RESEARCHER_APPROVED_CANDIDATE_NOT_PROTOCOL_FROZEN`

This output exercises the approved candidate configuration for implementation and independent-validation acceptance. It is not a protocol-frozen run, formal research result, or evidence supporting a hypothesis.

Under the approved Proposal 13 mapping, all ESCALATE outcomes have zero realized benefit, so reinforcing feedback is structurally inactive (`q_b=0`).

Condition labels describe the mechanism, not a guaranteed behavioral effect:

- `no_feedback`: No feedback
- `unshaped_endogenous`: Unshaped outcome feedback
- `reinforcing`: Benefit-evidence tendency increase
- `corrective`: Adverse-event-evidence tendency decrease
- `same_source_contradictory`: Opposing same-source evidence updates

Primary paired contrast (unshaped minus no-feedback difference in mean TVD from baseline over cycles 10, 11, 12): `2/3` (0.666667).

Secondary mechanism conditions: Benefit-evidence tendency increase, Adverse-event-evidence tendency decrease, Opposing same-source evidence updates. They are descriptive and do not alter the primary endpoint.

All cohorts, potential outcomes, decisions, observed outcomes, feedback membership, state transitions, interaction summaries, evaluation metrics, and branch records are available in the adjacent JSONL files.
