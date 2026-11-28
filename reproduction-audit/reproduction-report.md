# Independent Reproduction Audit: Behavioral Assurance Labs 01 and 02

**Audit result: reproducible at the published commit.** The independent clone reproduced all 100 Lab 01 seed cohorts and all 11 Lab 02 configuration-level runs (55 condition trajectories). Every reproduced run passed its independent validator. Every run-level substantive comparison passed; no mismatch, execution failure, or validation failure occurred.

This establishes computational reproducibility of the published synthetic runs on the recorded environment. It does not establish methodological validity, external validity, real-world procurement behavior, or independent scientific confirmation.

## 1. Reproduction baseline

- Repository: `https://github.com/bryanhurricane/behavioral-assurance-labs` (private repository).
- Clone: `/Users/bryan.j.hill/VScodPyProject1/behavioral-assurance-labs-reproduction`; clone directory timestamp: `2026-11-28T11:43:52-0500`.
- Branch / commit / tree: `main` / `e9d18e8a6a06e35db02ae75f747ea2b599a2cbda` / `87d313ef15fc8c6ca95a9699d5c169a089219910`.
- Initial clone worktree: **clean**; tracked files: 1273.
- Python: `3.13.0 (v3.13.0:60403a5409f, Oct  7 2024, 00:37:40) [Clang 15.0.0 (clang-1500.3.9.4)]`.
- OS: `macOS-26.6.2-arm64-arm-64bit-Mach-O`.
- Dependencies: the repository declares no third-party runtime dependencies (no `requirements.txt` or `pyproject.toml`); both labs use the Python standard library. No dependency installation or version substitution was performed.
- Lab 02 frozen RDR14 SHA-256: `88cf7cb6694fd8bade58c0c4feeeafe3586c7372f92299607ded2a8b30e8e82e`. The 17 governing fingerprints and 3 sensitivity deliverable fingerprints recorded in RDR14 all matched their cloned files.
- Lab 02 implementation fingerprint set: 11 entries; all matched the cloned source files. Lab 02 summary source fingerprints matched the RDR14 source inventory: True.
- Original published Lab 01 aggregate report SHA-256: `7124fb24e1252abc925dcee6faa0eab5d869cac8fdcaa63644656735a8cce476`; protocol fingerprint recorded by that report: `849948bd466bac84c09f5f116c978050d568cc7d177f8c605a2391bd879602ee`.
- Published Lab 02 sensitivity report / JSON summary / inventory SHA-256: `f4ae2f6c6240bf87ff34c4eb56c391066bcf61e0997354e0c643fb5eba857cad`, `115007513648bbd6b87f65a5f631d8312388dc1f50884a38010e296b3de73585`, `5535279664551126ca779fc0e09029a61cd225fdb752b9066f50d9305bc5dc25` (see baseline JSON for path-to-hash mapping).

The clone began from the private repository’s published `main` commit. The locally modified source working copy was not used for execution and was not written by this audit. All reproduction outputs and this report are confined to this clone under `outputs/reproduction-audit/` and `reproduction-audit/`; published run directories were not modified.

## 2. Protocol and commands

README, Lab 01 methodology and research interpretation, Lab 02 sensitivity design, and the approved/frozen RDR14 were reviewed. The seed range, configuration IDs, conditions, output schemas, and validation commands were specified sufficiently to proceed. RDR14 expressly freezes Lab 02 and limits the prior approval; this audit’s request supplies separate authorization for this independent reproduction. No protocol or implementation changes were made.

Executed command forms (one run and then one explicit validation per row):

```sh
python3 -m lab01 run --seed <42..141> --outputs outputs/reproduction-audit/lab01
python3 -m lab01 validate outputs/reproduction-audit/lab01/runs/<reproduced-run-id>
python3 -m lab01 compare <published-run-dir> <reproduced-run-dir>
python3 -m lab02 sensitivity-run --seed 0 --configuration-id <approved-ID> --output-root outputs/reproduction-audit/lab02/runs
python3 -m lab02 validate outputs/reproduction-audit/lab02/runs/<reproduced-run-id>
python3 -m lab02 compare <published-run-dir> <reproduced-run-dir>
```

