# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-11-30 18:11 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.83 | 0 | 0.85 (0.82-0.87) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.61 (0.50-0.67) |
| `c1-skills` | 1 | 0.83 | 0 | 0.76 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 0.83 | 0 | 0.77 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c3-split` | 1 | 1.00 | 0 | 0.84 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `final` | 2 | 0.83 | 0 | 0.82 (0.76-0.87) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `cheaper` | 2 | 0.83 | 0 | 0.84 (0.82-0.85) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 735.5k (610.4k-941.6k) | 53.3k (46.5k-57.3k) | 4.8 (4.2-5.1) | 2.3 (2-3) | 0.86 (0.71-0.96) |
| `c1-skills` | 1 | 1.09M | 47.2k | 4.3 | 2 | 0.88 |
| `c2-review` | 1 | 2.74M | 151.5k | 14.0 | 4 | 2.54 |
| `c3-split` | 1 | 4.56M | 215.2k | 20.8 | 7 | 3.93 |
| `final` | 2 | 4.36M (3.59M-5.14M) | 218.5k (200.2k-236.7k) | 21.7 (19.9-23.5) | 6.5 (6-7) | 4.13 (3.77-4.49) |
| `cheaper` | 2 | 3.45M (3.36M-3.55M) | 217.9k (208.6k-227.2k) | 19.9 (19.1-20.8) | 6.5 (6-7) | 3.36 (3.22-3.50) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 352.3k (322.1k-388.7k) | 12.1k (10.1k-13.6k) | 1.4 (1.2-1.6) | 1 | 0.28 (0.27-0.29) |
| `c1-skills` | 1 | 415.0k | 14.2k | 1.7 | 1 | 0.32 |
| `c2-review` | 1 | 733.8k | 51.8k | 6.3 | 3 | 0.93 |
| `c3-split` | 1 | 626.2k | 47.3k | 5.7 | 3 | 0.85 |
| `final` | 2 | 707.5k (636.6k-778.3k) | 49.2k (47.7k-50.7k) | 6.0 (5.8-6.2) | 3 | 0.87 (0.84-0.90) |
| `cheaper` | 2 | 741.7k (733.7k-749.7k) | 46.3k (43.2k-49.3k) | 5.6 (5.3-5.9) | 3 | 0.83 (0.80-0.87) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 327.8k (321.4k-338.2k) | 9.6k (9.4k-9.8k) | 1.1 (1.1-1.2) | 0 | 0.37 (0.37-0.38) |
| `c1-skills` | 1 | 279.5k | 12.5k | 1.5 | 0 | 0.39 |
| `c2-review` | 1 | 1.08M | 61.5k | 7.1 | 4 | 1.29 |
| `c3-split` | 1 | 1.00M | 55.8k | 6.4 | 4 | 1.23 |
| `final` | 2 | 1.25M (1.23M-1.26M) | 63.3k (61.2k-65.3k) | 7.2 (7.0-7.4) | 6 | 1.40 (1.38-1.43) |
| `cheaper` | 2 | 1.20M (1.17M-1.23M) | 63.7k (62.3k-65.2k) | 7.3 (7.2-7.5) | 6 | 1.40 (1.39-1.41) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.34M (1.17M-1.49M) | 28.6k (26.4k-30.6k) | 3.2 (2.9-3.5) | 2 (1-3) | 1.05 (1.01-1.08) |
| `c1-skills` | 1 | 796.1k | 13.7k | 1.9 | 0 | 0.73 |
| `c2-review` | 1 | 743.7k | 12.0k | 1.6 | 0 | 0.68 |
| `c3-split` | 1 | 662.9k | 9.4k | 1.4 | 0 | 0.63 |
| `final` | 2 | 693.1k (682.0k-704.2k) | 11.4k (11.0k-11.7k) | 1.6 | 0 | 0.63 (0.62-0.65) |
| `cheaper` | 2 | 665.7k (631.8k-699.5k) | 11.5k (11.4k-11.7k) | 1.7 (1.6-1.7) | 0 | 0.67 (0.65-0.70) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 2.76M (2.42M-3.04M) | 103.6k (95.2k-108.2k) | 10.5 (9.7-10.9) | 5.3 (4-6) | 2.56 (2.37-2.69) |
| `c1-skills` | 1 | 2.58M | 87.6k | 9.3 | 3 | 2.32 |
| `c2-review` | 1 | 5.30M | 276.8k | 29.0 | 11 | 5.43 |
| `c3-split` | 1 | 6.86M | 327.7k | 34.2 | 14 | 6.63 |
| `final` | 2 | 7.01M (6.34M-7.69M) | 342.3k (327.3k-357.3k) | 36.5 (35.1-38.0) | 15.5 (15-16) | 7.04 (6.72-7.36) |
| `cheaper` | 2 | 6.06M (5.98M-6.15M) | 339.5k (334.5k-344.5k) | 34.5 (34.1-34.9) | 15.5 (15-16) | 6.27 (6.20-6.34) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 4 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 4 | 5 | 4 | 5 |
| Quiz | Difficulty | 5 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 4 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 4 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 4 | - | - | 5 |
| Tutor | Personalization | 5 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-grade-review`

#### Quality

| config | runs | verdict agreement | false wrong | misconc. hit |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0.00 | 1.00 |
| `final-minus-grade-review` | 1 | 1.00 | 0.00 | 1.00 |

`final-minus-grade-review` was run with --only and covers only these scenarios: grade-s1, grade-s2; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 1.25M (1.23M-1.26M) | 63.3k (61.2k-65.3k) | 7.2 (7.0-7.4) | 6 | 1.40 (1.38-1.43) |
| `final-minus-grade-review` | 1 | 797.0k | 25.8k | 2.9 | 2 | 0.73 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on simple-cryptography

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.68 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |
| `final` | 1 | 1.00 | 0 | 0.64 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.18M | 45.1k | 4.2 | 2 | 0.75 |
| `final` | 1 | 3.65M | 204.1k | 19.7 | 6 | 3.50 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 344.0k | 14.0k | 1.6 | 1 | 0.27 |
| `final` | 1 | 639.3k | 44.4k | 5.5 | 3 | 0.77 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 151.8k | 4.5k | 0.6 | 0 | 0.17 |
| `final` | 1 | 497.6k | 24.4k | 3.0 | 3 | 0.56 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 691.8k | 13.3k | 1.7 | 1 | 0.58 |
| `final` | 1 | 395.9k | 5.9k | 1.0 | 0 | 0.38 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.37M | 76.9k | 7.9 | 4 | 1.77 |
| `final` | 1 | 5.19M | 278.7k | 29.1 | 12 | 5.21 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
