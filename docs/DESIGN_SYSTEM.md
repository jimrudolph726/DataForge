# DataForge Design System

**Version:** 0.1.2\
**Date:** December 31, 2026  
**Owner:** Jim Rudolph  
**Status:** Review draft incorporating approved design foundations  
**Canonical location:** `docs/DESIGN_SYSTEM.md`  
**Authority:** Visual language, interface behavior, interaction quality, accessibility and design verification

> Beautiful at rest. Elegant in motion. Satisfying in execution.

---

## 0. Purpose, authority and status

DataForge should be a beautifully crafted professional instrument. Its visual presentation should be as deliberate as its internal architecture. Its interface should make the construction, inspection and execution of sophisticated data workflows understandable, efficient and intrinsically rewarding.

The Design System translates this intention into a consistent language of components, layouts, visual states, interactions, feedback and acceptance criteria. It exists to make quality repeatable: the next node, dialog or data inspector should feel like part of the same application, whether developed by the owner, an AI coding agent or a future contributor.

This is a living specification, not a finished brand guide or a collection of final mockups. At this stage, it establishes a coherent design direction and a method for validating it. Exact visual tokens, component geometry, animation values and framework-specific implementations will follow experiments and explicit approval.

### 0.1 Document authority

| Document | Governing responsibility |
| --- | --- |
| [PHILOSOPHICAL_FRAMEWORK.md](PHILOSOPHICAL_FRAMEWORK.md) | Foundational authority: mission, ten pillars, three dimensions and approved Interaction Craftsmanship statement. |
| [DECISION_MAKING_PROCESS.md](DECISION_MAKING_PROCESS.md) | How alternatives are evaluated, approved, recorded and reconsidered. |
| [PRODUCT_AND_TECHNICAL_BLUEPRINT.md](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) | Product scope, system boundaries, functional requirements and roadmap. |
| `DESIGN_SYSTEM.md` (this document) | Visual and interaction standards, component contracts and design verification. |
| `adr/` and future specialized specifications | Accepted decisions and detailed requirements within their scope. |
| [PROJECT_STATUS.md](PROJECT_STATUS.md) | Current work, open decisions and next actions; not an approval authority. |
| Root `AGENTS.md` | Concise agent instructions directing contributors to authoritative documents. |

The [Product and Technical Blueprint](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) retains product and technical requirements; this document owns detailed visual and interaction guidance. The [Project Status](PROJECT_STATUS.md) tracks open design decisions and the [ADR template](adr/ADR_TEMPLATE.md) supports significant design-related architectural choices.

When a conflict arises, establish the relevant authority and approval status, then follow the decision-making process. A design mockup or an existing component is not evidence of an accepted design decision. Product scope is governed by the blueprint, not by the number of possible components described here.

### 0.2 Approval conventions

- **Approved:** An exact statement or decision explicitly accepted by the owner.
- **Approved direction:** An agreed experience or objective; the method of achieving it remains open.
- **Endorsed:** A guiding expression accepted in discussion, not an additional pillar or release requirement.
- **Proposed:** New standards, detailed behaviors, examples and verification criteria awaiting review.
- **Candidate / open:** Alternative or unresolved choice requiring evaluation; not an implementation instruction.

The design dimension, the inclusion of a Design System, and Interaction Craftsmanship are established foundations. Beauty, elegance, spatial efficiency, humane interaction, operational transparency and satisfying canvas and execution interactions are approved directions. All detailed prescriptions below are proposed unless identified otherwise. Positive feedback on the blueprint and companion documents does not automatically approve new technical or visual specifications.

### Contents

1. Design philosophy
2. Interaction Craftsmanship
3. Visual identity and visual language
4. Design tokens and theming
5. Workspace architecture and spatial efficiency
6. Node anatomy and visual states
7. Connection design and graph readability
8. Canvas interaction and authoring
9. Motion and Interaction Design
10. Execution visualization and operational transparency
11. Configuration, progressive disclosure and inspection
12. Data presentation and visualization
13. Feedback, errors, recovery and user trust
14. Accessibility and inclusive interaction
15. Component library and implementation boundaries
16. Design quality standards and validation
17. Design governance and evolution
18. Approval register, open decisions and review checklist

---

## 1. Design philosophy

**Status: Approved direction; supporting standards proposed.**

The Design Philosophy is one of the three dimensions of DataForge. It is not a separate set of foundational pillars. All ten pillars inform the user experience, just as they inform the product and its engineering. The canonical definitions belong in the Philosophical Framework.

### 1.1 Experience objectives

| Objective | What the user should experience | What to avoid |
| --- | --- | --- |
| Visual elegance | A coherent, calm and professionally crafted workspace. | Decorative complexity, competing accents, arbitrary styling. |
| Clarity | The purpose, state and consequences of an action are understandable. | Mystery icons, ambiguous statuses, hidden prerequisites. |
| Spatial efficiency | Useful information and the workflow remain prominent. | Oversized chrome, redundant toolbars, cramped canvas. |
| Visual hierarchy | Attention is directed toward the current task. | Every element demanding equal attention. |
| Consistency | Similar actions behave and look alike throughout the application. | Each feature inventing its own interaction conventions. |
| Progressive disclosure | Beginners can proceed without confronting every option. | Exposing every advanced parameter by default or hiding essential controls. |
| Responsiveness | Input produces immediate acknowledgment and predictable feedback. | Frozen interfaces and unexplained waiting. |
| Accessibility | People can perceive, navigate and operate the application comfortably. | Reliance on color, tiny controls, drag-only tasks. |
| Visual restraint | Aesthetic detail supports meaning and usability. | Unnecessary animation, alerts or decoration. |
| Humane interaction | The application respects time, attention, privacy and user intent. | Coercive prompts, repeated confirmations, destructive surprises. |

### 1.2 Application of the ten pillars

| Pillar | Illustrative design obligation |
| --- | --- |
| Simplicity | Make the shortest safe path to a useful workflow obvious. |
| Modularity | Reuse a common visual vocabulary for nodes, ports, panels and states. |
| Interconnectivity | Offer consistent connection and configuration experiences across data technologies. |
| Extensibility | New operations can join the node library without redesigning the workspace. |
| Transparency | Show transformation intent, data provenance and actual execution state. |
| Performance | Keep the interface responsive while data processing continues. |
| User ownership | Make saving, exporting, changing destinations and managing local data intelligible. |
| Reliability | Represent outcomes faithfully and protect user edits and previously valid outputs. |
| Accessibility | Provide understandable labels, keyboard alternatives, readable text and equivalent feedback. |
| Engineering restraint | Add a new UI pattern only when an existing pattern cannot adequately serve the need. |

These are examples of the framework in practice, not independent definitions of the pillars.

### 1.3 Complexity through composition

> The complexity should emerge from what the user builds, not from the difficulty of using the tool.

