# P-01A — Candidate screening and comparison protocol

31 December 2026 · [Scope](P-01.md) · Provisional experiment shortlist only

## Which comparison will teach us the most?

Compare **Qt Quick/QML** with **Qt Widgets/QGraphicsView** first. Hold the Python test harness, table model and event source constant. This tests whether the benefits of declarative rendering justify its additional language and binding lifecycle relative to a conventional scene and view. It does not compare every viable frontend or establish that Python should power the product.

## Documented capabilities

| Candidate | Canvas and inspection | Integration and distribution |
| --- | --- | --- |
| PySide6 6.12.1 with Qt Quick | [Scene graph](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph.html) can render separately from the GUI thread. [TableView](https://doc.qt.io/qt-6/qml-qtquick-tableview.html) reuses delegates. Keep selection and freshness outside reused cells. [Accessible](https://doc.qt.io/qt-6/qml-qtquick-accessible.html) exposes semantic properties. | Expose Python state to QML via Qt properties, signals and slots. Check binding churn, object lifetime and plugin inclusion with [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html). |
| PySide6 6.12.1 with Widgets | [Graphics View](https://doc.qt.io/qt-6/graphicsview.html) provides scene items, selection, focus and transforms. [QTableView](https://doc.qt.io/qt-6/qtableview.html) consumes a model. Test repaint cost and the effort of styling custom items. | Python subclasses handle item painting and input. Same deployment tool. [Standard widget accessibility](https://doc.qt.io/qt-6/accessible.html) does not establish that custom scene items are announced correctly. |
| [React Flow 12.12.0](https://reactflow.dev/whats-new) with Tauri 2 | Built-in [keyboard movement and ARIA guidance](https://reactflow.dev/learn/advanced-use/accessibility) reduce graph work. Avoid [broad subscriptions](https://reactflow.dev/learn/advanced-use/performance) during dragging. Supply a separate bounded table and verify keyboard port targeting. | For a Python backend, one option is a [target-specific sidecar](https://v2.tauri.app/develop/sidecar/) with message validation, process lifecycle and permissions. [Windows development](https://v2.tauri.app/start/prerequisites/) adds Rust, C++ tools and WebView2. |

Reference target for this experiment is Windows x64. Check [Qt platform support](https://doc.qt.io/qt-6/supported-platforms.html) and [wheel availability](https://pypi.org/project/PySide6-Essentials/6.12.1/) separately. Other desktop targets require their own evaluation. Versions identify documentation or test targets, not installed builds.

[PySide6](https://pypi.org/project/PySide6/) offers open-source and commercial paths. [Qt module terms](https://doc.qt.io/qt-6/licensing.html) vary. Inventory actual modules, plugins, redistribution terms and replacement requirements in P-06. [React Flow](https://github.com/xyflow/xyflow) lists MIT and [Tauri](https://github.com/tauri-apps/tauri) lists MIT/Apache-2.0. Review dependencies, runtimes and assets separately. No distribution clearance is inferred.

## Trade-offs and reconsideration

Both finalists need custom graph semantics and accessible connection commands. A shared harness favors simplicity, modularity and a maintainable local experience. That choice underweights React Flow's built-in graph tooling and cannot establish which stack would require the least overall work. Reopen React Flow if custom keyboard navigation, graph editing or Qt redistribution proves costly, or if the runtime direction changes. Preserve the option of a separate worker regardless of UI choice. Honest previews and terminal outcomes take precedence over smooth motion.

## Protocol v1 — fixed before GUI trials

- Use the same Windows session, 1280 × 800 initial window, 100% scaling at 60 Hz where available. Record hardware, OS, versions, rendering backend and deviations. Repeat accessibility checks at 150%. No debug overlays during timing.
- For each size (25, 100, 500) and preview (100, 1000 rows), restart for each run. Alternate framework order across five paired runs after one warm-up. Record cold startup separately. Use the same branching chains and row values from the shared fixture. Stress results at 500 do not disqualify a candidate on their own.
- Select node 1. Add one node, connect 1 to the new node, attempt the reverse cycle and verify no mutation. Connect the new node to node 2. Drag the new node, pan, zoom both ways, scroll the table, change the filter and verify stale status. Repeat by keyboard. Exercise the three trace endings separately, including cancellation during waiting. Check the final state against the source, never the animation.
- Compare identical 10-second continuous pan/drag intervals idle and under a 50 Hz simulated stream. Collect presented frames with the same external frame recorder for both, input-to-visible acknowledgment by timestamped capture, and process peak working set. Report median and p95 by condition, stalls over 50 ms and missing samples. A timer tick or event dispatch is not a frame. Investigate p95 above 16.7 ms or acknowledgment at or above 200 ms for typical graphs. These are investigation triggers, not release promises.
- Document focus, Narrator output, non-color cues and equivalent behavior without animation. Preserve failures and unexpected outcomes per [scope](P-01.md). Record raw observations before recommending a framework. No cross-toolkit ranking from headless or unpaired runs.
