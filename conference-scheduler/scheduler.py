"""Six hourly slots, one capacity band per room, three speakers per band."""

from typing import NamedTuple

ROOMS = "ABCD"
CAPACITIES = (30, 50, 80, 120)
SLOTS = range(6)


class Session(NamedTuple):
    speaker: int
    attendance: int
    available: set[int]
    prerequisite: int | None
    preferred: int


def dataset(rng=None):
    """Keep a known feasible ordering even when randomizing the inputs."""
    sessions = {}
    for room, capacity in enumerate(CAPACITIES):
        for j in range(3):
            first = 6 * room + j
            alternate = (j + 2) % 3
            available = {j, j + 3}
            if rng:
                available.update(t for t in SLOTS if rng.random() < 0.6)
            else:
                available.update({alternate, alternate + 3})
            for k in (j, j + 3):
                attendance = capacity - (rng.randrange(9) if rng else k)
                preferred = rng.randrange(6) if rng else (alternate if j else 0) + 3 * (k // 3)
                sessions[6 * room + k] = Session(
                    3 * room + j, attendance, available, first if k >= 3 else None, preferred
                )
    return sessions


def validate(sessions, schedule):
    """Check (session ID, room index, slot) rows independently of the search."""
    errors, rooms, speakers = set(), set(), set()
    times = {}
    for sid, room, slot in schedule:
        if sid not in sessions or room not in range(len(ROOMS)) or slot not in SLOTS:
            errors.add("unknown")
            continue
        talk = sessions[sid]
        if sid in times:
            errors.add("duplicate")
        if (room, slot) in rooms:
            errors.add("room")
        if (talk.speaker, slot) in speakers:
            errors.add("clash")
        if talk.attendance > CAPACITIES[room]:
            errors.add("capacity")
        if slot not in talk.available:
            errors.add("availability")
        times[sid] = slot
        rooms.add((room, slot))
        speakers.add((talk.speaker, slot))
    if sessions.keys() - times.keys():
        errors.add("missing")
    for sid, slot in times.items():
        parent = sessions[sid].prerequisite
        if parent is not None and (parent not in times or times[parent] >= slot):
            errors.add("order")
    return errors


def greedy(group, slots):
    path = []
    checks = 0
    for slot in slots:
        for sid in sorted(group):
            if sid in path:
                continue
            checks += 1
            talk = group[sid]
            if slot not in talk.available:
                continue
            if talk.prerequisite is None or talk.prerequisite in path:
                path.append(sid)
                break
        else:
            return None, checks
    return path, checks


def subset_dp(group, slots):
    # Each subset has the same remaining options regardless of prefix order.
    states = {frozenset(): (0, [])}
    checks = 0
    for slot in slots:
        following = {}
        for used, (points, path) in states.items():
            for sid in sorted(group):
                if sid in used:
                    continue
                checks += 1
                talk = group[sid]
                if slot not in talk.available:
                    continue
                if talk.prerequisite is not None and talk.prerequisite not in used:
                    continue
                key = used | {sid}
                value = points + (slot == talk.preferred)
                if key not in following or value > following[key][0]:
                    following[key] = value, path + [sid]
        if not following:
            return None, checks
        states = following
    return states[frozenset(group)][1], checks


def solve(sessions, strategy):
    schedule = []
    checks = 0
    lower = 0
    for room, capacity in enumerate(CAPACITIES):
        group = {i: s for i, s in sessions.items() if lower < s.attendance <= capacity}
        lower = capacity
        if len(group) != len(SLOTS):
            return None, checks
        path, effort = strategy(group, SLOTS)
        checks += effort
        if path is None:
            return None, checks
        schedule.extend((sid, room, t) for t, sid in enumerate(path))
    if validate(sessions, schedule):
        return None, checks
    return schedule, checks


def score(sessions, schedule):
    return sum(sessions[i].preferred == t for i, _, t in schedule)


def main():
    sessions = dataset()
    for strategy in (greedy, subset_dp):
        rows, checks = solve(sessions, strategy)
        if rows is None or validate(sessions, rows):
            raise RuntimeError(f"{strategy.__name__} found no valid timetable")
        print(f"{strategy.__name__}: valid, {score(sessions, rows)}/24 preferred, {checks} checks")
    print("Time  ", *(f"{name}({cap})" for name, cap in zip(ROOMS, CAPACITIES)))
    for slot in SLOTS:
        labels = [f"{ROOMS[i // 6]}{i % 6 + 1}" for i, _, t in rows if t == slot]
        print(f"{9 + slot:02}:00  ", "    ".join(labels))


if __name__ == "__main__":
    main()