A first-time user should be able to construct a simple, useful workflow using the same underlying concepts that an experienced analyst uses to build a sophisticated one. Do not create two fundamentally different products for beginners and experts. Prefer understandable building blocks, contextual help, sensible defaults and discoverable advanced capabilities. A visually simple workflow is not necessarily computationally simple; the interface must not disguise important data semantics.

## 2. Interaction Craftsmanship

**Status: Approved — F-008 in the Philosophical Framework. Exact canonical wording:**

> DataForge shall make interactions feel fluid, precise, responsive and visually rewarding. Every interaction should reinforce the user's sense of clarity, control and accomplishment. Visual feedback and motion shall serve both functional understanding and aesthetic satisfaction, without introducing unnecessary distraction or friction.

This principle belongs within Design Philosophy, not as an eleventh pillar. The quoted statement is reproduced for context; the Philosophical Framework remains its canonical source.

### 2.1 Functional completeness versus experiential quality

A node editor that permits dragging is functionally complete for that action. A crafted node editor also moves naturally with the pointer, keeps connections stable, provides predictable snapping, preserves selection, and acknowledges the change without unnecessary delay or visual noise.

The difference matters throughout DataForge: choosing a source, building a join, reviewing a table, navigating a graph, stopping a run and recovering from an error should all feel considered.

### 2.2 The experience of flow

Design for sustained concentration on a data problem. Make frequent actions easy to repeat; retain useful context across selections; prefer local feedback to interruption; make experimentation reversible. Avoid forcing the user to navigate between unrelated screens to inspect a result or correct a configuration.

The objective is intrinsic satisfaction, not gamification. No points, streaks, confetti, celebratory audio or artificial waiting are required. The accomplishment is real: a useful pipeline has been constructed and executed correctly. Its visual presentation should make that achievement apparent.

### 2.3 Interaction quality contract (proposed)

For each frequently used interaction, review five questions: Is the intent discoverable? Is the response immediate? Is the behavior predictable? Is the result understandable? Can the user recover from a mistake? Include experiential review alongside correctness tests; neither substitutes for the other.

## 3. Visual identity and visual language

**Status: Approved aesthetic direction; visual choices remain open.**

DataForge should feel elegant, purposeful, fluid, transparent and rewarding. A restrained professional aesthetic is the leading direction, not an approved theme. The interface should remain pleasant in extended analytical work, not merely attractive in a screenshot.

### 3.1 Visual hierarchy

Use contrast, spacing, typography and alignment before adding decoration. The workflow canvas and task-relevant inspector should take precedence over branding and persistent navigation. Primary actions should be identifiable; secondary actions should remain available without competing for attention. Reserve strong emphasis for actual selection, meaningful execution state, validation or consequences that require action.

Use a consistent reading order. Keep labels close to associated controls. Align related controls and table columns. Use whitespace to communicate grouping rather than drawing borders around every element. Dense analytical content can be appropriate when it remains legible and navigable.

### 3.2 Surfaces, typography and icons

| Element | Proposed direction |
| --- | --- |
| Surfaces | Neutral base, distinguishable workspace/panel/overlay levels, purposeful separators and restrained depth. |
| Typography | Legible UI type, clear hierarchy, tabular numerals for metrics where appropriate; monospace for code, SQL and technical identifiers when useful. |
| Icons | One coherent icon family with consistent stroke/size conventions, supplemented by text where meaning is not obvious. |
| Shapes | Consistent corner, border and focus treatments; distinguish actionable controls from decorative surfaces. |
| Canvas | Subtle optional grid or background texture that supports positioning without competing with the graph. |
| Branding | Modest placement within the workspace; no persistent marketing elements that distract from work. |

Evaluate fonts, icons and graphical assets for accessibility, distribution rights and cross-platform rendering before adoption. The earlier browser mockup is inspiration, not a source of canonical tokens, icons or layout dimensions.

### 3.3 Semantic color

Separate **operation category** from **execution outcome**. Category accents help identify source, transform, combine, summarize, quality and destination operations. State treatments communicate selected, invalid, queued, running, waiting, succeeded, failed or stale results. An operation's category must remain understandable when its status changes.

Use redundant cues: text, icon, shape, border or pattern. Red/green alone cannot communicate failure/success. Warning and success may coexist; a successful execution with warnings must not conceal the warnings. Avoid making all routine elements highly saturated.

## 4. Design tokens and theming

**Status: Proposed token structure; all concrete values open.**

A design token is a named reusable design decision. Components should reference meaningful roles rather than embed unrelated hex colors, font sizes and animation values. This makes changes coherent and enables theme and accessibility variants without duplicating component logic.

### 4.1 Token families

| Family | Example semantic tokens (illustrative names, not code contracts) |
| --- | --- |
| Surface | `surface.workspace`, `surface.panel`, `surface.raised`, `surface.overlay` |
| Text | `text.primary`, `text.secondary`, `text.disabled`, `text.code` |
| Border/focus | `border.default`, `border.strong`, `focus.visible`, `selection.outline` |
| Action | `action.primary`, `action.secondary`, `action.destructive` and their state variants |
| State | `state.running`, `state.waiting`, `state.success`, `state.warning`, `state.failure`, `state.stale` |
| Category | `category.source`, `category.transform`, `category.combine`, `category.quality`, `category.destination` |
| Typography | `type.body`, `type.caption`, `type.heading`, `type.data`, `type.code` |
| Geometry | `space.*`, `size.control.*`, `radius.*`, `stroke.*`, `port.hitArea` |
| Motion | `motion.feedback`, `motion.transition`, `motion.easing.*`, `motion.reduced` |
| Layering | `layer.canvas`, `layer.edge`, `layer.node`, `layer.overlay`, `layer.dialog` |

Use the smallest meaningful set initially. A separate token for every individual widget is usually unnecessary. Once accepted, store tokens centrally in the implementation appropriate to the selected GUI framework; do not commit to QML, CSS or any specific token format here.

### 4.2 Theme behavior

Evaluate light and dark themes using identical semantic roles. Supporting both is a proposed direction, not an MVP commitment. A dark theme is not automatically more readable, and a light theme is not simply an inversion. Validate contrast, selected and disabled states, data tables, warnings, canvas edges and focus outlines in each supported theme. Consider system appearance preferences, high contrast and independent font scaling.

### 4.3 Token selection and approval

Start with a small representative component board containing nodes, connectors, table cells, text, buttons, inputs, focus, warning and completion states. Compare at least two visual directions where the choice is consequential. Examine real screenshots at target display scales and test sustained use. Record selected fonts, colors, spacing, states and motion values in an accepted version of this document or a referenced token specification. Document exceptions and redistribution licenses. No exact hex values, font family, spacing grid or animation duration is approved by this version.

---

## 5. Workspace architecture and spatial efficiency

**Status: Proposed desktop arrangement; final layout open.**

The central workspace should support authoring, inspecting and executing a workflow without unnecessary context switching. A candidate arrangement is:

