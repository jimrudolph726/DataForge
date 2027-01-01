# ADR-0001: Desktop GUI framework

**Status:** Proposed\
**Created:** 2026-12-31\
**Decision owner:** Jim Rudolph\
**Approved by / date:** Pending\
**Related requirement or decision:** F-005–F-009, FR-02, FR-07, FR-09, FR-14, ADR-0005, ADR-0009, ADR-0010\
**Supersedes / superseded by:** None

**Proposal:** Use Qt Quick with QML for the desktop interface, connected through PySide6. Jim prefers this direction for further design work. Production adoption remains open. Qt Widgets is the comparison baseline because Jim preferred its handling in the first prototypes.

## 1. Context and problem

An analyst should be able to move a node, follow its connections and inspect a result while a workflow runs. DataForge needs a presentation framework that makes these interactions precise, legible and pleasant to repeat. The choice affects how much custom rendering, accessibility work and integration code a single maintainer must sustain.

## 2. Requirements and constraints

Keep execution and workflow semantics independent of Qt. The presentation layer issues commands and displays authoritative results. Selection, validity, warnings and result freshness must remain distinguishable. Preserve local operation, bounded previews and truthful feedback. The detailed interaction criteria in §9 are proposed evaluation checks.

## 3. Alternatives

| Alternative | Advantages | Limitations and risks | Evidence |
| --- | --- | --- | --- |
| Qt Quick / QML with PySide6 | Express visual relationships and transitions in reusable components. | QML learning cost, binding updates, Python object lifetimes and plugin deployment. | [Screening](../research/P-01-screening.md) and [launch observations](../research/P-01-results.md) |
| Qt Widgets / QGraphicsView with PySide6 | Scene items, model-based tables and a mostly Python implementation. Strongest initial owner impression. | Bespoke transitions may require more explicit coordination. That cost has yet to be compared. | [Prototypes](../../prototypes/p01/README.md) and owner feedback in §6 |
| React Flow with Tauri | Existing graph editing and keyboard support. | With a Python backend, a separate runtime would add process, message and packaging work. | [Screening only](../research/P-01-screening.md) |

## 4. Mission and pillar alignment

Simplicity for analysts depends on clear states and direct manipulation. Reusable components can support modularity and extensibility, while keeping Qt types out of workflows protects interconnectivity and user ownership. Transparency and reliability require visible outcomes to agree with the engine. Performance and accessibility must survive custom styling. Engineering restraint favors Widgets if QML adds maintenance work without a demonstrable benefit.

## 5. Three-dimensional evaluation

- **Product** — Can the analyst spot a stale preview, correct a connection and resume work without losing context?
- **Engineering** — Can the owner trace a single status change from a shared execution event to the affected node without duplicating business rules?
- **Design** — Can a completion transition draw attention to the result while leaving warnings visible and the next action immediately available?

## 6. Evidence and validation

- **Observed in P-01.** Both surfaces opened offscreen on Windows 11 x64 with Python 3.15.2 and PySide6/Qt 6.12.1 at 25 nodes and 100 preview rows. Quick required a plugin lookup fix. Window sizes differed. The simulator timing measures event production only.
- **Owner feedback, 2026-12-31.** Jim preferred Widgets across all five initial categories, including visual potential. He found both prototypes far from his intended aesthetic. After reviewing the approaches, he preferred Quick for its potential to realize the design vision. No controlled comparison explains the difference in feel.
- **Hypothesis.** QML bindings and transitions will make coordinated feedback easier to implement and revise. The initial prototypes used numbered connection controls and no optional animation, leaving that hypothesis largely untested.
- **Unknown.** Comparative responsiveness, accessibility, maintenance effort and distributability remain unresolved. Neither framework has demonstrated a higher visual ceiling.

## 7. Decision and rationale

Prioritize Quick for the next design evaluation. The most promising benefit is the ability to describe how one component responds to several simultaneous states. For example, a selected node can finish with a warning while its configuration has already changed. Test whether the component can communicate all three facts clearly, including with motion disabled.

Keep Widgets available to test whether Quick can match the interaction quality Jim preferred. Defer a React Flow prototype while the two Qt options can answer that question with a shared harness. This proposal selects no core language, worker model, release version, license, theme or production package structure.

## 8. Consequences, risks and mitigations

Keep QML and PySide6 dependencies in the presentation adapter. Expose small state updates and bounded table models. Review object ownership and plugin discovery early. If the choice changes, expect to replace framework-specific components, gestures and rendering tests. Preserve shared fixtures, command semantics and event traces. Maintain only one production UI if a framework is accepted.

## 9. Acceptance criteria and verification

All checks below remain pending. Bring results and unresolved trade-offs to Jim for an explicit adoption decision. Record production verification separately if accepted.

| Question | Evidence for review |
| --- | --- |
| Does Quick address the initial handling gap? | Follow the [paired protocol](../research/P-01-screening.md) with matched viewport sizes and scaling. Record owner observations, frame times, input latency, stalls and memory under idle and simulated load. Investigate regressions on 25 and 100 nodes. Report 500 separately as stress. |
| Does the design work in motion and at rest? | Review a representative node, connection and inspector against the chosen visual concept. Verify stable dragging, legible warnings and immediate interaction after completion. Repeat without animation. |
| Is feedback correct and accessible? | Check visible outcomes against success, failure and cancellation traces. Reject false success or stale data shown as current. Complete core tasks by keyboard, inspect focus and scaling, and check Narrator announcements. |
| Is the boundary maintainable? | Walk through one configuration edit and one execution update. Verify graph rules can run without Qt and that the GUI does not copy a full dataset or determine execution outcomes. |
| Can it ship locally? | Under P-06 and ADR-0009, verify a clean-machine offline launch, QML imports and plugin discovery. Inventory shipped dependencies and resolve distribution obligations. |

## 10. Reconsideration triggers

Revisit Widgets if Quick retains perceptible drag lag, impairs keyboard access or makes common changes disproportionately complex. Reopen React Flow if both Qt approaches require excessive custom graph work or face unacceptable distribution constraints. Preserve negative findings and compare against the same tasks.

## 11. Related decisions and references

- [Philosophical Framework §§5 and 8](../PHILOSOPHICAL_FRAMEWORK.md), [Decision-Making Process §§7–8](../DECISION_MAKING_PROCESS.md), [Blueprint §§8, 10 and 14–15](../PRODUCT_AND_TECHNICAL_BLUEPRINT.md), [Design System §§6, 9–10 and 16](../DESIGN_SYSTEM.md).
- [P-01 scope](../research/P-01.md) and [Project Status §5](../PROJECT_STATUS.md) for the open worker, distribution and design decisions.
- Qt 6 documentation reviewed 2026-12-31 — [QML property bindings](https://doc.qt.io/qt-6/qtqml-syntax-propertybinding.html), [Behavior](https://doc.qt.io/qt-6/qml-qtquick-behavior.html) and [Graphics View](https://doc.qt.io/qt-6/graphicsview.html).

## 12. Decision history

2026-12-31 — Jim requested a draft recording his preference for Quick after the initial prototype comparison. ADR-0001 opened as Proposed. P-01 remains in progress.
