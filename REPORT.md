# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-09 23:57 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.83 | 0 | 0.73 (0.69-0.76) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 (0.00-0.50) |
| `c1-skills` | 1 | 0.67 | 0 | 0.70 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c2-review` | 1 | 1.00 | 0 | 0.69 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.80 | 0 | 0.50 |
| `c3-split` | 1 | 1.00 | 0 | 0.71 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.80 | 0 | 0.00 |
| `final` | 3 | 0.83 (0.67-1.00) | 0 | 0.61 (0.53-0.66) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.11 (0.00-0.17) |
| `final-minus-lesson-reviewer` | 1 | 1.00 | 0 | 0.55 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.17 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 5.24M (4.47M-6.63M) | 66.4k (65.8k-67.6k) | 12.8 (12.6-13.1) | 0 | 3.43 (3.12-3.83) |
| `c1-skills` | 1 | 2.42M | 48.5k | 9.1 | 0 | 2.19 |
| `c2-review` | 1 | 4.87M | 87.5k | 16.1 | 1 | 3.84 |
| `c3-split` | 1 | 4.35M | 116.7k | 17.7 | 9 | 4.18 |
| `final` | 3 | 7.31M (5.42M-10.83M) | 134.4k (121.5k-151.2k) | 18.9 (18.1-19.4) | 8.3 (8-9) | 5.54 (4.55-6.42) |
| `final-minus-lesson-reviewer` | 1 | 4.97M | 147.3k | 20.3 | 7 | 5.27 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 745.6k (546.0k-970.6k) | 19.8k (17.2k-23.5k) | 5.1 (3.5-7.3) | 0 | 0.87 (0.72-0.97) |
| `c1-skills` | 1 | 291.5k | 12.1k | 2.3 | 0 | 0.56 |
| `c2-review` | 1 | 1.59M | 64.4k | 12.3 | 2 | 2.02 |
| `c3-split` | 1 | 1.25M | 133 | 15.0 | 2 | - |
| `final` | 3 | 1.23M (1.18M-1.30M) | 43.3k (40.4k-45.2k) | 8.9 (8.5-9.2) | 1.7 (1-2) | 1.36 (1.33-1.42) |
| `final-minus-lesson-reviewer` | 1 | 1.29M | 48.4k | 9.6 | 2 | 1.46 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 801.0k (723.9k-916.8k) | 18.6k (16.2k-19.7k) | 3.6 (3.2-3.9) | 0 | 1.02 (0.95-1.12) |
| `c1-skills` | 1 | 847.7k | 20.2k | 3.8 | 0 | 1.14 |
| `c2-review` | 1 | 1.64M | 54.3k | 9.9 | 3 | 2.11 |
| `c3-split` | 1 | 1.66M | 41.1k | 7.8 | 2 | 1.67 |
| `final` | 3 | 2.46M (2.43M-2.54M) | 65.7k (63.0k-67.4k) | 13.0 (12.1-13.5) | 5.7 (5-6) | 2.48 (2.45-2.52) |
| `final-minus-lesson-reviewer` | 1 | 2.25M | 51.6k | 10.4 | 4 | 2.12 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.24M (1.10M-1.39M) | 23.9k (19.2k-27.3k) | 5.7 (5.0-6.2) | 0 | 1.73 (1.55-1.91) |
| `c1-skills` | 1 | 991.7k | 16.7k | 4.0 | 0 | 1.75 |
| `c2-review` | 1 | 660.9k | 14.9k | 3.2 | 0 | 1.53 |
| `c3-split` | 1 | 1.07M | 19.2k | 4.2 | 0 | 1.64 |
| `final` | 3 | 861.7k (799.4k-979.2k) | 17.6k (15.9k-19.0k) | 4.4 (4.1-4.7) | 0 | 1.44 (1.35-1.52) |
| `final-minus-lesson-reviewer` | 1 | 765.4k | 15.7k | 4.2 | 0 | 1.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 8.03M (7.16M-9.51M) | 128.6k (126.5k-129.9k) | 27.2 (25.7-29.9) | 0 | 7.05 (6.57-7.62) |
| `c1-skills` | 1 | 4.55M | 97.6k | 19.2 | 0 | 5.64 |
| `c2-review` | 1 | 8.76M | 221.1k | 41.5 | 6 | 9.51 |
| `c3-split` | 1 | 8.33M | 177.1k | 44.7 | 13 | 7.50 |
| `final` | 3 | 11.87M (9.83M-15.53M) | 261.0k (249.3k-277.4k) | 45.1 (43.5-46.0) | 15.7 (15-16) | 10.83 (9.71-11.82) |
| `final-minus-lesson-reviewer` | 1 | 9.29M | 263.0k | 44.4 | 13 | 10.17 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 5 | 5 | 5 |
| Lesson | Pedagogy | 3 | 4 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 4 | 5 | 5 |
| Lesson | Overall quality | 1 | 5 | 5 | 5 |
| Quiz | Difficulty | 4 | 5 | - | 5 |
| Quiz | Coverage of the lesson's core | 4 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 5 |
| Quiz | Writing quality | 2 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 4 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 3 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-lesson-reviewer`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 0.83 (0.67-1.00) | 0 | 0.61 (0.53-0.66) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.11 (0.00-0.17) |
| `final-minus-lesson-reviewer` | 1 | 1.00 | 0 | 0.55 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.17 |

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 7.31M (5.42M-10.83M) | 134.4k (121.5k-151.2k) | 18.9 (18.1-19.4) | 8.3 (8-9) | 5.54 (4.55-6.42) |
| `final-minus-lesson-reviewer` | 1 | 4.97M | 147.3k | 20.3 | 7 | 5.27 |

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 1.23M (1.18M-1.30M) | 43.3k (40.4k-45.2k) | 8.9 (8.5-9.2) | 1.7 (1-2) | 1.36 (1.33-1.42) |
| `final-minus-lesson-reviewer` | 1 | 1.29M | 48.4k | 9.6 | 2 | 1.46 |

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 2.46M (2.43M-2.54M) | 65.7k (63.0k-67.4k) | 13.0 (12.1-13.5) | 5.7 (5-6) | 2.48 (2.45-2.52) |
| `final-minus-lesson-reviewer` | 1 | 2.25M | 51.6k | 10.4 | 4 | 2.12 |

#### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 861.7k (799.4k-979.2k) | 17.6k (15.9k-19.0k) | 4.4 (4.1-4.7) | 0 | 1.44 (1.35-1.52) |
| `final-minus-lesson-reviewer` | 1 | 765.4k | 15.7k | 4.2 | 0 | 1.33 |

#### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 3 | 11.87M (9.83M-15.53M) | 261.0k (249.3k-277.4k) | 45.1 (43.5-46.0) | 15.7 (15-16) | 10.83 (9.71-11.82) |
| `final-minus-lesson-reviewer` | 1 | 9.29M | 263.0k | 44.4 | 13 | 10.17 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on avalanche-rescue

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.67 | 0 | 0.71 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.40 |
| `final` | 1 | 0.33 | 0 | 0.76 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.20 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 4.14M | 64.6k | 12.2 | 0 | 2.78 |
| `final` | 1 | 5.36M | 150.5k | 24.7 | 10 | 5.26 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 920.5k | 18.8k | 3.9 | 0 | 0.89 |
| `final` | 1 | 2.27M | 51.2k | 11.1 | 2 | 1.85 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 403.3k | 7.6k | 1.7 | 0 | 0.44 |
| `final` | 1 | 727.2k | 24.1k | 5.0 | 2 | 0.90 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.16M | 31.9k | 7.4 | 0 | 2.21 |
| `final` | 1 | 867.8k | 18.6k | 4.5 | 0 | 1.32 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 7.62M | 122.9k | 25.2 | 0 | 6.31 |
| `final` | 1 | 9.23M | 244.3k | 45.3 | 14 | 9.33 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on conditional-probability

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `final` | 1 | 0.67 | 0 | 0.53 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 1 | 7.17M | 122.3k | 18.5 | 9 | 5.26 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 1 | 786.9k | 37.3k | 7.0 | 1 | 1.10 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 1 | 1.52M | 29.6k | 6.2 | 3 | 1.27 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 1 | 531.7k | 11.0k | 2.6 | 0 | 0.86 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 1 | 10.02M | 200.2k | 34.3 | 13 | 8.48 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 0.89 (0.83-1.00) | 0 | 1.24 (1.20-1.30) | 0 |
| `c1-skills` | 30 | 3 | 0.83 (0.67-1.00) | 0 | 0.75 (0.69-0.85) | 0 |
| `c1-skills` | 60 | 3 | 0.83 (0.67-1.00) | 0 | 0.60 (0.39-0.76) | 0 |
| `final` | 10 | 2 | 0.75 (0.67-0.83) | 0 | 1.33 (1.30-1.35) | 0 |
| `final` | 60 | 2 | 0.92 (0.83-1.00) | 0 | 0.73 (0.69-0.76) | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 2.81M (1.88M-3.95M) | 48.6k (39.6k-61.2k) | 9.4 (7.4-11.7) | 0 | 2.39 (2.12-2.91) |
| `c1-skills` | 30 | 3 | 4.66M (3.46M-6.46M) | 61.1k (49.3k-68.2k) | 11.9 (9.3-13.6) | 0 | 2.90 (2.32-3.55) |
| `c1-skills` | 60 | 3 | 9.65M (2.64M-13.18M) | 89.0k (53.2k-117.5k) | 16.4 (9.6-21.6) | 0 | 5.25 (2.97-6.58) |
| `final` | 10 | 2 | 9.92M (3.01M-16.82M) | 138.3k (95.2k-181.5k) | 18.0 (13.4-22.6) | 8 (7-9) | 6.22 (3.36-9.09) |
| `final` | 60 | 2 | 21.88M (20.36M-23.41M) | 218.1k (193.5k-242.6k) | 38.2 (34.2-42.2) | 10 (9-11) | 12.48 (12.27-12.70) |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 2.81M (1.88M-3.95M) | 48.6k (39.6k-61.2k) | 9.4 (7.4-11.7) | 0 | 2.39 (2.12-2.91) |
| `c1-skills` | 30 | 3 | 4.66M (3.46M-6.46M) | 61.1k (49.3k-68.2k) | 11.9 (9.3-13.6) | 0 | 2.90 (2.32-3.55) |
| `c1-skills` | 60 | 3 | 9.65M (2.64M-13.18M) | 89.0k (53.2k-117.5k) | 16.4 (9.6-21.6) | 0 | 5.25 (2.97-6.58) |
| `final` | 10 | 2 | 9.92M (3.01M-16.82M) | 138.3k (95.2k-181.5k) | 18.0 (13.4-22.6) | 8 (7-9) | 6.22 (3.36-9.09) |
| `final` | 60 | 2 | 21.88M (20.36M-23.41M) | 218.1k (193.5k-242.6k) | 38.2 (34.2-42.2) | 10 (9-11) | 12.48 (12.27-12.70) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