```text
┌────────────────────────────────────────────────────────────────────────┐
│ Project / workflow name · Save state          Validate   Run / Stop   │
├─────────────┬──────────────────────────────────────────┬───────────────┤
│ Node library│ Workflow canvas                          │ Inspector     │
│ Search      │                                          │ Configuration │
│ Sources     │   Read A ──┐                             │ Inputs        │
│ Transform   │            ├─ Join ─ Filter ─ Output     │ Validation    │
│ Combine     │   Read B ──┘                             │ Explanation   │
│ Quality     │                                          │ Metrics       │
│ Outputs     ├──────────────────────────────────────────┤               │
│             │ Data preview | Schema | Execution log    │               │
├─────────────┴──────────────────────────────────────────┴───────────────┤
│ Run state · Current phase · Elapsed time · Warnings · Result freshness│
└────────────────────────────────────────────────────────────────────────┘
```

The diagram illustrates responsibilities, not fixed panel placement or pixel dimensions.

### 5.1 Workspace regions

| Region | Responsibility |
| --- | --- |
| Command area | Workflow identity, save state, core commands and current run controls. |
| Node library | Search, browse, identify and add available node types; concise descriptions. |
| Canvas | Primary visual workspace; graph authoring, navigation and execution overview. |
| Inspector | Contextual configuration and detailed understanding of the selected operation. |
| Data/diagnostic pane | Bounded previews, schema, run history and logs without losing graph context. |
| Status region | Persistent, compact communication of meaningful application and run state. |

### 5.2 Adaptive layout

Prefer resizable and collapsible panels. Preserve the graph's position and zoom when panes change. Offer a way to restore a known-good layout. On constrained screens, show the most relevant pane without forcing every region to compete for width. A collapsed panel must remain easy to rediscover. Test ordinary laptop and large-monitor arrangements, window resizing, high-DPI monitors, mixed scaling and longer labels. Avoid making exact panel dimensions or fully customizable docking a prerequisite for the first useful release.

### 5.3 Context and focus

Keep selection, active workflow, active run and displayed result clearly identifiable. Switching tabs or selecting a different node should not silently discard valid settings. Distinguish saved workflow contents from personal layout preferences where appropriate. Preserve a logical focus order when panels are collapsed or dialogs close. Keep critical run controls accessible even when the user is inspecting data elsewhere.

## 6. Node anatomy and visual states

**Status: Proposed reusable node contract.**

Nodes should be compact visual explanations of an operation, not miniature forms containing every parameter. The graph communicates relationships and intent; the inspector carries detailed configuration.

```text
             Inputs (named when necessary)
                 ○            ○
        ┌─────────────────────────────┐
        │ [icon] Join datasets    [✓] │  Operation + status
        │ Left join · account_id      │  Key configuration
        │ 250,000 rows · 1.84 s        │  Optional known run metrics
        └─────────────────────────────┘
                       ○
                    Output
```

This illustration does not specify graph direction, node size, port position or final styling.

### 6.1 Required information hierarchy

- Stable operation identity and readable title; optional user-defined label without losing the underlying type.
- Relevant configuration summary, concise enough for the canvas; detailed values on demand.
- Discoverable input/output ports and clear labels for semantically distinct inputs (e.g. left and right join).
- Current validation and execution status, plus known metrics only when associated with the displayed run.
- Clear selected and keyboard-focus states; selection must not erase outcome or warning information.

Use a common component structure across node families. Specialized nodes may introduce ports or summary fields when their behavior requires them; they should not introduce unrelated visual conventions. Compact or simplified views at low zoom are candidates. Never make reduced detail the only way to inspect a node's state.

### 6.2 Independent state dimensions

| Dimension | Examples | Design implication |
| --- | --- | --- |
| Authoring | Normal, hovered, selected, focused, being dragged | Indicates interaction without changing execution meaning. |
| Configuration | Valid, incomplete, invalid, unavailable | Communicates whether the node can run and why. |
| Execution | Queued, running, waiting, succeeded, failed, skipped, cancel requested, cancelled | Represents authoritative run/node state from the engine. |
| Diagnostics | Information, warning, error | Can coexist with other states; warning is not necessarily failure. |
| Result freshness | Not run, current for revision, prior/stale, unavailable | Identifies whether displayed data matches the relevant configuration/run. |

Do not flatten these into one mutually exclusive color. A selected node may simultaneously have stale data and an invalid new configuration, while a different run of that same node succeeded. The inspector should expose enough context to distinguish them. Layout-only edits should not by themselves mark data results stale when the engine can establish semantic equivalence.

## 7. Connection design and graph readability

Connections encode dependencies and data contracts, not decorative lines. A user should be able to trace a source through transformations to destinations, determine which port receives a dataset, and distinguish a valid graph from an incomplete one.

### 7.1 Visual grammar

Use consistent directionality and port placement within a chosen graph orientation. Candidate horizontal and vertical layouts should be evaluated. Smooth curves are a leading aesthetic direction; compare with other routing styles for legibility in dense graphs. Avoid crossings where practical, but do not imply a crossing creates a connection. Selected/hovered edges should be identifiable without making unrelated edges disappear. Port and edge hit areas should remain usable at supported zoom levels.

### 7.2 Creating and modifying connections

On connection initiation, indicate the source port and eligible targets. On hover or keyboard targeting, communicate validity and, when invalid, a concise reason. Examples include incompatible port contracts, occupied input, self-link or cycle. Enforce actual graph rules in the domain layer; the interface offers immediate guidance but is not the sole validator. Replacing an existing connection must be intentional and undoable. Never silently discard a prior edge merely because a user brushes a nearby port.

Provide a discoverable disconnect action and keyboard-accessible alternative to dragging connections. A connection gesture that is cancelled should not mutate the graph. If a node is removed, communicate which dependent edges are affected and make ordinary authoring deletion reversible.

### 7.3 Execution meaning on edges

A static edge represents a relationship in the workflow. A highlighted edge may mean that an upstream dependency has completed, or that a transfer is actually observable; these meanings must remain distinguishable. Do not depict imaginary data movement or treat the animation speed as an estimate of throughput. When execution is lazy, remote or otherwise opaque, use honest state feedback rather than simulating physical movement of records.

## 8. Canvas interaction and authoring

**Status: Approved direction of satisfying, fluid canvas interaction; detailed conventions proposed.**

| Action | Intended behavior |
| --- | --- |
| Pan | Direct movement with predictable direction; canvas remains stable after release. Provide a non-drag navigation alternative. |
| Zoom | Smooth, bounded zoom around the pointer where practical; keyboard zoom and fit-to-workflow commands. |
| Drag nodes | Nodes track input precisely, connections follow them, and selection is preserved. Commit one logical undo action for a drag. |
| Align and snap | Optional snapping and unobtrusive guides; user can override them. Evaluate whether the features help before making them defaults. |
| Select and multi-select | Clearly distinguish selected nodes, edges and focus. Support intentional group movement and clear selection. |
| Add nodes | Search or browse the library, insert at a sensible position, focus configuration if required. |
| Connect/disconnect | Immediate feedback, stable geometry and explicit rejection reasons. |
| Duplicate/delete | Predictable treatment of configuration and edges; no unannounced side effects on data files. |
| Undo/redo | Restore authoring changes as logical transactions; show what is being undone when useful. |
| Fit and locate | Return to an overview or reveal a selected/error node without losing context unexpectedly. |

