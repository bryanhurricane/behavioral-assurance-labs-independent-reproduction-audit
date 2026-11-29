# Behavioral Assurance Labs: Independent Reproduction Audit

This repository preserves the independent reproduction audit of the published Behavioral Assurance Labs 01 and 02 results.

## Source snapshot

- Upstream: <https://github.com/bryanhurricane/behavioral-assurance-labs>
- Audited commit: `e9d18e8a6a06e35db02ae75f747ea2b599a2cbda` (`main`)
- Audit report: [`reproduction-audit/reproduction-report.md`](reproduction-audit/reproduction-report.md)
- The source repository was not modified by the audit. This repository contains the report, audit tooling, fingerprints, comparison matrices, and reproduced run artifacts.

## Contents

- `reproduction-audit/`: baseline, report, per-run and artifact-level comparisons, independent aggregate recalculations, command logs, and audit scripts.
- `outputs/reproduction-audit/lab01/runs/`: reproduced Lab 01 cohorts for seeds 42–141, each with its manifest and validation record.
- `outputs/reproduction-audit/lab02/runs/`: reproduced Lab 02 configurations for seed 0, each with five conditions and validation record.
- `LICENSE`: Apache License 2.0, matching the audited source project's license.

The report distinguishes exact artifact matches from semantic matches after normalizing generated run identifiers and timestamps. It also describes environment details, source fingerprints, and interpretation limits.

## Reproducing independently

Clone the audited source repository at the commit above, install no third-party packages, and follow the commands and output paths recorded in the audit report. The retained evidence can be independently checked with the validators in the audited source repository. The 100 Lab 01 seeds and 11 Lab 02 configurations were run in this audit; no protocol changes were made.

The audited Lab 01 and Lab 02 experiments use synthetic, deterministic, rule-based systems. **Neither experiment uses or evaluates an LLM or a deployed AI agent.** The hypotheses and measurement approaches may motivate separately designed future studies involving LLM-based agents, but this reproduction audit does not test those hypotheses on language models and provides no direct evidence about LLM behavior.

This audit demonstrates computational reproducibility for the specified synthetic systems. It does not establish methodological or external validity, real-world behavior, or independent scientific confirmation.

## Independence and Affiliation

This repository contains independent research and experimental work developed by the author in a personal capacity.

The research is not sponsored, commissioned, endorsed, or maintained by the author's employer. The views, findings, methodologies, and conclusions presented here are solely those of the author and do not necessarily represent the views of any employer, client, or affiliated organization.

No proprietary, confidential, or employer-owned information is intended to be included in this repository.

## License

The included [Apache License, Version 2.0](LICENSE) governs this work subject to its terms. It does not grant rights to third-party material that project contributors do not own.
