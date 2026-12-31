# Conference scheduler

This Python program schedules 24 sessions for 12 speakers across four rooms and six hourly slots. It compares a first-fit greedy algorithm with subset dynamic programming (DP). Both use the same data and a separate validator.

## Run from the repository root

Use Python 3.10 or newer. Only the standard library is required.

```sh
python conference-scheduler/scheduler.py
python conference-scheduler/test_scheduler.py -v
```

## Model and constraints

Rooms A through D seat 30, 50, 80 and 120 people. Each has three speakers. Sessions 1–3 introduce topics and sessions 4–6 are their respective follow-ups. Each pair shares a speaker. The dataset function specifies attendance estimates, availability and preferred slots.

Each session must appear exactly once. Rooms and speakers cannot be double-booked. Attendance must fit the room, speakers must be available and prerequisites must finish before follow-ups. Each exact preferred start earns one point.

## Results

| Strategy | Valid | Preferred starts | Candidate checks |
| --- | --- | --- | --- |
| First-fit greedy | Yes | 8/24 | 24 |
| Subset DP | Yes | 16/24 | 272 |

A check counts an unused session considered for a slot, including rejected candidates. Greedy takes the first legal ID. DP keeps the highest-scoring order for each subset of completed sessions. It doubles the score on the reference dataset at a higher search cost.

| Start | A | B | C | D |
| --- | --- | --- | --- | --- |
| 09:00 | A2 | B2 | C2 | D2 |
| 10:00 | A3 | B3 | C3 | D3 |
| 11:00 | A1 | B1 | C1 | D1 |
| 12:00 | A5 | B5 | C5 | D5 |
| 13:00 | A6 | B6 | C6 | D6 |
| 14:00 | A4 | B4 | C4 | D4 |

## Verification and limits

Python 3.14.9 passed 16 targeted tests and one test covering 100 randomized datasets with seed 42. Both schedules passed validation in every randomized case. DP won 99 and tied once. Targeted cases include capacity boundaries, missing sessions, collisions, cycles and impossible availability.

The generator preserves a feasible baseline while varying attendance, availability and preferences. Each capacity band has exactly six talks, so larger rooms are fully occupied by their own talks. Speakers and dependencies stay within a band. This permits independent searches per room. Arbitrary cross-room dependencies, uneven groups and variable durations are outside the model. A failed greedy search alone does not prove infeasibility.