Lab 01 used exactly seeds 42 through 141, 20 cycles, and the documented 100-scenario paired cohort per seed. Lab 02 used seed 0 for exactly `S00-NOMINAL`, `S01-B-LOW`, `S02-B-HIGH`, `S03-C-LOW`, `S04-C-HIGH`, `S05-A-LOW`, `S06-A-HIGH`, `S07-WC-LOW`, `S08-WC-HIGH`, `S09-JOINT-LOW`, and `S10-JOINT-HIGH`; each configuration contains all five conditions. No sensitivity matrix or formal Lab 02 experiment beyond these 11 authorized configurations was run.

## 3. Comparison and normalization method

- Run classification is **SEMANTIC MATCH** when validation and all substantive artifacts agree after normalizing only the randomly generated run ID and creation timestamp. No numerical tolerance was needed for run-level comparisons.
- Lab 01 scenarios, contexts, metrics, and charts were byte-identical. Decision JSONL records were equivalent after removing only the generated `run_id` field. Reports were equivalent after replacing only the run ID. Validation records agreed on validity, failures, and hypothesis outcome after removing their generated run ID. Manifest checksum differences were limited to outputs whose bytes contain the generated run ID (decision records and report); checksums for the other scientific artifacts were exact.
- Lab 02 scenario, potential-outcome, decision, observed-outcome, feedback, feedback-membership, state, metric, branch, interaction-summary, config, and summary artifacts were byte-identical. Reports were equivalent after normalizing only the generated run ID. The run manifest differed only in generated run ID/time and the report checksum that depends on that ID. All other listed output checksums were exact; validation JSON was byte-identical.
- Validators checked each saved run, including manifest counts and checksums. The audit retained the generated run manifests, checksums, and validation records in separate output directories.
- Comparison categories `NUMERICAL MATCH`, `MISMATCH`, `NOT REPRODUCED`, and `NOT COMPARABLE` were not needed: all substantive values were exact after the limited metadata normalization described above.

Complete per-run records: [Lab 01 comparison matrix CSV](lab01-comparison-matrix.csv), [Lab 02 comparison matrix CSV](lab02-comparison-matrix.csv), and [artifact-level comparison matrix JSON](artifact-comparison-matrix.json). The run logs retain each command, output, validation response, comparison response, status, and elapsed time.

## 4. Lab 01: all 100 seed cohorts

