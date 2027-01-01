"""Disposable P-01 synthetic data and event source. No file or engine operations."""
from decimal import Decimal
from threading import Event
from time import monotonic

WIDTH, HEIGHT = 168, 66
LABELS = ("Read CSV", "Filter", "Join", "Group", "Export")


def rows(count):
    return [(f"{i:06}", "NULL" if i % 7 == 0 else f"{Decimal(i * 123) / 100:.2f}",
             ("East", "West", "North")[i % 3]) for i in range(1, count + 1)]


class Graph:
    def __init__(self, size):
        self.points = []
        self.edges = []
        self.stale = False
        self.minimum = 100
        for i in range(size):
            self.add()
            if i % 5:
                self.edges.append((i - 1, i))
            if i % 5 == 2 and i >= 5:
                self.edges.append((i - 5, i))
        self.stale = False

    def add(self):
        i = len(self.points)
        self.points.append((32 + 212 * (i % 5), 36 + 116 * (i // 5)))
        self.stale = True
        return i

    def connect(self, a, b):
        if not (0 <= a < len(self.points) and 0 <= b < len(self.points)):
            return "Unknown node"
        if (a, b) in self.edges:
            return "Already connected"
        outgoing = {}
        for start, end in self.edges:
            outgoing.setdefault(start, []).append(end)
        todo, seen = [b], set()
        while todo:
            current = todo.pop()
            if current == a:
                return "Cycle rejected"
            if current not in seen:
                seen.add(current)
                todo.extend(outgoing.get(current, []))
        self.edges.append((a, b))
        self.stale = True
        return "Connected"

    def change_filter(self, minimum):
        if minimum != self.minimum:
            self.stale = True
            self.minimum = minimum


def stream(outcome, cancel: Event, stop: Event, wait=0.02):
    """Emit 600 synthetic ticks unless stopped or cancelled."""
    start = monotonic()
    for tick in range(600):
        if stop.is_set():
            return
        if cancel.is_set():
            yield "Cancel requested"
            if not stop.wait(wait * 25):
                yield "Cancelled"
            return
        if tick < 100:
            yield f"Reading {tick + 1} / 100"
        elif tick < 200:
            yield "Waiting · total unknown"
        elif tick == 200:
            yield "Warning · duplicate ID"
        else:
            yield f"Processing · {tick - 200} rows · total unknown"
        deadline = start + (tick + 1) * wait
        if stop.wait(max(0, deadline - monotonic())):
            return
    yield "Failed · output unavailable" if outcome == "failure" else "Succeeded · simulation only"