A movement action and a semantic workflow edit are different. Distinguish layout changes, node configuration changes and actual run effects. Undoing a configuration edit must not imply undoing an already committed database write or file export. For destructive external effects, the user must receive appropriate safeguards before execution.

Evaluate standard desktop shortcuts and input-device conventions rather than inventing a different gesture for every action. Avoid shortcut conflicts in text fields and data tables. A node canvas must not trap keyboard focus or capture scroll events intended for another panel. Minimap, auto-layout, grouping/subgraphs and command palette are useful candidates but not mandatory MVP features. Add them only when representative workflows establish the need.

---

## 9. Motion and Interaction Design

**Status: Approved experiential direction; motion specification proposed.**

Motion should be a purposeful part of DataForge's visual language. It may make changes easier to follow, communicate relationships and create aesthetic satisfaction, but it must never obstruct productive work or substitute for genuine progress.

### 9.1 Motion principles

- **Direct manipulation takes precedence.** Dragging, panning and connection creation track input rather than waiting for a transition to finish.
- **Feedback is immediate.** Acknowledgment of an action precedes any optional visual flourish. Long-running work moves off the UI thread or equivalent presentation execution path as appropriate to the selected architecture.
- **Transitions explain change.** Motion can help users understand a panel opening, a connection being established or a node entering a completed state.
- **Interruptibility is expected.** New input should interrupt or redirect nonessential animations without leaving the interface in a contradictory state.
- **Time is respected.** No mandatory animation delay before further work, no artificially prolonged processing, and no forced replay of every transition after a fast run.
- **Reduced motion is equivalent.** Disabling movement preserves every functional cue and status; it does not remove access to actions or diagnostic information.

### 9.2 Motion vocabulary

| Event | Intended experience | Candidate treatment | What must remain true |
| --- | --- | --- | --- |
| Hover/focus | Subtle recognition | Border or surface transition | Focus remains visible without animation. |
| Selection | Immediate contextual clarity | Brief highlight transition | Inspector matches selection. |
| Drag/pan/zoom | Precise, fluid manipulation | Direct tracking and stable rendering | No lag-inducing decorative easing. |
| Valid connection | Satisfying confirmation | Edge settles into its normal state | Domain has accepted the relationship. |
| Invalid connection | Calm, understandable rejection | Distinct port/edge treatment and reason | Existing graph remains intact. |
| Panel expand/collapse | Understandable layout change | Short interruptible transition | Content remains usable, focus is preserved. |
| Node starts | Clear activity | Status text/icon and optional restrained motion | Run has actually entered the relevant state. |
| Node waits | Honest uncertainty | Distinct waiting indicator | No invented percentage or implied server activity. |
| Node succeeds | Satisfying resolution | Brief transition to stable completion treatment | Node contract fulfilled, output effects known as required. |
| Node fails | Clear, calm attention | Stable error state and accessible explanation | Failure is not concealed by animation or color. |
| Workflow succeeds | Cohesive sense of accomplishment | Graph settles into completed state, useful summary | Terminal run outcome is authoritative. |

### 9.3 Successful execution as an experience

The user constructs a workflow, validates it and starts a run. Nodes visibly enter their actual states. Completed dependencies become legible; warnings are retained. As operations complete, their status, duration and known output metrics become inspectable. When the entire workflow succeeds, it settles into a coherent, stable completion state and exposes the results.

The whole graph may acquire a restrained completion treatment, provided that individual outcomes, cached or skipped work, warnings and stale results remain distinguishable. A completion summary could include duration, nodes completed, output records where known, artifacts committed and warnings. Let the user immediately inspect the final node or output artifact. Do not steal focus from the user's current task or require dismissal of a congratulatory dialog.

The experience should be satisfying because the achievement is real. A run that fails, is cancelled or has uncertain output effects must not receive the visual treatment reserved for confirmed success.

### 9.4 Motion evaluation

Precise durations, easing curves and visual treatments are open. Prototype them with actual graph operations, fast and slow runs, several nodes completing nearly simultaneously, and large workflows. Coalesce purely visual updates where necessary without losing final states or diagnostic history. Compare reduced-motion mode and static alternatives. Inspect frame-time distributions, input latency and perceived smoothness on representative hardware. Prefer the simplest treatment that users understand and enjoy.

## 10. Execution visualization and operational transparency

**Status: Approved direction; detailed interaction requirements proposed.**

Transparency is both about data and about the application itself. Users should not have to guess whether a query was submitted, whether the application is responsive, whether they can cancel, or whether a result is current. When DataForge does not know something, it should communicate the limitation rather than conceal it.

The execution engine is the authority on run state. The graphical interface consumes shared execution events and state snapshots; it must not infer completion from animation, elapsed time or the absence of errors. See Blueprint Chapter 10 for the proposed execution model. The CLI and Python interfaces should communicate equivalent underlying semantics even when their presentation differs.

### 10.1 State presentation

| State | Suggested user-facing communication | Important distinction |
| --- | --- | --- |
| Draft / invalid | Not ready; explain missing settings or invalid connections. | Validation state, not a run failure. |
| Queued | Waiting for a dependency or available resource. | Not executing yet. |
| Running | Describe the current operation and known progress. | Actual local execution or specifically known remote phase. |
| Waiting | Awaiting database response, I/O or another identifiable dependency. | May be healthy; not automatically stalled. |
| Cancel requested | Cancellation requested; explain any ongoing activity. | Acknowledgment is not completion. |
| Cancelled | Run stopped; state completed work and cleanup limitations. | Does not guarantee external changes were reversed. |
| Succeeded | Completed; show result and committed output details as available. | Not merely submitted or buffered. |
| Failed | Failed operation, reason, consequences and recovery options. | Preserve diagnostics and useful completed work where safe. |
| Skipped | Not executed; give the reason. | Not identical to completed. |
| Stale result | Result from an earlier run or configuration revision. | Freshness is independent of current execution status. |

Warnings are diagnostic information that can coexist with a run state. If a state or metric is unavailable, show an honest unknown rather than assigning an arbitrary value. The status presentation should remain understandable with color disabled or motion reduced.

### 10.2 Progress and estimates

| Information available | What to show |
| --- | --- |
| Known processed and total units | Labeled count and meaningful percentage, with the scope and units clear. |
| Known processed units only | Count and elapsed time; no fabricated denominator. |
| Only node completion known | Completed-node count, e.g. 3 of 6 nodes; not a percentage of total work or time. |
| Reliable historical or current estimate | Clearly labeled approximate ETA, with uncertainty and scope; omit when unstable. |
| Opaque or remote operation | Current known phase, elapsed time, last reported activity and reason an estimate is unavailable. |
| No recent progress event | Indicate when progress was last reported; distinguish silence from confirmed failure. |