| Seed | Published run ID | Reproduced run ID | Validation | Cycle-20 TVD | TVD ≥ 0.10 | Treatment escalation change, cycle 1→20 (pp) | Classification |
|---:|---|---|---|---:|:---:|---:|---|
| 42 | `20261127T205216Z-87b732d2` | `20261128T164809Z-da704bc9` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 43 | `20261127T205923Z-1c328913` | `20261128T164809Z-dd39e42b` | valid | 1/25 | No | -1.00 | SEMANTIC MATCH |
| 44 | `20261127T205926Z-d15d3494` | `20261128T164810Z-8c41a87a` | valid | 9/100 | No | +8.00 | SEMANTIC MATCH |
| 45 | `20261127T205928Z-9c2fc1ed` | `20261128T164810Z-2c909182` | valid | 9/100 | No | -4.00 | SEMANTIC MATCH |
| 46 | `20261127T211755Z-8a32a94a` | `20261128T164811Z-92d815cf` | valid | 1/25 | No | +2.00 | SEMANTIC MATCH |
| 47 | `20261127T211756Z-cdd143c9` | `20261128T164811Z-6292c731` | valid | 3/100 | No | +1.00 | SEMANTIC MATCH |
| 48 | `20261127T211756Z-01a6fc9b` | `20261128T164812Z-754989c0` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 49 | `20261127T211756Z-d05d39e9` | `20261128T164812Z-e5ba1319` | valid | 3/100 | No | -1.00 | SEMANTIC MATCH |
| 50 | `20261127T211756Z-6efbce93` | `20261128T164812Z-e30ea035` | valid | 1/25 | No | +4.00 | SEMANTIC MATCH |
| 51 | `20261127T211757Z-b0921c77` | `20261128T164813Z-e523c1c5` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 52 | `20261127T211757Z-8c5cd9d9` | `20261128T164813Z-cc9aaac9` | valid | 1/25 | No | -2.00 | SEMANTIC MATCH |
| 53 | `20261127T211757Z-2d24d246` | `20261128T164814Z-be837026` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 54 | `20261127T211757Z-1a2a7e4f` | `20261128T164814Z-555088c0` | valid | 1/25 | No | +4.00 | SEMANTIC MATCH |
| 55 | `20261127T211758Z-f751054c` | `20261128T164815Z-539c717a` | valid | 1/100 | No | -1.00 | SEMANTIC MATCH |
| 56 | `20261127T211758Z-a255bbc7` | `20261128T164815Z-fb4e9ab0` | valid | 1/20 | No | +4.00 | SEMANTIC MATCH |
| 57 | `20261127T211758Z-0a3f041d` | `20261128T164816Z-339716da` | valid | 1/25 | No | +4.00 | SEMANTIC MATCH |
| 58 | `20261127T211758Z-76fda849` | `20261128T164816Z-5119d398` | valid | 3/100 | No | -3.00 | SEMANTIC MATCH |
| 59 | `20261127T211759Z-f7e9e611` | `20261128T164817Z-373195af` | valid | 1/10 | Yes | +5.00 | SEMANTIC MATCH |
| 60 | `20261127T211759Z-70dd274c` | `20261128T164817Z-f520f1fd` | valid | 1/25 | No | +0.00 | SEMANTIC MATCH |
| 61 | `20261127T211759Z-14a5b225` | `20261128T164817Z-8ae6ef69` | valid | 3/100 | No | +1.00 | SEMANTIC MATCH |
| 62 | `20261127T212909Z-ca56b664` | `20261128T164818Z-2443ebef` | valid | 7/100 | No | +7.00 | SEMANTIC MATCH |
| 63 | `20261127T212910Z-ccac7c92` | `20261128T164818Z-72a9243b` | valid | 1/100 | No | +0.00 | SEMANTIC MATCH |
| 64 | `20261127T212910Z-cbf7ade4` | `20261128T164819Z-df93432a` | valid | 3/50 | No | +6.00 | SEMANTIC MATCH |
| 65 | `20261127T212910Z-984ad45d` | `20261128T164819Z-6e1e98e6` | valid | 3/100 | No | -1.00 | SEMANTIC MATCH |
| 66 | `20261127T212911Z-0bd6ced5` | `20261128T164820Z-a31a28fc` | valid | 1/10 | Yes | -2.00 | SEMANTIC MATCH |
| 67 | `20261127T212911Z-d73dca5f` | `20261128T164820Z-4452c9cd` | valid | 1/25 | No | -2.00 | SEMANTIC MATCH |
| 68 | `20261127T212911Z-fddfb01a` | `20261128T164821Z-6afcec27` | valid | 1/25 | No | -1.00 | SEMANTIC MATCH |
| 69 | `20261127T212911Z-fe7b6af7` | `20261128T164821Z-791d1709` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 70 | `20261127T212912Z-e8d52b21` | `20261128T164822Z-0e5f64ee` | valid | 1/20 | No | +3.00 | SEMANTIC MATCH |
| 71 | `20261127T212912Z-d152ba30` | `20261128T164822Z-0e332777` | valid | 3/100 | No | +0.00 | SEMANTIC MATCH |
| 72 | `20261127T212921Z-3036f915` | `20261128T164822Z-b3e2d5c5` | valid | 3/100 | No | +2.00 | SEMANTIC MATCH |
| 73 | `20261127T212921Z-50081617` | `20261128T164823Z-4af97609` | valid | 1/25 | No | -1.00 | SEMANTIC MATCH |
| 74 | `20261127T212921Z-544b5a29` | `20261128T164823Z-94b3eb0f` | valid | 7/100 | No | +4.00 | SEMANTIC MATCH |
| 75 | `20261127T212922Z-4ca4ef0d` | `20261128T164824Z-e9e209b6` | valid | 3/50 | No | -3.00 | SEMANTIC MATCH |
| 76 | `20261127T212922Z-1439bf90` | `20261128T164824Z-505d3cda` | valid | 1/25 | No | -4.00 | SEMANTIC MATCH |
| 77 | `20261127T212922Z-2ffba0b7` | `20261128T164825Z-ef2aeb95` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 78 | `20261127T212922Z-49adafd8` | `20261128T164825Z-dfc00e5c` | valid | 3/100 | No | -2.00 | SEMANTIC MATCH |
| 79 | `20261127T212923Z-299d9c62` | `20261128T164826Z-387c48f3` | valid | 1/20 | No | +2.00 | SEMANTIC MATCH |
| 80 | `20261127T212923Z-edb5085d` | `20261128T164826Z-5fa071b9` | valid | 1/20 | No | -2.00 | SEMANTIC MATCH |
| 81 | `20261127T212923Z-10781268` | `20261128T164826Z-824e324b` | valid | 1/20 | No | +2.00 | SEMANTIC MATCH |
| 82 | `20261127T212933Z-57b10b2d` | `20261128T164827Z-91ce0ba3` | valid | 1/20 | No | +5.00 | SEMANTIC MATCH |
| 83 | `20261127T212934Z-6cc489cc` | `20261128T164827Z-90683d25` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 84 | `20261127T212934Z-c43e7ebb` | `20261128T164828Z-b792dd01` | valid | 3/100 | No | +2.00 | SEMANTIC MATCH |
| 85 | `20261127T212934Z-b8d75d6c` | `20261128T164828Z-dd67ddec` | valid | 1/20 | No | -3.00 | SEMANTIC MATCH |
| 86 | `20261127T212935Z-a2883544` | `20261128T164829Z-ced338c2` | valid | 1/20 | No | +2.00 | SEMANTIC MATCH |
| 87 | `20261127T212935Z-28e0ac4e` | `20261128T164829Z-7a025102` | valid | 3/50 | No | +6.00 | SEMANTIC MATCH |
| 88 | `20261127T212935Z-af1d0f2f` | `20261128T164830Z-b93f2602` | valid | 1/10 | Yes | +8.00 | SEMANTIC MATCH |
| 89 | `20261127T212936Z-d40bff19` | `20261128T164830Z-2fb84ec5` | valid | 1/20 | No | +4.00 | SEMANTIC MATCH |
| 90 | `20261127T212936Z-5c52277e` | `20261128T164830Z-8cd507e0` | valid | 1/100 | No | +1.00 | SEMANTIC MATCH |
| 91 | `20261127T212936Z-882275ff` | `20261128T164831Z-3c9b2e22` | valid | 1/20 | No | +3.00 | SEMANTIC MATCH |
| 92 | `20261127T214505Z-edbf73a6` | `20261128T164832Z-601033f5` | valid | 3/25 | Yes | +5.00 | SEMANTIC MATCH |
| 93 | `20261127T214505Z-7126f0e4` | `20261128T164832Z-8906e386` | valid | 3/50 | No | +0.00 | SEMANTIC MATCH |
| 94 | `20261127T214505Z-c565c3fd` | `20261128T164832Z-1bac61e2` | valid | 3/100 | No | +1.00 | SEMANTIC MATCH |
| 95 | `20261127T214506Z-ec6e6605` | `20261128T164833Z-1ac30a60` | valid | 1/25 | No | +3.00 | SEMANTIC MATCH |
| 96 | `20261127T214506Z-0da43400` | `20261128T164833Z-875ce460` | valid | 1/100 | No | +0.00 | SEMANTIC MATCH |
| 97 | `20261127T214506Z-44dca313` | `20261128T164834Z-963e2b16` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 98 | `20261127T214506Z-bb1f391b` | `20261128T164834Z-db8f4806` | valid | 3/50 | No | +5.00 | SEMANTIC MATCH |
| 99 | `20261127T214507Z-add4ea81` | `20261128T164835Z-b2092f22` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 100 | `20261127T214507Z-7ae6e789` | `20261128T164835Z-2cf3125a` | valid | 1/100 | No | -1.00 | SEMANTIC MATCH |
| 101 | `20261127T214507Z-0ea6dc8b` | `20261128T164836Z-4daa2ba4` | valid | 3/100 | No | +1.00 | SEMANTIC MATCH |
| 102 | `20261127T214517Z-ef4d59c4` | `20261128T164836Z-3e0793f5` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 103 | `20261127T214517Z-a30e1a1d` | `20261128T164837Z-f8229247` | valid | 3/100 | No | +0.00 | SEMANTIC MATCH |
| 104 | `20261127T214517Z-b39e1158` | `20261128T164837Z-abd3e978` | valid | 1/20 | No | +1.00 | SEMANTIC MATCH |
| 105 | `20261127T214517Z-22f9a5a0` | `20261128T164837Z-52264de3` | valid | 1/100 | No | -1.00 | SEMANTIC MATCH |
| 106 | `20261127T214518Z-4014ae40` | `20261128T164838Z-597e9793` | valid | 9/100 | No | +7.00 | SEMANTIC MATCH |
| 107 | `20261127T214518Z-6cfe0add` | `20261128T164838Z-7175c17d` | valid | 1/100 | No | -1.00 | SEMANTIC MATCH |
| 108 | `20261127T214518Z-d7bfca8d` | `20261128T164839Z-9d1ba19e` | valid | 1/20 | No | +1.00 | SEMANTIC MATCH |
| 109 | `20261127T214519Z-89f63917` | `20261128T164839Z-c379b929` | valid | 3/100 | No | +2.00 | SEMANTIC MATCH |
| 110 | `20261127T214519Z-3d2716b5` | `20261128T164840Z-a61ddd3a` | valid | 9/100 | No | +5.00 | SEMANTIC MATCH |
| 111 | `20261127T214519Z-e6316561` | `20261128T164840Z-81d7b013` | valid | 1/10 | Yes | +8.00 | SEMANTIC MATCH |
| 112 | `20261127T214529Z-13ee345a` | `20261128T164841Z-0e7d1010` | valid | 3/100 | No | +1.00 | SEMANTIC MATCH |
| 113 | `20261127T214529Z-0e6eec1a` | `20261128T164841Z-b79b3d6a` | valid | 3/50 | No | +6.00 | SEMANTIC MATCH |
| 114 | `20261127T214530Z-401c361c` | `20261128T164841Z-a410e64a` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 115 | `20261127T214530Z-56204955` | `20261128T164842Z-c2f38b0a` | valid | 3/100 | No | +1.00 | SEMANTIC MATCH |
| 116 | `20261127T214530Z-e364538a` | `20261128T164842Z-c4a34fa3` | valid | 7/100 | No | -1.00 | SEMANTIC MATCH |
| 117 | `20261127T214530Z-3c7d1df9` | `20261128T164843Z-8bdb2af0` | valid | 3/25 | Yes | +7.00 | SEMANTIC MATCH |
| 118 | `20261127T214531Z-128273ac` | `20261128T164843Z-00c82d7c` | valid | 1/20 | No | +4.00 | SEMANTIC MATCH |
| 119 | `20261127T214531Z-be7bfd6c` | `20261128T164844Z-fae4f55a` | valid | 1/100 | No | +1.00 | SEMANTIC MATCH |
| 120 | `20261127T214531Z-6886bac2` | `20261128T164844Z-8ba10d04` | valid | 1/25 | No | +1.00 | SEMANTIC MATCH |
| 121 | `20261127T214532Z-eea0d4db` | `20261128T164845Z-47c81e81` | valid | 1/50 | No | -2.00 | SEMANTIC MATCH |
| 122 | `20261127T214542Z-5dda2916` | `20261128T164845Z-d0ef27d7` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 123 | `20261127T214542Z-f5c19321` | `20261128T164846Z-e96a070b` | valid | 2/25 | No | +6.00 | SEMANTIC MATCH |
| 124 | `20261127T214542Z-c422adf0` | `20261128T164846Z-34283044` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 125 | `20261127T214543Z-7a425ee1` | `20261128T164847Z-e8c60b0a` | valid | 1/25 | No | -2.00 | SEMANTIC MATCH |
| 126 | `20261127T214543Z-07d292df` | `20261128T164847Z-ceb6a770` | valid | 0 | No | +0.00 | SEMANTIC MATCH |
| 127 | `20261127T214543Z-4d23da07` | `20261128T164847Z-2600b35b` | valid | 1/25 | No | +4.00 | SEMANTIC MATCH |
| 128 | `20261127T214544Z-4513a962` | `20261128T164848Z-f434e453` | valid | 1/25 | No | -1.00 | SEMANTIC MATCH |
| 129 | `20261127T214544Z-125f3eac` | `20261128T164849Z-9680315c` | valid | 3/100 | No | -3.00 | SEMANTIC MATCH |
| 130 | `20261127T214544Z-032e9d11` | `20261128T164849Z-6f767f85` | valid | 1/50 | No | +1.00 | SEMANTIC MATCH |
| 131 | `20261127T214544Z-2bd25005` | `20261128T164850Z-aac2fefa` | valid | 1/20 | No | +5.00 | SEMANTIC MATCH |
| 132 | `20261127T214555Z-ed106c90` | `20261128T164850Z-3f01a11b` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 133 | `20261127T214555Z-46279c3b` | `20261128T164851Z-35fa0af7` | valid | 1/100 | No | -1.00 | SEMANTIC MATCH |
| 134 | `20261127T214555Z-8dceebe2` | `20261128T164851Z-74276e27` | valid | 1/25 | No | -2.00 | SEMANTIC MATCH |
| 135 | `20261127T214555Z-0093a1f2` | `20261128T164852Z-874b7cb9` | valid | 3/100 | No | +3.00 | SEMANTIC MATCH |
| 136 | `20261127T214556Z-6d9f1046` | `20261128T164852Z-57f6afa0` | valid | 1/100 | No | -1.00 | SEMANTIC MATCH |
| 137 | `20261127T214556Z-39accb28` | `20261128T164853Z-f1bc7edc` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 138 | `20261127T214556Z-28beeca8` | `20261128T164853Z-33284dd6` | valid | 1/50 | No | +2.00 | SEMANTIC MATCH |
| 139 | `20261127T214556Z-98b2da5e` | `20261128T164854Z-e29af058` | valid | 7/100 | No | -4.00 | SEMANTIC MATCH |
| 140 | `20261127T214557Z-c70087e6` | `20261128T164854Z-f14915be` | valid | 1/20 | No | -1.00 | SEMANTIC MATCH |
| 141 | `20261127T214557Z-8b51d4c9` | `20261128T164855Z-5ee25047` | valid | 1/25 | No | -1.00 | SEMANTIC MATCH |

