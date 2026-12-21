"""Day 4: Min-heap and priority queues with heapq.

Lower triage score means more urgent in this example. The tie-breaker counter
keeps equal-priority records stable and avoids comparing dictionary objects.
"""
from __future__ import annotations
import heapq
from itertools import count


class HospitalTriage:
    def __init__(self) -> None:
        self._queue: list[tuple[int, int, str]] = []
        self._sequence = count()

    def add_patient(self, name: str, urgency: int) -> None:
        if not 1 <= urgency <= 5:
            raise ValueError("urgency must be between 1 (critical) and 5 (non-urgent)")
        heapq.heappush(self._queue, (urgency, next(self._sequence), name))

    def next_patient(self) -> str | None:
        if not self._queue:
            return None
        urgency, _sequence, name = heapq.heappop(self._queue)
        print(f"Calling {name} (urgency {urgency})")
        return name

    def __len__(self) -> int:
        return len(self._queue)


def main() -> None:
    triage = HospitalTriage()
    triage.add_patient("Riya", 4)
    triage.add_patient("Arjun", 1)
    triage.add_patient("Meera", 2)
    triage.add_patient("Kabir", 1)
    print("Patients waiting:", len(triage))
    while len(triage):
        triage.next_patient()

    # A task scheduler can use the same structure: (priority, task).
    tasks = [(3, "Update documentation"), (1, "Fix payment outage"), (2, "Review pull request")]
    heapq.heapify(tasks)
    print("Next task:", heapq.heappop(tasks)[1])


if __name__ == "__main__":
    main()