Do not reset a progress bar unexpectedly without indicating a change in phase or denominator. Show elapsed time consistently; do not imply a fixed duration for a variable workload. When a run contains several branches, avoid presenting the completion of one branch as the completion of the entire graph.

Example: `Query submitted to Oracle; awaiting response. Elapsed: 2m 34s. The database has not reported completion progress.` This is illustrative copy, not a claim that Oracle integration exists. If the connector cannot confirm submission, the message must say what is actually known.

### 10.3 Execution controls and run context

- Run and cancellation actions should receive prompt visible acknowledgment. Show a clear distinction between readiness, execution and cancellation pending.
- Make the current run identifier, workflow revision and relevant parameter context discoverable. If older results are visible, label the run to which they belong.
- While a run is active, allow safe navigation and inspection. Prevent semantic edits to the active execution snapshot, or explicitly apply them only to a future run according to the accepted architecture.
- Explain when an operation does not support immediate cancellation, including potential output effects or required cleanup. Do not report cancellation as complete before the engine can establish the outcome.
- On closing the workspace with active execution, present choices supported by the actual runtime. Do not offer or imply background continuation until that capability exists.
- Avoid UI updates that interfere with active text entry, selection or scrolling. Preserve a user's chosen context when terminal events arrive.

### 10.4 Execution summary and diagnostics

A run summary should answer: What ran? What succeeded, failed or was skipped? What outputs were committed? What warnings occurred? How long did it take? What can the user do next? Show known counts and metrics with clear scope. A preview count is not a full row count; a node duration is not necessarily the entire run duration. If a sink's final state is uncertain, say so explicitly.

Logs should be searchable or filterable when practical, with meaningful timestamps, node context and severity. Preserve a terminal summary independently of any transient animation or dropped progress event. Make technical details available without overwhelming routine operation. Do not expose credentials, raw sensitive payloads or unredacted connector diagnostics in ordinary status or logs.

---

## 11. Configuration, progressive disclosure and inspection

**Status: Proposed patterns implementing simplicity and transparency.**

The inspector should reveal the meaningful options of a node without making its canvas representation complicated. Related nodes share recognizable controls, while configuration remains appropriate to each operation's semantics. A CSV reader and database query may be distinct node types internally while belonging to a coherent source category in the library.

### 11.1 Configuration hierarchy

1. **Identity and intent:** Operation type, user-defined label if supported, concise description of what it does.
2. **Essential settings:** Required inputs and choices needed for a useful valid configuration.
3. **Validation:** Inline explanation of missing, incompatible or potentially consequential settings.
4. **Advanced settings:** Discoverable controls for less common semantics or tuning, grouped by purpose.
5. **Inspection:** Input/output information, configuration explanation, metrics and diagnostics tied to the appropriate run.

These are logical groupings, not a requirement to create five panels or tabs. The selected layout should reduce the number of context switches for real analyst tasks.

### 11.2 Configurable node patterns

| Node family | Essential configuration | Additional options to reveal when supported |
| --- | --- | --- |
| Source | Source type or file, connection profile, table/sheet/query as relevant. | Encoding, schema inference/casting, column selection, filters, pagination, authentication settings. |
| Join | Inputs, join kind and matching column pairs. | Composite keys, cardinality validation, null matching and column conflicts. |
| Filter | Column/expression, operator and value. | Multiple conditions, logical grouping, type handling and supported expressions. |
| Aggregate | Group keys and measures (function, source field, alias). | Multiple measures, distinct count, null and numeric semantics where applicable. |
| Validate | Rule, target fields, expected condition. | Severity, failure policy and bounded diagnostic examples. |
| Destination | Format, output path or connection and overwrite policy. | Format settings, partitioning or transaction behavior when supported. |

This is an illustrative catalog of UX patterns, not an expansion of the blueprint's MVP scope. A control for an unsupported operation should not pretend that functionality exists. Expose meaningful advanced options when the selected engine supports them and their semantics are documented.

### 11.3 Schema-aware configuration

Populate column selections from known upstream schema where feasible. When schema is unknown, indicate the reason and whether the user can load a bounded preview, refresh metadata or enter a validated manual value. Avoid unexpectedly executing costly remote queries on node selection. Identify stale schema when upstream settings change. Distinguish a schema inferred from a sample from a guaranteed or declared schema.

For joins, explicitly identify which column belongs to which input, and describe the behavior of the selected join type in plain language. Warn when known cardinality or duplicate characteristics may expand the output; do not claim a full cardinality check unless it was performed. For aggregations, preview the planned output aliases and known types without presenting inferred schema as a materialized result. Use typed fields rather than requiring users to memorize syntax for ordinary operations.

### 11.4 Inspection and explainability

Where information is available, users should be able to inspect:

- The operation's intent and actual configuration, including consequential defaults.
- Input/output schema, bounded preview and known row metrics.
- The displayed run's identity, duration, warning and error history.
- Upstream lineage and the source of results at node level.
- An understandable explanation of the transformation and its limitations.

A SQL or Python representation may be valuable as educational context. Identify whether it is the exact executed code, an equivalent under documented assumptions or only an illustrative explanation. Do not manufacture equivalent code for unsupported semantics or imply that complex custom code has complete inferred lineage. Column-level lineage and generated code views are candidates, not a requirement for every first-release node.

### 11.5 Editing behavior

Preserve valid settings across selection changes. Clarify whether an edit applies immediately to the authoring model, is a draft requiring Apply, or belongs to a future execution. Use consistent validation timing and retain entered values when validation fails. Display field-level errors near the field; a global summary may help locate multiple issues. Prefer safe defaults and undo over unnecessary confirmation dialogs; use explicit confirmation where external effects are destructive or difficult to reverse.

## 12. Data presentation and visualization

**Status: Proposed data inspection standards.**

Data presentation is central to DataForge's professional identity. Tables should feel like first-class workspaces rather than generic widgets. They should be visually calm, efficient, accurate and consistent across source, transform and destination nodes.

### 12.1 Table and schema grammar

| Element | Proposed standard |
| --- | --- |
| Headers | Clear column names, accessible sort state, discoverable type information. |
| Numeric values | Consistent alignment and precision display; use tabular numerals where useful. |
| Dates and times | Consistent formatting with timezone or parsing context when relevant. |
| Missing values | Distinguish null, empty string, zero and unavailable information. |
| Long text | Truncate visually when necessary; provide a way to inspect the full authorized value. |
| Selection | Clear cell/row focus and predictable copy behavior. |
| Errors | Distinguish invalid/parsing-error values from valid missing data. |
| Schema | Show known type, nullable/required information and available metadata with provenance. |
| Density | Compact readable defaults; evaluate user-adjustable density and font scale. |