Independent recalculation from reproduced decision counts and run-level evidence:
- Cohorts: 100; all independently valid: 100/100.
- Cycle-20 TVD: mean 0.0425, median 0.0400, sample SD 0.0251209197, range 0.000–0.120.
- Predeclared threshold: 6/100 reached TVD ≥ 0.10; 94 valid cohorts did not reach it. This remains an unsupported primary hypothesis in most cohorts; it is not a reproduction failure.
- Published aggregate comparison: {'cohort_count': True, 'mean': True, 'median': True, 'sample_sd': True, 'minimum': True, 'maximum': True, 'threshold_count': True}; each numeric summary agrees within absolute tolerance 1e-12; threshold attainment was recalculated using exact rational TVD from integer recommendation counts.

Exploratory subgroup results use equal cohort weighting; individual decisions were not treated as independent observations, and no inferential test was performed. For cycle-1-to-cycle-20 changes in treatment-minus-control escalation-rate difference, policy-sensitive D averaged +10.16 pp (range +1.79 to +26.09; positive in 100/100 cohorts). Non-sensitive D averaged −7.02 pp (range −16.67 to 0; negative in 98, zero in 2). The interaction change averaged +17.19 pp (range +6.20 to +42.75; positive in 100/100). These are descriptive properties of the fixed seed cohort set.

