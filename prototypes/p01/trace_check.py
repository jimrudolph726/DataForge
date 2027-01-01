"""Observe producer cadence only, independently of either GUI."""
from threading import Event, Thread
from time import monotonic

from fixture import stream


def trial(mode):
    cancel = Event()
    start = monotonic()
    trace = []
    for msg in stream(mode, cancel, Event()):
        trace.append(msg)
        if mode == "cancel" and msg.startswith("Waiting"):
            cancel.set()
    print(mode, len(trace), round(monotonic() - start, 3), trace[-2:])


if __name__ == "__main__":
    threads = [Thread(target=trial, args=(mode,)) for mode in ("cancel", "failure", "success")]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
