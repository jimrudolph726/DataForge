# P-01 — Observations on 2026-12-31

**Incomplete.** [Screening and protocol](P-01-screening.md) · [Prototype instructions](../../prototypes/p01/README.md)

## Environment and checks

Windows 11 AMD64, build 26300, Python 3.15.2. No Qt version loaded. CPU, GPU, rendering mode and display settings must be captured before paired trials.

- Both launch attempts (python -B run.py quick and widgets) stopped on the PySide6 import. The active interpreter lacks the binding. The pip index lookup reported DNS failure for pypi.org. No matching cached binding was found in the pip cache checked. A wheel download attempt found no available distribution through this connection. This does not establish a Python version incompatibility.
- The first headless run exposed two fixture errors. The cross-row edge did not produce the intended long path and 12.30 displayed as 12.3. Corrected the edge origin and decimal formatting. All six unittest methods passed on rerun, covering three graph sizes, nonmutating rejection, freshness, both preview sizes, success, failure, cancellation and stop. Python source compilation succeeded. These checks do not load Qt or parse QML.
- Timed the independent producer with three concurrent threads using monotonic elapsed time. Each full stream has 600 updates plus a terminal event. Cancellation was signaled on the first waiting event. One observation per case and method, in seconds.

| Scheduling method | Success (601 events) | Failure (601 events) | Cancellation (103 events) |
| --- | ---: | ---: | ---: |
| Initial relative 20 ms waits | 18.717 | 18.717 | 3.657 |
| Monotonic deadlines, 20 ms spacing | 12.006 | 12.006 | 2.548 |

Both runs ended with the expected distinct success and failure messages. Both cancellation traces ended in request then confirmation. The elapsed cancellation column includes time before the request. Scheduling against a common start reduced accumulated drift in this run. Individual intervals can still vary. The current [trace check](../../prototypes/p01/trace_check.py) reproduces the second procedure.

## Follow-up after PySide6 installation

Python 3.15.2 now imports PySide6 and Qt 6.12.1. With QT_QPA_PLATFORM=offscreen, Widgets opened but Quick initially failed to resolve plugin DLLs. Registering the installed PySide6 directory for the Quick process resolved this. Releasing the QML engine before its context objects removed shutdown binding errors in the repeat check.

At 25 nodes and 100 rows, both windows opened. Calling the harness directly reproduced cycle rejection, stale sample labeling and the transition from request to confirmed cancellation. Offscreen font and theme warnings occurred. Widgets opened at 1354 × 800 versus Quick at 1280 × 800. Check actual window dimensions and font scaling on the desktop before comparing. These checks did not exercise user input or verify the displayed states.

## Outstanding evidence

Run the paired desktop protocol. Capture screen evidence and compare displayed status with the event sequence. No frame, memory, acknowledgment, accessibility or usability measurements exist. No framework recommendation or ADR is warranted yet.