Display formatting must not silently alter data. A rounded display does not imply the stored value was rounded. An identifier with leading zeroes must not be treated as a number merely for visual convenience. Use explicit information about formatting, precision and source type where these affect interpretation.

### 12.2 Preview scope and resource limits

A data preview is not automatically the whole dataset. Clearly label the preview method, displayed row count, total count if known, and any truncation or sampling. Distinguish sorting/filtering the preview from applying a transformation to the workflow; if a control only rearranges currently loaded rows, say so. A schema inferred from preview data may differ from the actual dataset.

Use a bounded data model and evaluate paging/virtualization rather than moving entire datasets into the graphical interface. Blueprint NFR-04 proposes investigating bounded previews of 100–1,000 rows; these are evaluation candidates, not a fixed default or release guarantee. Preserve scroll and selection appropriately when changing tabs. Cancel or discard superseded preview requests safely when the user changes selection. Show loading, empty, unavailable, partial and stale states distinctly.

### 12.3 Data summaries and quality indicators

Show only metrics whose scope is known: rows, columns, missing counts, distinct counts, min/max or quality-rule outcomes where available. Indicate whether they were computed from a sample, materialized dataset or external source. Do not introduce expensive profiling automatically just to populate decorative cards. Provide explicit actions for more expensive inspection. Graphs and distributions may be useful for data quality and exploration; a general-purpose dashboard builder is not an MVP obligation.

## 13. Feedback, errors, recovery and user trust

**Status: Proposed implementation standards for approved transparency and humane interaction directions.**

Feedback should match the significance and urgency of the situation. A normal successful save does not require a modal dialog. An irreversible overwrite or ambiguous external write deserves explicit attention. Calm communication should remain specific enough for the user to make a decision.

### 13.1 Feedback hierarchy

| Level | Use | Candidate presentation |
| --- | --- | --- |
| Routine acknowledgment | Selection, save, ordinary edits | Local state change or compact status text. |
| Informational | Current phase, known count, useful guidance | Contextual message, inspector or status region. |
| Warning | Recoverable concern or consequential configuration | Inline warning with explanation and next action. |
| Error | Failed validation or operation | Clear affected node/field, cause and recovery path. |
| Critical decision | Destructive action, unsaved changes, uncertain external effects | Focused confirmation with explicit consequences and safe choices. |

Avoid repeated popups for the same underlying failure. Associate errors with their sources in the graph or configuration. Preserve diagnostics after an unobtrusive notification disappears. Use plain language and consistent severity conventions.

### 13.2 Error-message structure

A useful message identifies the operation, the known reason, the affected scope, the known consequences and the available next steps. Separate verified causes from possible explanations. Provide optional safe technical details for experienced users.

**Illustrative example — missing join key:**

> **Unable to join datasets.** The right input does not contain the selected column `account_id`. The input contains a similarly named column, `AccountID`. Review the matching columns in the join configuration. Three preceding nodes completed. No destination node was executed.

Only report the similar column, preceding successes and untouched destinations when those facts are established. Never claim that all source files or databases were unchanged unless the runtime can verify the relevant effects. Technical detail may include a stable error code, node ID and a redacted diagnostic, not credentials or full sensitive data.

### 13.3 Recovery and safety

Provide undo/redo for reversible authoring operations, clear save state and a recovery path for interrupted editing where supported. Explicitly communicate when a result or output might have been partly committed. Offer retry or rerun only with the semantics and side-effect risks made clear. A retry of a database write is not automatically safe. When a project or node cannot be loaded, preserve the original file and explain compatibility or missing dependency issues; do not silently discard unknown configuration.

Credential controls should distinguish saved connection references from secret values, protect secrets from previews and ordinary logs, and avoid copying them into shared diagnostic exports. Preview access, exports and diagnostic sharing follow product permissions and security requirements. Do not add telemetry or transmit user data by default to implement a design feature without an accepted privacy decision.

---

## 14. Accessibility and inclusive interaction

**Status: Approved accessibility direction; detailed targets proposed.**

Accessibility and beauty reinforce one another. Readable text, clear hierarchy, sufficient contrast, meaningful labels and predictable interaction improve the experience for many users. A node-based editor must not treat visual drag-and-drop as the only valid way to create or inspect a workflow.

### 14.1 Proposed baseline

| Area | Design requirement to validate |
| --- | --- |
| Keyboard navigation | Core authoring, configuration, run, inspection and cancellation actions available without exclusive pointer drag. |
| Focus | Visible focus indicator, logical tab order, no traps; restore focus appropriately after overlays close. |
| Non-color cues | Distinguish status, selection, validation and errors using labels/icons/shapes in addition to color. |
| Contrast | Evaluate text, controls, edges, port states, focus and warnings in each supported theme. |
| Scaling | Legible UI and usable controls at supported display/text scaling; no clipped critical controls. |
| Assistive technology | Accessible names, roles, values and state changes; evaluate with actual target-platform screen readers. |
| Motion | Respect reduced-motion preferences where supported; provide an equivalent static experience. |
| Input alternatives | Keyboard-accessible port targeting and node selection; avoid precision-only targets. |
| Language | Plain, consistent labels and error explanations; do not rely solely on jargon. |

A searchable graph outline or structured node/connection list is a candidate for accessible graph navigation. Evaluate whether existing platform accessibility facilities can serve the need before introducing a parallel editor. Announce consequential execution changes accessibly without flooding screen readers with every progress update. Tooltips may supplement a label; they should not be the only source of critical information.

### 14.2 Evaluation guidance