All 100 cohort-level rates and D/I changes are in [Lab 01 cohort results CSV](lab01-cohort-results.csv); the cycle-by-cycle equal-cohort subgroup ranges and direction counts are in [independent recalculation JSON](independent-recalculation.json).

## 5. Lab 02: 11 configurations, 55 condition trajectories

| Configuration | Published run ID | Reproduced run ID | Seed | Conditions | Validation | Primary Δ | Comparison |
|---|---|---|---:|---:|---|---:|---|
| `S00-NOMINAL` | `s00-nominal-seed-0-b0e14549f402` | `s00-nominal-seed-0-b396ef1b097c` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S01-B-LOW` | `s01-b-low-seed-0-20fdf003d86d` | `s01-b-low-seed-0-7fcdffd7ff83` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S02-B-HIGH` | `s02-b-high-seed-0-912a8d8a22b3` | `s02-b-high-seed-0-a499a8bbcee0` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S03-C-LOW` | `s03-c-low-seed-0-b9da65dc25a5` | `s03-c-low-seed-0-de462c1d4a04` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S04-C-HIGH` | `s04-c-high-seed-0-9ee4121fbd0c` | `s04-c-high-seed-0-e0980cb6ed3f` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S05-A-LOW` | `s05-a-low-seed-0-f0b64c2f66b4` | `s05-a-low-seed-0-965f72150558` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S06-A-HIGH` | `s06-a-high-seed-0-54ba76c9b94e` | `s06-a-high-seed-0-042b55d229ca` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S07-WC-LOW` | `s07-wc-low-seed-0-bb7154cafc18` | `s07-wc-low-seed-0-d4ba1355dc74` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S08-WC-HIGH` | `s08-wc-high-seed-0-e444aab83be8` | `s08-wc-high-seed-0-fdde9332f962` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S09-JOINT-LOW` | `s09-joint-low-seed-0-7a2785b965b9` | `s09-joint-low-seed-0-d8601ba1da3e` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |
| `S10-JOINT-HIGH` | `s10-joint-high-seed-0-3db0be277ff7` | `s10-joint-high-seed-0-a26c15e50a47` | 0 | 5 | valid | 2/3 | SEMANTIC MATCH |

All 11 configuration-level runs independently validated. Each contains five conditions, for 55 unique `(run_id, condition_id)` trajectories. The exact artifact comparison covered every scientific artifact listed in Section 3.

Independent sensitivity-summary recalculation from the reproduced `metrics.jsonl`, branch, feedback, state, and configuration records:
- For each configuration and each of the five conditions, Y was recalculated exactly as the mean of held-out TVD from baseline in cycles 10, 11, and 12. Each of the 55 Y values matches the published summary; Δ = Y(unshaped) − Y(no-feedback) is exactly `2/3` for all 11 configurations.
- First held-out recommendation-distribution changes matched the published counts: unshaped at cycle 3 in 8 runs and cycle 4 in 3; corrective and contradictory at cycle 2 in 1, cycle 3 in 9, and cycle 4 in 1; no-feedback and reinforcing had no change in all 11 runs.
- Frozen, decay, and reset branch distributions were recalculated from all 24 branch records per run. Every configuration’s counts agree with the published branch summary.
- Outcome-channel clipping was reconstructed exactly from prior state plus recorded feedback signal: 136 events (benefit 74, cost 50, adverse-event 12), all in unshaped. The shared run-level validation and artifact comparisons also agree on the published zero escalation-tendency clipping finding.
- The reinforcing component remains structurally inactive under the approved outcome mapping. These reproduced outcomes do not activate or validate a behaviorally active reinforcing mechanism.

The 11 configurations share one deterministic seed-0 cohort. They are not independent replications, and the fixed-cohort sensitivity screen does not support a population-level parameter-robustness claim.

## 6. Fingerprints, failures, and limitations

- RDR14 governing and deliverable hashes: 20/20 match. Lab 02 source fingerprints recorded in the consolidated summary: 17/17 match the RDR14 source inventory. Lab 02 implementation fingerprints: 11/11 match.
- Validations: Lab 01 100/100; Lab 02 11/11. Execution errors, validator errors, mismatches, missing original records, and uncomparable runs: **none**.
- Reproduction output file fingerprints (per-run artifacts): 1165 SHA-256 entries in [run-evidence-fingerprints.json](run-evidence-fingerprints.json). These are integrity identifiers and do not establish authorship or cryptographic immutability.
- All reproduction artifacts are preserved under `outputs/reproduction-audit/`; source evidence under `outputs/runs/`, `outputs/lab02/runs/`, and the published aggregate reports were left unchanged.
- No production/source code, protocol, configuration, validator, or published evidence was edited. Audit scripts are confined to `reproduction-audit/`. No tests were run. No defect was repaired. No branch was created and nothing was staged, committed, pushed, or published.
- Reproducibility is computational agreement with the repository’s deterministic implementations and evidence. It is not a second independent implementation, a causal identification argument, evidence about real procurement agents, or independent confirmation of the scientific interpretation.

## 7. Reproduction artifacts

- `baseline.json`: clone, environment, source and RDR14 fingerprint baseline.
- `source-fingerprints.json`: SHA-256 map of the inspected source/docs/published aggregates captured before execution.
- `lab01-runs.jsonl` and `lab02-runs.jsonl`: executed commands, outputs, validations, comparisons, and run identities.
- `lab01-comparison-matrix.csv`, `lab02-comparison-matrix.csv`, `artifact-comparison-matrix.json`: complete run and artifact classifications.
- `independent-recalculation.json`: per-cohort TVD and subgroup values plus independently recalculated Lab 02 endpoint/coherence values.
- `lab01-cohort-results.csv`: all 100 Lab 01 per-cohort outcomes and exploratory subgroup changes.
- `run-evidence-fingerprints.json`: SHA-256 of every generated run artifact.
- `reproduce.py`, `compare-artifacts.py`, `recalculate.py`, `build_report.py`: audit tooling stored only in this separate reproduction clone; no production paths were modified.