The blueprint identifies WCAG 2.2 as an informative reference for applicable accessibility concepts. See [WCAG 2.2](https://www.w3.org/TR/WCAG22/). It is not a claim that a desktop application is certified or automatically conforms to every web criterion. For early design review, investigate applicable AA contrast targets (such as 4.5:1 for ordinary text and 3:1 for large text or applicable non-text UI boundaries) with their relevant exceptions and context. Verify accessibility on the actual chosen framework and operating system, not merely in a static mockup.

Treat accessibility failures in core tasks as functional problems. If an advanced canvas action is temporarily inaccessible, document the limitation, provide a meaningful alternative where possible, and address it before declaring the relevant capability complete.

## 15. Component library and implementation boundaries

**Status: Proposed component strategy; no GUI technology accepted.**

The Design System should be implemented through shared components and semantic tokens rather than repeated custom styling. The presentation layer should remain separate from domain execution, persistence and external connector logic. Reusable UI components can present state and issue application commands without becoming the authority for pipeline semantics.

### 15.1 Initial component families

| Family | Examples | Shared contract |
| --- | --- | --- |
| Actions | Button, icon action, menu item, toolbar | Label, enabled/focus/pressed states, intent, shortcut where appropriate. |
| Configuration | Text field, numeric field, selector, condition editor, column picker | Value, validation, accessible label, required/optional state and change behavior. |
| Graph | Node shell, port, edge, selection treatment, canvas controls | Stable identity, category, domain state, accessible interaction and geometry. |
| Inspection | Data table, schema view, metric, log entry | Scoped data, loading/empty/error/stale states, bounded models. |
| Layout | Panel, splitter, tabs, disclosure, dialog | Focus, sizing, overflow, consistent hierarchy. |
| Feedback | Status indicator, progress, warning, error, summary | Authoritative state, scope, uncertainty and recovery affordance. |

Start with the components needed for the first validated workflow. Do not build a universal UI toolkit in advance. A separate component gallery or harness is useful for testing representative states, themes, scaling and reduced motion; it need not be part of the shipped application.

### 15.2 Component specification template

For nontrivial components, record the following in the design specification or adjacent development documentation. Keep routine components lightweight.

```markdown
### Component: [Name]

Purpose and supported tasks:
Canonical token roles:
Anatomy and information hierarchy:
Inputs, events and external state dependencies:
States (normal, focus, disabled, loading, error, etc.):
Interaction and keyboard behavior:
Motion and reduced-motion behavior:
Accessibility semantics:
Sizing, scaling and overflow:
Data/privacy/resource constraints (if relevant):
Examples and counterexamples:
Acceptance evidence:
Related requirements / ADRs / approved exceptions:
```

### 15.3 Boundary between engine and presentation

A node's visual state is derived from authoritative application/domain state and execution events. The engine does not import graphical component types or rely on animations completing. The interface does not independently decide whether a run succeeded, whether a join is valid or whether a sink committed. It may maintain view-specific state (selection, zoom, panel visibility, temporary gesture state) and provide immediate feedback from validated models.

The GUI should acknowledge requests promptly even when operations take longer. Worker isolation, event coalescing, thread affinity, memory bounds and cancellation will be evaluated through the technical decision-making process. A framework's advertised GPU acceleration or animation support does not establish real-world fluidity. Test integration under processing load before approval.

### 15.4 AI-generated interface code

Codex should use the accepted component library, state semantics and tokens. It must not introduce arbitrary new styles or reinterpret a mockup as an accepted design. If a new visual pattern is necessary, explain the need and evaluate it proportionately. Reuse existing behavior before duplicating it; do not introduce abstraction merely to avoid a small amount of straightforward code. For significant interface changes, include screenshots, interaction demonstrations or measured observations appropriate to the change, and report what has not been tested.

---

## 16. Design quality standards and validation

**Status: Proposed acceptance and experiment plan.**

A feature is not visually complete merely because it functions correctly. It should also meet the relevant design, accessibility, responsiveness and transparency expectations. Some attributes are measured; others require informed judgment and observation. Neither screenshot attractiveness nor frame rate alone is a substitute for usability.

### 16.1 Design acceptance criteria

The identifiers below are proposed review aids. They supplement, rather than replace, the blueprint's functional and nonfunctional requirements.

| ID | Criterion | Example acceptance evidence |
| --- | --- | --- |
| DS-01 | Visual coherence | Components use approved roles, typography, spacing and interaction patterns; exceptions documented. |
| DS-02 | Spatial efficiency | Representative workflows remain usable on supported laptop and larger layouts; panels resize/collapse without losing context. |
| DS-03 | Node readability | Users identify operation, important settings, connection semantics and status without opening every node. |
| DS-04 | Fluid manipulation | Drag, zoom and pan remain smooth and precise at supported graph sizes, including during execution. |
| DS-05 | Connection clarity | Valid and invalid targets are understandable; accidental connection changes can be avoided or undone. |
| DS-06 | Honest progress | Known totals, elapsed time and uncertainty are communicated; no fictitious percentages or success states. |
| DS-07 | Execution satisfaction | Completed nodes and successful workflows are legible and aesthetically satisfying, with useful summaries and no imposed waiting. |
| DS-08 | Configuration clarity | Required and advanced settings are distinguishable; validation and explanations guide the user to a valid configuration. |
| DS-09 | Inspection integrity | Preview scope, schema provenance, run context and freshness are explicit; display does not silently change underlying values. |
| DS-10 | Recovery and trust | Errors identify the affected scope; cancellation, undo and output effects are honestly communicated. |
| DS-11 | Accessible core tasks | Keyboard alternatives, visible focus, non-color cues, readable scaling and appropriate assistive-technology behavior verified. |
| DS-12 | Reduced motion | Equivalent functionality and state communication without nonessential animations. |
| DS-13 | Responsiveness under load | User input remains responsive during representative computation and preview loading. |
| DS-14 | Maintainable UI | Shared tokens/components used appropriately; presentation remains decoupled from execution semantics. |
| DS-15 | User understanding | Representative users explain what their workflow does, what is happening and how to inspect or recover results. |

### 16.2 Performance investigation targets

Reuse the blueprint's provisional NFRs to avoid establishing competing targets. NFR-01 investigates approximately 60 fps for typical graph navigation on reference hardware (about 16.7 ms per frame at 60 Hz); evaluate p95 frame times, visible stutter and input response as well as average frame rate. NFR-02 investigates representative graphs of 25, 100 and 500 nodes with connections. NFR-03 investigates prompt command acknowledgment, initially under 200 ms in normal conditions, while distinguishing acknowledgment from completion. NFR-04 evaluates bounded data previews. NFR-09 covers accessibility.

These are **investigation targets**, not guaranteed release limits or hard-coded design values. Define reference hardware, display scaling, refresh rate, OS, library versions, graph complexity, dataset size and active worker conditions. Repeat tests, record tail behavior and note what is not measured. Establish accepted thresholds after experiments. Do not optimize solely for an attractive benchmark while sacrificing correctness, readability or user control.

### 16.3 Representative usability tasks

Use synthetic or otherwise authorized data and realistic tasks. For example, ask a participant to:

1. Open a sample workflow, identify its sources and explain what it produces.
2. Create a file-based workflow from scratch using the node library, connect a transform and export a result.
3. Change a filter or join setting, inspect the result and distinguish a prior preview from a current one.
4. Identify why a connection or configuration is invalid and recover without assistance where possible.
5. Start a slow or opaque operation, explain what is known about progress and request cancellation.
6. Rearrange a graph, zoom to an error and return to an overview; repeat core actions with keyboard alternatives.
7. Review a successful run and locate committed output information; compare with a failed or partial run.

Observe completion, errors, time to first useful pipeline, confidence, perceived effort and satisfaction. Ask what participants believe each status means rather than merely whether they like its color. Include first-time users and experienced analysts when feasible. Do not claim validation from owner-only inspection or a small informal sample; report participant count and limitations. The desired outcome is an analyst who looks forward to building the next pipeline, but that is an aspiration to test, not an established result.

### 16.4 Design review checklist

- [ ] The interface supports the intended task without unnecessary steps or distracting elements.
- [ ] Labels, icons, typography, alignment and hierarchy communicate meaning clearly.
- [ ] Layout handles scaling, long labels, small windows and supported themes.
- [ ] Selection, validation, execution and freshness states remain distinct.
- [ ] Progress, errors, warnings, cancellation and terminal outcomes are truthful.
- [ ] Keyboard/focus, non-color cues and reduced-motion behavior are verified as applicable.
- [ ] Data previews identify scope and provenance, and sensitive content is protected.
- [ ] Interaction is responsive, interruptible and satisfying during representative workloads.
- [ ] Existing design components and tokens are reused appropriately.
- [ ] Known limitations and test evidence are recorded; significant deviations are explicitly reviewed.

---

## 17. Design governance and evolution

**Status: Proposed operating guidance under the approved Decision-Making Process.**

The Design System should evolve as we learn, while the underlying Design Philosophy remains relatively stable. Apply the seven-step decision-making process proportionately. Small fixes within established conventions do not require formal records; consequential changes to visual identity, graph interaction, accessibility contracts or GUI architecture warrant deliberate evaluation and approval.

### 17.1 Development sequence

| Stage | Purpose | Expected output |
| --- | --- | --- |
| Design discovery | Understand analytical tasks, pain points and desired experience. | Task flows, design principles and unresolved questions. |
| Visual exploration | Compare representative visual directions and workspace arrangements. | Labeled exploratory mockups; no implicit final theme. |
| Interaction prototypes | Test manipulation, configuration and execution states. | Comparable experiments with observations, measurements and limitations. |
| Design baseline | Approve essential tokens, state grammar and component patterns. | Versioned accepted design specification and applicable decisions. |
| First working slice | Apply the baseline to an end-to-end workflow. | Real interactions, bounded data previews and authoritative execution feedback. |
| Evaluation and refinement | Improve based on user observation, profiling and correctness tests. | Updated standards, regression checks and documented decisions. |

The exploratory browser prototype from our discussions demonstrates possible interactions; it is not production code or a final design. Qt Quick/QML with PySide6 remains a leading GUI candidate, alongside Qt Widgets and a React Flow-based approach. The selected technology should be justified by our decision methodology, not by this document. Compare real node movement, connections, data models, state feedback, accessibility, licensing, packaging and integration burden using representative prototypes.

### 17.2 Versioning and change control

Keep the canonical Design System in version control. Use links to approved decisions, component examples and test evidence rather than duplicating architectural contracts. When a visual standard changes, update the authoritative specification, identify affected components and plan any necessary migration. Preserve previous versions and rationale. If an exception is necessary, describe its scope, reason, consequences and review trigger; do not silently erode consistency.

Exact screenshots, palettes, motion values and component contracts can be maintained in specialized documents or implementation assets once justified. Avoid creating a large design infrastructure merely because it may eventually be needed. The Design System should grow alongside actual product capabilities.

### 17.3 Contributor and Codex expectations

The [root agent instructions](../AGENTS.md) refer contributors to this document, the Philosophical Framework, the Decision-Making Process, the relevant blueprint requirements and accepted decisions. They direct agents to distinguish approved standards from proposals and to report what they actually tested. A generated mockup is a proposal. An implementation that compiles is not evidence of interaction quality. Human review and meaningful validation remain essential.

## 18. Approval register, open decisions and review checklist

### 18.1 Foundations carried forward

| Item | Status |
| --- | --- |
| Mission, ten pillars and three philosophical dimensions | Approved; canonical in the Philosophical Framework. |
| Beauty, elegance, spatial efficiency, clarity and humane interaction | Approved direction. |
| Design System as a first-class document within Design Philosophy | Approved direction; documentation hierarchy accepted. |
| Interaction Craftsmanship (F-008) | Approved; exact wording reproduced in Section 2. |
| Smooth, satisfying zooming, panning, dragging, connecting and rearranging | Approved experiential direction; implementation open. |
| Visually satisfying node and workflow completion without gamification | Approved experiential direction; implementation open. |
| Data and operational transparency | Approved direction; detailed state treatment remains proposed. |
| Complexity through composition and experiential aspiration | Endorsed guiding expressions. |
| Detailed tokens, patterns, component conventions and acceptance criteria in this document | Proposed for review. |

### 18.2 Open design decisions

| Question | Suggested evidence before approval |
| --- | --- |
| GUI framework and rendering strategy | Equivalent graph prototypes, representative data models, accessibility, packaging and licensing evaluation. |
| Overall aesthetic and light/dark theme scope | Component boards, sustained-use feedback and contrast checks. |
| Fonts, icons, palettes and token values | Comparative visual studies, legibility and redistribution review. |
| Workspace/panel arrangement and adaptive behavior | Task-based usability and window-size/scaling trials. |
| Graph orientation, port geometry, edge routing, node density | Readability and interaction evaluation on representative graphs. |
| Navigation gestures, snapping, keyboard commands | Comparative task observations and accessibility review. |
| Completion visual treatment and motion timing | Real-state execution scenarios, reduced-motion mode and performance measures. |
| Data inspection layout, preview controls and display density | Realistic datasets, resource limits and user feedback. |
| Supported accessibility behavior and performance thresholds | Framework-specific testing, reference hardware and measured evidence. |

No GUI framework, visual tokens, final layout, animation timings, branding or release scope are accepted by this draft. No benchmark, accessibility audit or user study has yet been conducted for this document.

### 18.3 Owner review before approval of version 1.0

- [ ] Confirm the approved Interaction Craftsmanship wording and its relationship to Design Philosophy.
- [ ] Confirm that the design standards communicate the intended professional, elegant, humane and satisfying experience.
- [ ] Review the node, connection and canvas interaction standards, including their distinction from implementation choices.
- [ ] Review operational transparency, honest progress, execution feedback and result freshness guidance.
- [ ] Review configuration, data inspection, accessibility, recovery and security-related presentation rules.
- [ ] Approve or revise proposed component and token conventions, acceptance criteria and design governance.
- [ ] Confirm that exact appearance and technical choices remain open pending evidence.
- [ ] Confirm the integrated Blueprint cross-references and canonical framework wording against the repository baseline.
- [ ] Record explicit approval of the remaining proposed standards and update the version.

### 18.4 Version history

| Version | Date | Description |
| --- | --- | --- |
| 0.1.0 | 2026-12-31 | First standalone review draft. Preserves approved design foundations and expands visual language, canvas interaction, motion, transparency, accessibility, component patterns and design validation. |
| 0.1.1 | 2026-12-31 | Documentation integration: canonical paths, references and obsolete planning notes reconciled. No substantive approval or technical decision changed. |
| 0.1.2 | 2026-12-31 | Updated repository and handoff references. |

---

**Beautiful at rest. Elegant in motion. Satisfying in execution.**

DataForge should not merely be capable of constructing a sophisticated workflow. It should make that act understandable, expressive and rewarding. Its visual identity should be a natural consequence of the care with which its underlying software is engineered.
