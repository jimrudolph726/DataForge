# DataForge
## Product and Technical Blueprint

**Version:** 0.1.2 — integrated planning review draft\
**Date:** December 31, 2026  
**Owner:** Jim Rudolph  
**Status:** Planning baseline accepted for evaluation. Detailed proposals retain their individual statuses. Production implementation remains unauthorized.\
**Canonical location:** `docs/PRODUCT_AND_TECHNICAL_BLUEPRINT.md`  
**Intended audience:** Product owner, future contributors, and AI-assisted development agents

> Give people the power of data engineering without its traditional complexity.

---

## How to read this blueprint

This is DataForge's initial living specification. It captures the philosophical framework and decision-making process already approved by the owner, translates those principles into proposed requirements, and establishes a disciplined path toward technical decisions. It is comprehensive in scope, not a claim that every implementation question has been resolved.

| Status | Meaning |
|---|---|
| **Approved** | Explicitly endorsed foundational decision; preserve unless the owner deliberately revises it. |
| **Proposed** | Recommended baseline in this draft; review and approve before treating it as binding. |
| **Candidate** | Technology or architecture to evaluate, not a commitment. |
| **Open** | Decision requires evidence, a prototype, or owner judgment. |
| **Deferred** | Outside the proposed initial scope; may be revisited. |

All requirements, numerical targets, technology choices, pricing, file formats and architectural specifics introduced by this document are **proposed** unless explicitly marked approved. Requirement identifiers are stable references for discussion and future traceability, not evidence of completed implementation.

### Contents

1. Mission and philosophical framework
2. Product philosophy and vision
3. Engineering philosophy
4. Design philosophy and Interaction Craftsmanship
5. Decision-making and architecture governance
6. Market and user research
7. Product scope and functional requirements
8. System architecture and interfaces
9. Node framework and data model
10. Workflow execution and observability
11. Data processing, persistence and interoperability
12. DataForge Design System
13. Security, privacy and reliability
14. Engineering standards, testing and performance
15. Development roadmap and technical evaluations
16. Commercialization, distribution and support
17. Documentation, Codex handoff and decision register
18. References and review checklist

---

# 1. Mission and philosophical framework

**Canonical authority:** [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md). The mission, ten pillar names and order, and three-dimensional hierarchy are approved. The expanded formal pillar definitions retain their individual approval statuses there.

## 1.1 Mission

> Give people the power of data engineering without its traditional complexity.

## 1.2 The philosophical hierarchy

Mission → Ten Pillars → Product, Engineering and Design philosophies → specifications and implementation. All ten pillars inform all three dimensions. The canonical hierarchy and formal definitions are in the [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md).

## 1.3 The Ten Pillars

Simplicity, Modularity, Interconnectivity, Extensibility, Transparency, Performance, User ownership, Reliability, Accessibility and Engineering restraint. This list is a navigation summary, not a ranking or a second definition. See framework §3 for statements, rationale, implications, anti-patterns and illustrative acceptance evidence.

## 1.4 Guiding expressions

The canonical expressions and their individual statuses are in [Philosophical Framework §5](PHILOSOPHICAL_FRAMEWORK.md). In particular, complexity should emerge from what the user builds, not from the difficulty of using the tool.

---

# 2. Product philosophy and vision

## 2.1 Product definition

DataForge is envisioned as a local-first visual data engineering platform for analysts who need to automate repeatable data preparation, reconciliation, transformation and reporting workflows. Users assemble configurable nodes on a visual canvas; a separate execution engine validates and runs the workflow, reports meaningful events and produces portable outputs.

**Proposed positioning:** A beautifully crafted visual data engineering tool for everyday analysts, with an approachable interface and a path from no-code workflows to programmable automation.

DataForge is not primarily a dashboard builder, database administration suite, spreadsheet replacement, cloud data warehouse, general-purpose programming language, or enterprise workflow orchestration platform. It can interoperate with these tools.

## 2.2 Core value proposition

1. Build a repeatable pipeline once instead of repeating manual spreadsheet or scripting tasks.
2. Understand how records and schemas change through each operation.
3. Observe execution without unexplained waiting.
4. Run the same workflow through a GUI or headless interface, as supported.
5. Keep ownership of data and workflows while connecting to existing tools.
6. Experience professional software that is pleasant to use and rewarding to master.

## 2.3 Design for composition

The visual graph is the language of composition; each node should express a comprehensible unit of work. A source reader and a database query may share a category and common configuration patterns, while retaining distinct internal contracts. A join can expose multiple join types without forcing a separate visual node for each type. An aggregation may calculate several named metrics in one node.

Avoid both extremes: hundreds of superficially different nodes and a universal node that obscures its purpose behind complex options. Advanced behavior is exposed progressively, with schema-aware suggestions and explicit defaults.

## 2.4 Product success measures

The following are proposed measurement questions, not forecasts or achieved results:

| Measure | Why it matters |
|---|---|
| Time to first successful pipeline | Indicates approachability. Initial research target: 10–15 minutes for a guided two-file workflow. |
| Repeat-run success | Measures whether a saved workflow actually removes repetitive work. |
| Task completion and correction rate | Reveals confusing controls and risky defaults. |
| Time to diagnose a failed node | Evaluates transparency and actionable error design. |
| Correctness against expected results | Non-negotiable quality gate for supported operations. |
| Canvas responsiveness during execution | Evaluates craftsmanship and background execution. |
| Continued use and willingness to pay | Evaluates real product value, not enthusiasm for a demo. |
| Support time per active user | Evaluates sustainability for a one-person business. |

Gather product research with informed consent and without collecting customers' sensitive data. Telemetry must not be required for local workflow execution.

# 3. Engineering philosophy

**Approved direction:** deliberate, modular, reliable, efficient and understandable infrastructure; UI-independent execution; documented architectural rationale. The specific practices in this chapter are proposed.

A maintainable system is a product feature, even when the user cannot see it. Choose architectures that the owner can understand and sustain. Use established engines rather than implement data processing primitives from scratch unless evidence establishes a need.

| Standard | Practical guidance |
|---|---|
| Separation of concerns | Domain, execution, adapters and presentation have distinct responsibilities. |
| Dependency direction | The core does not import desktop frameworks, presentation models or scheduling clients. |
| Readability | Descriptive names, explicit contracts, short focused functions; avoid cleverness for its own sake. |
| Testability | Node logic, graph validation and execution can run without a graphical environment. |
| Evidence-driven performance | Benchmark before and after optimization; keep reproducible test inputs. |
| Evolution | Version persisted formats and external contracts; document migration and deprecation. |
| Restraint | Prefer one execution engine and a small number of well-understood libraries initially. |
| Ownership | The owner reviews and understands foundational code and its trade-offs. |

Use a modular monolith as the leading initial architectural hypothesis. Separate logical modules do not require separate network services. Worker processes may still be appropriate for isolation, cancellation or CPU-bound work; that is an execution choice, not a commitment to microservices.

# 4. Design philosophy and Interaction Craftsmanship

**Approved direction:** beauty, elegance, clarity, efficient use of screen space, humane interaction and professional visual satisfaction are first-class concerns, not decorative finishing work.

The interface should feel like a well-crafted professional instrument: calm, precise and rewarding. Users should be able to focus on their data rather than negotiate with the interface. Avoid unnecessary dialogs, redundant interactions, ambiguous states and forced waiting.

## 4.1 Interaction Craftsmanship — approved statement

See [Philosophical Framework §5.3](PHILOSOPHICAL_FRAMEWORK.md) for the exact approved statement (F-008). It belongs within Design Philosophy, not as an eleventh pillar. The [Design System §2](DESIGN_SYSTEM.md) translates it into visual and interaction expectations.

## 4.2 Design principles

Visual elegance; clarity; spatial efficiency; hierarchy; consistency; progressive disclosure; responsiveness; accessibility; visual restraint; humane interaction. Treat these as design guidance that implements the philosophical framework. In particular:

- Make canvas manipulation natural: cursor-centered zoom, smooth pan, precise dragging, live connection feedback, optional alignment and snapping, and useful keyboard equivalents.
- Make success beautiful without turning work into a game. Node completion should use a restrained, legible visual transition; full-workflow completion should provide a cohesive state and useful summary.
- Animate connections to represent actual activity or satisfied dependencies only, with clear semantics. Do not animate imaginary data movement.
- Honor reduced-motion preferences and allow users to disable nonessential effects. Never delay completion to show an animation.
- Never make the default interface busy merely to expose every feature. Keep advanced options discoverable.

Detailed visual tokens and final layout remain open; see Chapter 12.

# 5. Decision-making and architecture governance

**Canonical authority:** [Decision-Making Process](DECISION_MAKING_PROCESS.md). The seven-step process and principles of proportionality, conscious trade-offs and reconsideration are approved. Detailed governance conventions remain proposed as recorded there.

For consequential choices, define the problem, compare alternatives, consult the framework, evaluate the three dimensions, validate assumptions, document the decision, and implement and evaluate. This is a summary only. Apply the canonical procedure in proportion to the significance of the choice.

## 5.1 ADR template

Use the [standalone ADR template](adr/ADR_TEMPLATE.md) under the governance document's conventions. Preserve original accepted reasoning and use amendments or superseding ADRs for consequential changes. Neither a prototype nor an AI recommendation establishes approval.

---

# 6. Market and user research

**Status: Preliminary research; commercial demand and competitive advantage are unvalidated.**

## 6.1 Primary user personas

| Persona | Problem | Desired outcome |
|---|---|---|
| Spreadsheet-heavy business analyst | Repeated merges, cleaning, extracts and manual checks; limited coding. | Build a repeatable workflow with understandable operations and no infrastructure setup. |
| Technical financial/operations analyst | Multiple databases/files, complex joins, reconciliation, time pressure. | Reusable parameters, validation, data lineage, predictable outputs and clear progress. |
| Analytics engineer or power user | Repeated ad hoc scripts, handoffs to nontechnical teammates. | Portable, composable workflows, SQL/Python integration and headless execution. |
| Small team lead (later) | Inconsistent manual workflows and documentation. | Shared definitions, reviewability and predictable scheduled execution. |

Focus the MVP on the first two personas. Do not try to satisfy enterprise platform requirements before validating analyst demand.

## 6.2 Competitive landscape

The following is a directional comparison of capabilities documented by vendors, not hands-on benchmark results. Existing products already do much of what DataForge proposes. The existence of paid competitors is evidence of a product category, not evidence that DataForge will sell.

| Alternative | Established strengths | DataForge question to investigate |
|---|---|---|
| Alteryx Designer [1] | Visual workflow canvas, configurable tools, results inspection and broad analytics capabilities. | Can DataForge serve smaller, individual workflows with lower adoption friction and excellent interaction quality? |
| KNIME [2] | Visual workflows, extensible platform, free exploration and enterprise automation capabilities. | Can a deliberately focused local tool be easier to learn and maintain for recurring analyst tasks? |
| EasyMorph Desktop [3] | Local visual data automation, inspection, configurable actions and paid editions. | Direct competitor: test workflow usability, transparency, price sensitivity and portability; local-first alone is not differentiation. |
| Microsoft Power Query [4] | Familiar Excel/Power BI integration, transformations and many connectors. | Can an independent graph, headless execution and richer cross-step visibility deliver meaningful additional value? |
| Python/SQL scripts | Flexible, powerful and composable; existing ecosystems. | Can a visual workflow preserve inspectability and make routine tasks faster without constraining experts? |
| Cloud ETL platforms | Managed orchestration, integration and scale. | Can DataForge complement cloud platforms for analyst-scale, local or hybrid workflows without requiring cloud infrastructure? |

Potential differentiators are hypotheses: elegant interaction, clarity of data lineage and execution state, portable definitions, low-friction onboarding, straightforward headless execution, and rigorous financial-data semantics. Test them rather than advertising superiority prematurely.

## 6.3 Validation plan

Use public/synthetic sample workflows. Recruit approximately 10–20 independent analysts over time, with consent. Avoid relying solely on friends' reactions or the owner's preferences. Compare the same tasks in DataForge and participants' current tools. Observe completion time, errors, discoverability, time spent interpreting results and subjective satisfaction. Ask about willingness to pay only after practical use. Track repeated use, support questions and whether users replace an actual recurring task.

Suggested initial scenarios: monthly file reconciliation; cleaning and combining folder exports; grouping transactions and producing a report. Do not import or reproduce confidential employer data, code, schemas or proprietary processes.

# 7. Product scope and functional requirements

**Status: Proposed initial product scope.** The long-term vision should not become an MVP feature list.

## 7.1 Scope tiers

| Milestone | Scope |
|---|---|
| Technical spike | Headless DAG plus sample source, transform, sink; independent UI prototype; no production release. |
| MVP | Single-user local desktop authoring, saved portable workflows, core file-based nodes, preview, validation, explicit execution state, CLI parity for supported operations. |
| Professional v1 candidate | Database source connectors, typed runtime parameters, scheduling integration, advanced reconciliation and optional trusted SQL transformations. |
| Later | Python public API stabilization, additional connectors, custom Python execution, team functionality, cloud execution, public SDK, remote scheduling and collaboration if justified. |

A narrow internal interface is proposed for CLI and GUI integration. Python is a candidate implementation language (§11.1). A stable public API is a separate release decision. Schedule execution through the CLI initially rather than implementing a full scheduler. No distributed execution, multi-tenant service, AI assistant, plugin store, automatic code execution, BI dashboard builder or cloud compute in the MVP.

## 7.2 Core functional requirements

| ID | Proposed requirement | Acceptance evidence |
|---|---|---|
| FR-01 | Create, open, save and duplicate a workflow with a portable, versioned definition. | Save/reopen retains node IDs, connections, configuration and layout; unknown versions handled safely. |
| FR-02 | Add, select, move, connect, disconnect, delete and inspect nodes. | Valid ports connect; invalid and cyclic edges are rejected or clearly diagnosed. |
| FR-03 | Undo/redo authoring changes; indicate unsaved edits. | Editing does not modify source files; saved state is explicit. |
| FR-04 | Configure nodes using focused, schema-aware controls. | Required settings are validated; missing columns receive actionable diagnostics. |
| FR-05 | Read local CSV, XLSX and Parquet datasets. | Representative files load with explicit schema and import options. |
| FR-06 | Transform, combine and aggregate datasets with deterministic documented semantics. | Fixture outputs match expected types, rows and values. |
| FR-07 | Inspect a bounded preview, schema and available row metrics at node boundaries. | Preview is marked sampled/truncated where applicable; no full dataset pushed to UI. |
| FR-08 | Validate graph, configuration and supported data contracts before executing where possible. | Missing inputs and configuration errors identified; runtime-only errors clearly differentiated. |
| FR-09 | Execute a workflow, receive progress/events, request cancellation and inspect results. | Desktop remains responsive; success/failure/cancellation accurately communicated. |
| FR-10 | Write CSV, Parquet and XLSX with explicit destination/overwrite policies. | No silent overwrite or truncation; output verified before success is reported. |
| FR-11 | Run the same supported workflow via CLI, using shared core semantics. | Synthetic fixture produces equivalent logical results from CLI and GUI; meaningful exit status. |
| FR-12 | Support typed workflow parameters and safe substitution in supported nodes. | Required/malformed inputs fail clearly; secrets and arbitrary interpolation not stored by default. |
| FR-13 | Preserve run summaries, warnings and redacted diagnostics within configurable retention. | Run history can be inspected, exported safely and deleted. |
| FR-14 | Provide core actions via keyboard-accessible alternatives and accessible status text. | Representative workflow created and executed without exclusive reliance on pointer drag. |
| FR-15 | Include a guided sample workflow and concise help for each supported node. | New users can complete a realistic task using bundled synthetic data. |

The MVP boundaries for FR-11 and FR-12 remain open under PD-001, including how to divide parameter support between the tiers in §7.1. FR-12 may initially support a narrow parameter set (paths, strings, numbers, dates, booleans); advanced parameter evaluation and scheduler UX are professional-tier candidates.

## 7.3 Proposed initial node catalog

| Category | Nodes | Required configuration / semantic emphasis |
|---|---|---|
| Sources | Read CSV, Read Excel, Read Parquet | Path, header, sheet/dialect as relevant, column types, encoding; explicit parsing errors. |
| Transform | Select/rename columns; Cast types; Filter rows; Derive column; Sort | Ordered columns; strict or explicit coercion policy; typed predicates; bounded expression language. |
| Combine | Join; Union/append | Join kind and keys; cardinality checks; schema matching and duplicate rules. |
| Summarize | Aggregate | Group keys, named functions and aliases; decimal/null semantics. |
| Quality | Validate schema; Check rules/reconcile totals | Expected columns/types, null/unique/range checks, explicit warn/fail action. |
| Outputs | Write CSV, Write Parquet, Write Excel | Destination, overwrite policy, format-specific settings and limits. |

For the first end-to-end slice, implement fewer nodes: CSV input, filter, join, aggregate and CSV output. Expand to the full proposed MVP catalog only after that slice is correct. Database connectivity is important to the vision but need not block the initial file-based slice.

**Advanced nodes (deferred or optional):** pivot/unpivot, window functions, folder ingestion, REST, Oracle/PostgreSQL/SQL Server, SQLite, S3/Azure Blob, database sinks, Python scripts, control flow, reusable subgraphs and scheduling. Prioritize based on user research.

## 7.4 Representative workflow

Synthetic transaction and account data; no employer-derived schemas or processes:

```mermaid
flowchart LR
    A[Read transactions CSV] --> J[Join by account_id]
    B[Read account reference CSV] --> J
    J --> V[Validate join cardinality and amounts]
    V --> F[Filter report period]
    F --> G[Aggregate by region]
    G --> O[Write report CSV]
```

Users can inspect unmatched rows and schema changes, modify a parameter, rerun the workflow, and compare the result to a known fixture. This example differs from §15.2 in validation, filtering and grouping. Before P-02, agree on one reference fixture with independently calculated results. Neither example defines an accepted test fixture.

---

# 8. System architecture and interfaces

**Status:** Approved architectural objectives are modularity, layer separation, interconnectivity and a UI-independent execution engine. The following decomposition is a candidate baseline requiring ADRs and prototypes.

## 8.1 Logical architecture

```mermaid
flowchart TD
    GUI[Desktop GUI] --> APP[Application services and use cases]
    CLI[Command-line client] --> APP
    API[Python client interface] --> APP
    SCH[External scheduler] --> CLI
    APP --> CORE[Workflow domain and graph validation]
    APP --> EXE[Execution coordinator]
    EXE --> CORE
    EXE --> REG[Node registry and execution contracts]
    EXE --> EVENTS[Structured event stream]
    REG --> NODES[Built-in nodes and connectors]
    NODES --> DATA[Data engine / dataset services]
    NODES --> EXT[Files, databases, APIs and cloud]
    EXE --> STORE[Run artifacts and metadata services]
    EVENTS --> GUI
    EVENTS --> CLI
    EVENTS --> API
```

Arrows denote logical interaction, not necessarily separate processes. All clients should use the same validation, parameter resolution, execution semantics and result model. The GUI never executes a node independently of the core just to make the preview convenient.

## 8.2 Responsibilities and boundaries

| Component | Owns | Must not own |
|---|---|---|
| Presentation | Canvas, inspector, preview, commands, visual state. | Transform logic, engine-specific dataframes, credentials persistence. |
| Application services | Load/save use cases, run requests, configuration validation, UI-neutral orchestration interface. | Rendering, low-level data operations. |
| Workflow domain | Node instances, edges, parameters, graph rules, versioned concepts. | GUI classes, database connections, worker threads. |
| Execution coordinator | Plan, state, cancellation, resource policy, error propagation, event emission. | Rendering, specific transformation formulas. |
| Node registry | Node type metadata, versions, factory/dispatch, contract validation. | Arbitrary plugin downloads or automatic execution. |
| Data services | Schema, dataset handles, preview, materialization, engine adapters. | User interface state, licensing decisions. |
| Connectors | Source/sink interaction, connection lifecycle, format-specific behavior. | Graph scheduling, hard-coded credentials. |
| Persistence | Workflow serialization, settings, run metadata, cache lifecycle. | Product UI policy, executing untrusted workflow code. |

Prefer constructor injection or explicit service dependencies where useful; avoid a sprawling generic dependency-injection framework initially. Domain and node contracts should be usable by automated tests without launching the app.

## 8.3 Execution surfaces

These examples are illustrative API designs, not existing commands or final signatures.

```bash
dataforge validate monthly_report.dforge
dataforge run monthly_report.dforge --param report_month=2026-12
```

```python
from dataforge import Workflow

workflow = Workflow.load("monthly_report.dforge")
result = workflow.run(parameters={"report_month": "2026-12"})
```

The CLI should offer consistent exit codes (success, validation failure, runtime failure, cancellation; exact values open), human-readable output and optionally JSON events for automation. Headless runs cannot rely on interactive modal prompts; they require explicit parameter and overwrite policy. An external scheduler invokes the CLI under an appropriately configured user/service account. It must have access to credentials and files; do not assume interactive desktop credentials are available to a scheduled account.

## 8.4 Proposed package boundaries

This is conceptual, not a repo scaffold or a requirement for separate distributions:

```text
src/dataforge/
  domain/           # workflow, graph, types, validation
  application/      # client-neutral use cases
  execution/        # planning, run states, events, cancellation
  nodes/            # built-in node definitions and implementations
  data/             # schema, dataset handles, engine integration
  connectors/       # source/sink adapters and connection profiles
  persistence/      # workflow codec, run metadata, artifacts
  security/         # secret access, trust and redaction
  cli/              # command-line client
  desktop/          # Qt adapter and presentation (if selected)
```

The actual package split should follow evidence and implemented responsibilities. Avoid empty packages or extension layers without a demonstrated need.

# 9. Node framework and data model

## 9.1 Node definition versus instance

A node **type** defines its behavior, metadata, input/output ports, configuration schema and version. A node **instance** is one configured occurrence in a workflow, with a stable ID and optional user label. Execution state belongs to a run, not the persisted instance configuration.

| Concept | Proposed fields |
|---|---|
| Node type | Stable type ID, version, category, display name, help, ports, config specification, capabilities. |
| Node instance | ID, type ID, type version, user label, settings, optional notes. |
| Port | Stable key, direction, accepted logical type, cardinality, required/optional flag. |
| Edge | Source node/port, target node/port, stable ID; no implied execution by screen position. |
| Dataset handle | Logical schema, storage reference or engine-owned handle, lineage/run identity, optional known row count. |
| Node result | Output-port mapping, warnings, metrics, provenance and explicit failure if any. |
| Context | Run ID, parameters, cancellation token, resource limits, event emitter, permitted services. |

Use typed tabular ports initially. Multiple outputs (e.g., valid/rejected records) can fit the model without being implemented for every node. Do not build a general-purpose type system before actual requirements exist.

## 9.2 Conceptual execution contract

```python
# Illustrative pseudocode; not a selected implementation.
class Node:
    def validate(self, config, input_schemas): ...
    def execute(self, inputs, config, context): ...
```

Each built-in node should provide metadata, documented semantics, configuration validation, supported schema inference when possible, execution through a shared context, and test coverage. Separate metadata for generating common configuration controls from custom UI components that need bespoke interaction. Never allow arbitrary Python evaluation merely to render a settings panel.

Node authors should not need to understand canvas positioning, worker transport, or GUI logging. The registry initially contains explicit built-in registrations; third-party plugin loading is deferred.

## 9.3 Semantic correctness

Financial and operational workflows require careful rules, including:

- Missing values versus blank strings; null equality in joins; null handling in aggregates.
- Exact decimal handling for currency where required; explicit conversion, rounding and overflow policies. Never silently convert money to binary float for convenience.
- Distinguish IDs (including leading zeros) from numeric amounts; preserve schema types and document inference.
- Date/time parsing, locale and time zones; explicit reporting-period behavior.
- Join multiplicity: many-to-many joins may multiply rows. Preview expected key uniqueness and warn or fail when configured cardinality is violated.
- Stable output naming and column order; define ordering only where explicitly requested. SQL and some parallel operations do not promise incidental row order.
- Errors and rejected rows: strict by default for unsupported or risky coercion, with documented opt-in alternatives.
- Expression evaluation: typed operations and explicit precedence; do not use Python `eval` on user-entered text.

Example join acceptance fixture: transactions with a duplicate key, reference with an unmatched key, nulls on both sides and leading-zero string IDs. Expected outputs specify row count, keys, data types and null behavior for every supported join kind. Cross joins require explicit intent and a cardinality warning when feasible.

# 10. Workflow execution and observability

## 10.1 Execution model

Start with a directed acyclic graph (DAG) of batch operations. Each edge expresses a data dependency. The first coordinator should favor straightforward sequential topological execution; parallel independent branches are a later optimization requiring thread-safety, resource and determinism evaluation. Python's `graphlib.TopologicalSorter` is a candidate planning primitive [5].

Proposed run lifecycle:

1. Snapshot the workflow definition and resolve typed parameters.
2. Perform graph/configuration validation, including cycle detection and required input ports.
3. Resolve connection references and resource budgets; perform only safe preflight checks.
4. Build a deterministic execution plan and mark nodes queued.
5. Execute ready nodes, validate actual schemas as they become available, publish events and register results.
6. On failure, stop scheduling dependent work; default policy is fail-fast for the MVP. Mark remaining nodes skipped or not run, never successful.
7. On cancellation, stop dispatch, request cooperative interruption and report actual cleanup state.
8. Commit successful outputs according to destination policy, release resources and produce a run summary. Success means all required operations finished and required writes were committed.

A workflow with multiple destinations is not automatically atomic across all of them. Record each committed destination; if a later sink fails, report partial side effects explicitly. Do not promise rollback of external effects that cannot be rolled back.

## 10.2 State model

| State | Meaning |
|---|---|
| Draft/invalid | Definition cannot run until required conditions are resolved. |
| Queued | Validated run/node waiting for resources or dependencies. |
| Running | Local work is executing; where remote status is unknown, label the more precise phase. |
| Waiting | Awaiting an external response or resource; not necessarily stalled. |
| Cancel requested | Request acknowledged; operation may still be running. |
| Cancelled | Execution stopped and known cleanup completed or limitations disclosed. |
| Succeeded | Operation completed with outputs committed where relevant. |
| Failed | Operation did not meet its contract; error and effects recorded. |
| Skipped | Not run because of dependency failure, cancellation or run policy. |
| Stale (preview/result label) | Displayed result belongs to a prior configuration/run or changed inputs; not a current execution state. |

Workflow status, per-node status and result freshness are distinct. A moved node does not necessarily invalidate data; a changed transformation or source configuration does. In the first release, conservative invalidation of run results after semantic edits is preferable to sophisticated unsafe caching.

## 10.3 Structured execution events

**Core requirement direction:** operational transparency must be designed into the engine rather than applied as an interface effect afterward.

Proposed event envelope: event version, run ID, monotonic sequence, UTC timestamp, node ID if relevant, event kind, severity and structured payload. Events never include credentials or full records by default.

| Event kind (illustrative) | Payload example |
|---|---|
| WorkflowStarted | Workflow revision, parameter names, run mode. |
| NodeStarted | Node ID, operation description, phase. |
| NodeProgress | Processed units, optional total, units, phase, timestamp. |
| NodeWaiting | Reason and last reported activity. |
| WarningRaised | Stable code, concise message, relevant metadata. |
| NodeCompleted | Duration, known rows, schema summary, artifact references. |
| NodeFailed | Safe error details, suggested recovery, effect status. |
| CancellationRequested | Run/node, time, support status. |
| WorkflowFinished | Final outcome, duration, committed sinks, warnings and skipped nodes. |

GUI, CLI, Python API and logging consume the same underlying state/events, without requiring event delivery to control execution. Bound queues, coalesce frequent progress updates, preserve terminal events, and handle disconnected subscribers. A summary must remain authoritative even if live events were dropped. Use elapsed monotonic time for durations and wall-clock timestamps for logs.

## 10.4 Honest progress and responsive UI

- Show percentages only when a meaningful denominator exists. “3 of 6 nodes completed” is a count, not 50% of total work or time.
- Show elapsed time, current phase and last progress when the workload is unknown. Distinguish an acknowledged query submission from knowledge of server activity; a remote database may not expose either an ETA or reliable status.
- Present ETA only when grounded in measured data, label it as an estimate, and omit it when unstable.
- Keep UI processing separate from data operations; choose worker thread/process model through experiments. Python GIL, library threading and Qt thread-affinity constraints must be evaluated rather than assumed.
- Cancellation is cooperative when supported. If a driver cannot interrupt, explain waiting and any timeout; a forced worker termination is a controlled last resort with documented side effects.
- On UI close, offer a clear choice about an active run. Do not promise background continuation unless that execution mode actually exists.

Example user message: “Query submitted to Oracle; awaiting response. Elapsed: 2m 34s. The database has not reported completion progress. You can continue using the workspace or request cancellation.”

## 10.5 Inspection, lineage and reproducibility

Node inspector exposes configuration, input/output schemas, bounded previews, row counts when known, warnings, duration and a plain-language explanation. Where a truthful equivalent SQL or expression can be generated, offer it as educational context and identify whether it is an exact executed query or an illustrative equivalent.

Maintain node-level lineage (source and upstream node IDs, run identity, configuration snapshot and result reference). Column-level lineage is a future enhancement; custom scripts and arbitrary SQL may prevent complete inference. Do not imply that sampled previews establish full-data correctness.

Run metadata should capture workflow revision, relevant package/engine versions, parameter values after redaction, and available source fingerprints or query context. External data can change; repeatability is not identical to guaranteed reproducibility. Stable file hashes, snapshots or database snapshot isolation may be added where supported and justified.

## 10.6 Caching and materialization

Candidate strategy: explicit node result handles, bounded previews, temporary columnar artifacts where justified, and conservative reuse within a run. Do not persist every intermediate forever. Retention and eviction must be visible and configurable; users can clear cached data. Cross-run caching is deferred until source freshness, parameter fingerprints, node versions, trust boundaries and invalidation semantics are proven.

A fused lazy execution plan may improve performance but obscure physical intermediate results. Evaluate explicit inspection boundaries and whether preview or materialization triggers extra work. Transparency must not force unnecessary full-data scans or copies. Clearly distinguish preview-only computation from committed execution.

# 11. Data processing, persistence and interoperability

## 11.1 Technology candidates

The guiding principle is to choose the smallest coherent stack that satisfies the measured needs. The following choices are candidates, not approved dependencies. Do not implement multiple production engines simply because they are available.

| Area | Leading candidate(s) | Alternatives / evidence required |
|---|---|---|
| Core language | Python | Select a supported version based on library, packaging and security compatibility. C# is an alternative for the desktop, but would add integration work if core remains Python. |
| GUI | PySide6, Qt Quick, QML [6] | Qt Widgets / QGraphicsView; React + TypeScript + React Flow + Tauri [7–8]. Compare canvas, tables, accessibility, packaging, licensing and maintainability. |
| Transformation engine | Polars [9] or DuckDB [10] | Evaluate both with the same fixtures; choose one primary engine initially if it meets the requirements. pandas is a useful reference or fallback candidate for specific adapters, not automatically another production engine. |
| Columnar interchange | Apache Arrow [11] | Evaluate data type fidelity, copies, conversion cost and whether a common boundary is needed at all in the first slice. |
| Durable tabular artifacts | Parquet | Test schema/decimal interoperability, compression, row-group behavior and cleanup. |
| Excel I/O | Appropriate maintained XLSX reader/writer | Compare openpyxl, fastexcel/calamine and XlsxWriter where relevant; verify formulas, date handling, performance and licensing. |
| Database connectors | Native maintained drivers, optionally SQLAlchemy where useful | Evaluate python-oracledb and a second database adapter; no generic abstraction until at least two real connectors validate it. |
| Workflow serialization | Versioned JSON | Compare JSON Schema and typed model validation; no executable serialization. |
| Local metadata | SQLite or simple files | Choose based on actual requirements for run history, transactional updates and queries. |
| Credentials | OS credential store through an appropriate adapter | Test Windows Credential Manager integration, headless access and unavailable-store behavior. |
| CLI | Standard-library argparse or a small CLI library | Favor a simple stable interface; structured output and meaningful exit status. |
| Testing | pytest, selected property and GUI test tools | Add dependencies when their value is clear. |
| Packaging | Qt/Python deployment tooling, PyInstaller or Nuitka | Compare reproducibility, signing, installer experience, updates, licenses and antivirus behavior. |

### UI decision

Qt Quick/QML with PySide6 is the current leading hypothesis because it offers a customizable animated interface and a direct Python bridge [6]. It is not yet approved. Qt Widgets provides a mature desktop and model/view ecosystem; React Flow supplies useful graph interactions out of the box [7], while Tauri can package external binaries [8] but would require a deliberate boundary to a Python runtime. Consider integration burden, not only visual appearance. Test real data models and node interactions under load; do not decide from a static screenshot.

### Data engine decision

Polars provides a lazy execution model and streaming support for compatible workloads [9]. DuckDB provides an embedded SQL-oriented engine and supports spilling for many larger-than-memory workloads, with limitations [10]. Arrow offers columnar interoperability [11]. None of these capabilities guarantees that every operation will stream, spill or avoid copies. Verify financial decimals, null semantics, schema, cancellation, joins, row-order guarantees, Python overhead and resource use in actual workflows. A primary engine should not leak through the public workflow schema or GUI models, but unnecessary generic multi-engine abstraction is also an anti-pattern.

## 11.2 Data ingestion and exports

Initial connectors handle local CSV, XLSX and Parquet. Each connector declares supported options and limitations. Treat source inference as a suggestion, not an unquestionable truth; offer a schema override. Distinguish full reads from samples, and show the detected file path, sheet, delimiter or query in the inspector.

Excel has a worksheet limit of 1,048,576 rows and 16,384 columns [12], including any header row. Preflight output size when known; otherwise detect overflow while writing and abort safely. Offer CSV or Parquet alternatives or explicitly requested split-sheet export in a later release. Do not silently truncate. Define whether XLSX readers use cached formula values and whether formula evaluation is unsupported. Treat untrusted formula-like strings on export as text by default or offer a clearly warned, explicit policy; test CSV formula-injection handling for spreadsheet consumers.

Database connectors should support parameter binding, connection testing, timeouts, bounded fetches and secure credential references; use least-privilege accounts. SQL dialect support and query cancellation vary by connector and must be communicated. Database writes are later scope, with explicit transaction and destination policies.

Longer-term connectivity candidates include Oracle, PostgreSQL, SQL Server, MySQL, SQLite, Snowflake, Databricks, S3, Azure Blob Storage and REST APIs. Prioritize connectors based on actual tasks, distribution constraints, licensing and safe authentication, not the size of a marketing list. Power BI and Excel can consume standard DataForge outputs without a dedicated integration; investigate direct integration only if users demonstrate a need.

## 11.3 Workflow format

Candidate: UTF-8 JSON stored with a `.dforge` extension, human-readable and documented. Separate semantic workflow data from editor metadata so cosmetic changes do not alter execution behavior. Include a format version and stable node type versions. Never persist passwords, access tokens or arbitrary executable objects.

```json
{
  "format_version": 1,
  "workflow_id": "example-monthly-report",
  "name": "Monthly report",
  "parameters": {
    "minimum_amount": {"type": "decimal", "default": "100.00"}
  },
  "nodes": [
    {"id": "source-1", "type": "source.csv", "type_version": 1,
     "config": {"path": "./sample/transactions.csv"}},
    {"id": "filter-1", "type": "transform.filter", "type_version": 1,
     "config": {"column": "amount", "operator": ">=", "parameter": "minimum_amount"}}
  ],
  "edges": [
    {"from": {"node": "source-1", "port": "table"},
     "to": {"node": "filter-1", "port": "input"}}
  ],
  "editor": {
    "positions": {"source-1": [40, 60], "filter-1": [300, 60]}
  }
}
```

This is an illustration of the logical model, not a finalized schema. Resolve relative paths against an explicit workflow base directory; handle platform differences and unavailable paths clearly. Support safe, validated migrations with backups. For unsupported newer versions or missing node types, report the issue and preserve the original file; do not silently delete unknown information. If a read-only recovery mode is added, keep unrecognized content intact. Preserve user edits with atomic save where the filesystem supports it. Separate environment-specific connection profiles and secret references from the portable definition.

## 11.4 Output and artifact policy

Default source operations are read-only. Explicit sink nodes may modify destinations; preview must not perform writes. Use staged local output files and atomic replacement where supported, including overwrite confirmation or explicit CLI policies. Handle locked files, disk-full conditions and cleanup failures. Do not claim atomic behavior on storage that cannot provide it. Output locations, temporary files and retention are visible to the user. Avoid treating all network shares as equivalent to local storage.

Run history should record metadata without retaining full data by default. If intermediate artifacts are retained, identify their location, size, sensitivity and expiration; offer deletion. For file exports, preserve column types as far as the format allows and explain known losses (e.g., CSV is not a typed storage format).

---

# 12. DataForge Design System

**Canonical specialized specification:** [Design System](DESIGN_SYSTEM.md). It owns visual language, component patterns, workspace design, canvas behavior, motion, status presentation, accessibility and design verification. The [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md) owns the foundational design philosophy and exact Interaction Craftsmanship statement. Detailed standards and exact visual choices remain proposals or open decisions as recorded in those documents.

The product and engineering plan retains the following cross-cutting design dependencies:

- Provide a central graph canvas, contextual configuration, a node library and bounded data inspection, with adaptable layouts; exact geometry and tokens remain open (Design System §§3–8).
- Keep node configuration explicit, schema-aware where feasible, and separate from execution and inspection. Do not perform expensive remote requests merely on selection (Design System §11).
- Derive execution feedback from actual engine events; distinguish unknown progress, cancellation, stale results and genuine successful output effects. Motion must not invent work or delay completion (Design System §§9–10; Blueprint §10).
- Use a paged or virtualized bounded preview model rather than sending an entire dataset to the graphical layer. Keep sample, schema and freshness semantics visible (Design System §12).
- Provide plain-language, actionable errors, optional technical detail and copyable redacted diagnostics; sharing requires separate user consent (Design System §13; Blueprint §13).
- Evaluate accessibility, reduced motion, high-DPI rendering, keyboard interaction and assistive technology behavior on the intended platform. WCAG 2.2 is informative where applicable, not a claim of desktop certification (Design System §14).
- Review experiential quality as well as functionality. Numerical performance targets remain provisional; see Blueprint §14.3 and Design System §16.

The previous detailed Chapter 12 is consolidated into the standalone Design System. Review visual standards there instead of editing this overview as an independent specification.

---

# 13. Security, privacy and reliability

DataForge processes potentially sensitive material. Local-first reduces some exposure but does not make software automatically secure or compliant with organizational policies. The threat model includes malicious workflow files, malicious or malformed inputs, dependency compromise, credential exposure, unauthorized database actions, unintended file writes, and disclosure through logs or caches.

## 13.1 Security requirements

| ID | Proposed requirement | Acceptance evidence |
|---|---|---|
| SEC-01 | No mandatory cloud account or data upload for local workflows. | Network-disabled test of local workflow; document any optional network actions. |
| SEC-02 | Secret references, not secrets, in workflow definitions and normal logs. | Redaction tests; inspect exported files and diagnostics. |
| SEC-03 | Opening a workflow never automatically executes it. | Malicious/untrusted fixture cannot trigger SQL, scripts, file writes or outbound requests by opening it. |
| SEC-04 | Validate schemas, paths, connector settings and versions before use. | Malformed/oversized files fail safely; explicit destination consent. |
| SEC-05 | Bind supported SQL parameters, use least privilege and explicit connection permissions. | Injection test fixtures; no automatic escalation. |
| SEC-06 | Manage temporary data and logs with appropriate access and retention. | User can locate/delete caches; cleanup failure is reported; sensitive contents not logged by default. |
| SEC-07 | Trusted dependencies and release artifacts. | Dependency inventory, licenses, vulnerability review and signed production distribution when feasible. |
| SEC-08 | Custom code and plugins treated as executable code, not harmless data. | Deferred until explicit trust model, isolation strategy and user warnings are designed and tested. |

Do not claim that an isolated subprocess is a complete sandbox. A future Python node must be restricted to explicitly trusted workflows or a proven isolation model. SQL is executable too; prohibit destructive commands in read-oriented connectors where practical, but do not rely on SQL parsing alone as a security boundary. Database permissions remain essential. Preview and connection tests may make network requests only when authorized by the user.

## 13.2 Reliability and recovery

Use atomic workflow saves and staged exports where supported; preserve prior files on failure. Handle application crashes, locked destinations, disk exhaustion, memory exhaustion, connection loss and missing files with explicit states. Do not silently retry side-effecting actions; retries must be safe and bounded. The MVP should rerun from the beginning rather than promise arbitrary checkpoint recovery. Add checkpoint/resume only when result validity, side effects and invalidation are understood.

Document known limits and unsupported formats. Offer clear recovery actions and retain sufficient diagnostic metadata to explain failures. If running a scheduled workflow, a nonzero exit status must be detectable by the scheduler, and logs must avoid secret exposure. Keep application update and workflow migration reversible or recoverable wherever feasible.

## 13.3 Independent development and legal boundaries

Develop on personal equipment and independently owned accounts, using original code and public or synthetic data. Do not copy employer applications, proprietary schemas, procedures, credentials, business logic or confidential information into DataForge, even as sample data or AI prompts. Review applicable outside-business, conflict-of-interest, confidentiality and intellectual-property policies before commercialization. This blueprint is not a legal determination of ownership or compliance.

Review dependency licensing before choosing a stack. Qt for Python has open-source (LGPLv3/GPLv3) and commercial distributions; exact module and distribution obligations need review [13]. Proprietary commercial distribution may be feasible under compliant LGPL terms or appropriate commercial licensing, but cannot be assumed for every module or packaging method. Maintain third-party notices and a software bill of materials. Review trademark/name availability for DataForge before branding or commercial launch. No claim of trademark clearance is made.

# 14. Engineering standards, testing and performance

## 14.1 Development conventions (proposed)

The owner chose a public repository on 2026-12-31. Review changes for public disclosure before any authorized push. Document supported Python/OS versions, dependency installation and reproducible builds once selected. Keep application, tests and documentation versioned. Adopt a formatter, linting, type-checking strategy and clear naming conventions proportionate to project size. Avoid global mutable state, unrelated changes, catch-all exceptions that conceal problems, premature abstractions and undocumented external side effects. Prefer typed boundaries, clear error types, meaningful comments for non-obvious reasoning, and small functions with explicit contracts. Apply additional typing rigor at interfaces rather than perform annotation for its own sake.

Every change should have a purpose, reviewable scope and tests appropriate to its risk. Code review covers correctness, boundaries, security, maintainability, performance and user experience. A feature's definition of done includes documentation, relevant accessibility and failure behavior, and verification against acceptance criteria. Avoid giant AI-generated changes that the owner cannot reasonably understand.

## 14.2 Testing strategy

| Layer | Tests |
|---|---|
| Domain | Graph constraints, cycles, required ports, parameter resolution, stable IDs, workflow migrations. |
| Nodes | Golden fixtures for joins, filters, decimal aggregation, missing values, casts, schema, ordering and invalid configuration. |
| Engine | Dependency order, event ordering, terminal outcomes, branch failure, cancellation, cleanup, output side effects. |
| Connectors | Local file dialects/types; real database integration against controlled disposable test instances; timeout and disconnect cases. |
| Persistence | Save/reopen, round trips, malformed documents, compatibility and interrupted writes. |
| Interfaces | GUI/CLI logical result parity, exit status, accessible commands, event delivery and redaction. |
| UI | Canvas gestures, valid/invalid ports, undo/redo, zoom/pan, focus, run state, previews and reduced motion. |
| End-to-end | Synthetic workflow with expected report, invalid input, cancellation, destination failure and recovery. |
| Release | Clean machine install, launch, update/uninstall, offline workflow, signature and dependency/license inventory. |

Use deterministic fixtures and property-based tests when valuable; do not rely solely on tests that reproduce the implementation's own logic. Compare key operations against independently calculated expected results. Test large datasets with generated data rather than commit huge files. Do not fabricate passing tests or benchmark numbers in documentation.

## 14.3 Provisional nonfunctional targets

These are proposed test objectives, not promises. Final values depend on a reference machine, measured prototypes and user research. Establish a benchmark machine and repeatable fixture generator first (candidate: Windows 11 x64, 16 GB RAM, SSD, recorded CPU/GPU). Record versions, dataset width/types, machine, warm/cold conditions and peak memory; report medians and tail latency across repeated trials. Distinguish desktop responsiveness from computation throughput.

| ID | Metric | Initial investigation target |
|---|---|---|
| NFR-01 | UI frame time / latency | Aim for 60 fps under typical canvas navigation on reference hardware; investigate p95 frame times and visible jank, including while a worker executes. |
| NFR-02 | Canvas scale | Prototype 25, 100 and 500 nodes with representative edges; define supported limits from evidence, not all targets as release promises. |
| NFR-03 | Feedback latency | Acknowledge a run/cancel request or command promptly (investigate under 200 ms in normal conditions); cancellation completion remains backend dependent. |
| NFR-04 | Data preview | Initial bounded preview, candidate 100–1,000 rows; fast scrolling and paging without loading full datasets in the interface. |
| NFR-05 | Processing scale | Benchmark 100k, 1M and 5M rows at varied widths, joins and aggregations; test a workload exceeding memory if engine supports it. |
| NFR-06 | Resource control | No uncontrolled growth from repeated runs/previews; defined memory/disk budgets or documented engine limitations, controlled errors. |
| NFR-07 | Correctness | All supported semantic fixtures pass; zero silent corruption or truncation in the tested scenarios. |
| NFR-08 | Recovery | Failed output does not overwrite prior good local file where atomic replacement is supported; errors preserve recoverable user edits. |
| NFR-09 | Accessibility | Core actions keyboard accessible, non-color status, scalable type and reduced motion verified. |
| NFR-10 | Portability | Workflow saved/reopened and executed by headless interface with equivalent results under documented conditions. |

Performance tests must include competing UI and computation activity. Measure startup, graph interaction, read/join/aggregate/write throughput, peak resident memory, disk use, preview overhead and cancellation behavior. Optimize based on profiles; keep a regression baseline in CI or scheduled local benchmarks once stable.

---

# 15. Development roadmap and technical evaluations

**Status: Proposed phased roadmap, not calendar deadlines.** Move between phases when exit criteria are met. Preserve excitement and learning while maintaining a small working vertical slice early. No production code has been authorized by this blueprint.

| Phase | Work | Exit gate |
|---|---|---|
| 0 — Blueprint | Review this draft, formalize priorities, distinguish approvals and open questions. | Apply the Phase 0 exit criteria in §18.3. |
| 1 — Evaluation and spikes | Compare UI stacks, data engines, node/data contracts, worker model and packaging feasibility. | Evidence documented; foundational ADRs accepted or remaining risks explicitly acknowledged. |
| 2 — Headless vertical slice | Graph model, registry, CSV source, representative transformations, sink, events, tests, CLI and workflow format. | Known synthetic workflow executes correctly; failure and cancellation states tested; no GUI dependency. |
| 3 — Interactive vertical slice | Canvas, inspector, save/open, shared run service, preview, keyboard paths and operational feedback. | Same workflow runs in GUI and CLI; no duplicate transformation logic; representative interaction performance verified. |
| 4 — MVP completeness | Add justified file nodes, parameters, validation, robust exports, recovery, docs and distribution prototype. | Feature and nonfunctional gates met for supported scope; installer and offline path tested. |
| 5 — Independent alpha/beta | Analyst usability tests, issue triage, pricing research, reliability fixes and support workflow. | Repeated real use observed; quality and support burden reviewed. |
| 6 — Commercial release candidate | License/brand review, signing/distribution, payment delivery, clear terms, support and maintenance policy. | Release checklist met, legal/operational risks reviewed, owner decides whether to launch. |
| 7 — Evidence-led expansion | Database adapters, scheduling, professional features and new integrations. | Each addition justified by observed demand and architectural alignment. |

Some evidence gathering can occur in parallel. Do not build a complete execution engine before testing critical UI/data boundaries. Conversely, do not build an elaborate canvas that lacks a viable headless execution model. Keep prototypes disposable unless their code is reviewed and explicitly promoted. Use independently generated test datasets and personal equipment.

## 15.1 First technical experiments

| Spike | Experiment | Decision evidence |
|---|---|---|
| P-01 UI comparison | Same small graph and inspector in Qt Quick/QML and strongest practical alternative (React Flow/Tauri or Qt Widgets); include 25/100/500-node cases and scrolling table. | Frame time, interaction feel, accessibility, maintainability, Python bridge, packaging and license fit. |
| P-02 Engine comparison | Same CSV/Parquet filter, join, aggregate and export workloads in Polars and DuckDB. | Correct types and results, speed, peak memory, spill behavior, error/cancel support and inspection overhead. |
| P-03 Dataset boundaries | Compare native-engine references, Arrow exchange and temporary Parquet materialization for selected boundaries. | Copies, memory, decimal/schema fidelity, preview cost, branching and cleanup. |
| P-04 Execution model | Small sequential DAG, structured events, deliberately slow operation, failure and cancel request. Compare thread/process options only as needed. | Responsiveness, reliable terminal events, cancellation honesty, resource cleanup and complexity. |
| P-05 Workflow persistence | Versioned JSON round trip, parameters, invalid graph, newer format and missing node type. | Portability, migration behavior, error messages and deterministic semantics. |
| P-06 Distribution | Build and install a small application on a clean Windows environment, including required runtime, dependency notices and offline run. | Startup/install burden, size, signing path, license obligations and user experience. |
| P-07 User workflow research | Prototype or observe file reconciliation and monthly-report workflow with independent analysts. | First-use friction, perceived clarity, actual repeat-use need and willingness to pay. |

For each spike, define the acceptance criteria before running it, preserve raw measurements and write a concise conclusion. Do not let a polished demo outweigh correctness or long-term integration cost. Not every spike needs to be a production-quality application.

## 15.2 First end-to-end milestone

Build a synthetic reconciliation workflow that reads two local CSV files, joins on an account identifier, filters amounts, aggregates by category, and produces a CSV report. It must demonstrate a portable workflow definition, graph validation, structured execution events, accurate run results and GUI/CLI parity once the desktop slice is ready. This milestone is intentionally small enough to understand from end to end.

# 16. Commercialization, distribution and support

## 16.1 Commercial objectives

The owner's dual objective is career development and potential independent income. The project remains worthwhile if revenue is zero; commercial viability requires separate evidence. Do not confuse technical excellence, competitor pricing or a large potential audience with paying demand.

Start with a local downloadable product as the leading business model hypothesis. It limits mandatory hosting and operational complexity relative to a hosted service, but still requires maintenance, updates, documentation, security fixes, customer acquisition and support. A one-person software business is not automatically passive income.

## 16.2 Monetization hypotheses

| Model | Rationale | Risk / validation |
|---|---|---|
| Free core / paid professional edition | Low-friction discovery; monetize useful advanced automation and integrations. | Free tier must be genuinely useful; test willingness to upgrade and support cost. |
| Annual professional license | Predictable recurring revenue and maintenance funding. | Renewal value must be real; test preferences for subscription versus perpetual purchase. |
| Perpetual license + optional upgrades | Aligns with local-first ownership; straightforward purchase. | Less predictable revenue; define update and support periods clearly. |
| Team edition (later) | Collaboration, shared settings, audit and scheduling may be valuable. | Introduces significant operational/security burden; defer until demand is demonstrated. |

Earlier discussion suggested $149/year as one possible professional price. Treat it as an untested hypothesis, not approved pricing. Test ranges and packaging with users, compare alternatives, and assess payment/platform fees, code-signing, license costs, refunds, taxes and support time. A gross-revenue illustration of 500 licenses at $149/year equals $74,500/year before costs and taxes; neither the price nor customer count is a forecast. Maintain access to user-owned workflow definitions and standard exports even if licensing restrictions apply to advanced execution.

## 16.3 Distribution and support

Public repository visibility leaves the project license, branding and distribution model open. For a future release, evaluate code-signed installers, dependency notices, update verification, rollback/migration, payment delivery, offline activation policies and nonintrusive licensing. Prefer clear documentation, worked examples, searchable help and redacted diagnostic export to reduce repetitive support. Set support scope and update expectations honestly; avoid promising enterprise SLAs as a solo developer.

Research channels for finding real analysts: relevant communities, independent professional networks, targeted content and demonstrations, user referrals and sample workflows. Respect community rules and privacy. Never use employer resources or customer lists to promote DataForge without permission. Avoid investing heavily in marketing before a usable product demonstrates value.

## 16.4 Career and learning outcomes

Keep architecture decisions, prototypes, benchmarks and tests as evidence of data engineering, application architecture, systems thinking and product design. Maintain a private development journal and optionally publish independently owned, nonconfidential case studies. The owner should understand foundational interfaces and be able to explain why the architecture exists. Do not expose sensitive or proprietary source code merely to build a portfolio.

---

# 17. Documentation, Codex handoff and decision register

## 17.1 Documentation as source of truth

The planning drafts and [agent instructions](../AGENTS.md) are in version control. The read-only onboarding review is complete. See [Project Status](PROJECT_STATUS.md) for phase evidence and outstanding work.

Use the [repository documentation index](../README.md). The [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md) governs foundational principles, [Decision-Making Process](DECISION_MAKING_PROCESS.md) governs evaluation and approval, this Blueprint governs product and technical planning, and the [Design System](DESIGN_SYSTEM.md), accepted ADRs and future specifications govern their respective details. [Project Status](PROJECT_STATUS.md) owns the current work queue and open-decision snapshot. AI conversation memory is not the authoritative store of project decisions.

## 17.2 AI-assisted development governance

The owner retains final product and architecture authority. ChatGPT can support design and analysis; Codex can help research, prototype, implement, test and review. Agents should follow the approved philosophical framework and decision methodology, respect scope, distinguish proposals from decisions, and not make significant changes without review. Require evidence for claims of performance and correctness. Request small, reviewable changes, tests and explanations of significant choices. Keep the core GUI-independent and never incorporate employer material.

## 17.3 Approved decisions carried forward

See the canonical approval register in [Philosophical Framework §8](PHILOSOPHICAL_FRAMEWORK.md) for F-001–F-010 and the approved documentation hierarchy. The detailed governance approval register is in [Decision-Making Process §13](DECISION_MAKING_PROCESS.md); the design approval register is in [Design System §18](DESIGN_SYSTEM.md). Positive draft reviews do not automatically accept all proposals.

## 17.4 Open architecture and product decisions

The [Project Status §5](PROJECT_STATUS.md) is the canonical live register for the provisional ADR-0001–ADR-0010 and PD-001–PD-003 references, including current candidates and required evidence. The experiment definitions P-01–P-07 remain in Blueprint §15.1. No tracking identifier implies an accepted ADR. Check the repository before allocating an identifier.

---

# 18. References and review checklist

## 18.1 Preliminary research references

Reviewed during preparation of this draft on December 31, 2026. These are vendor/official documentation references, useful for initial capability and limitation checks. They are not hands-on tests, license opinions or exhaustive market research. Reverify versions and terms when a decision is made.

1. Alteryx, [Get Started with Designer](https://help.alteryx.com/current/en/designer/get-started/get-started-with-alteryx-designer.html) and [Alteryx Designer](https://www.alteryx.com/platform/analytics-workspace/desktop-workspace).
2. KNIME, [Platform](https://www.knime.com/platform) and [Pricing](https://www.knime.com/pricing).
3. EasyMorph, [Desktop](https://easymorph.com/desktop).
4. Microsoft, [What is Power Query?](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query).
5. Python documentation, [graphlib](https://docs.python.org/3/library/graphlib.html).
6. Qt for Python, [Qt Quick](https://doc.qt.io/qtforpython-6/PySide6/QtQuick/index.html) and [User Interfaces](https://doc.qt.io/qtforpython-6/overviews/qtdoc-topics-ui.html).
7. React Flow, [Node-Based UIs in React](https://reactflow.dev/) and [Custom Nodes](https://reactflow.dev/learn/customization/custom-nodes).
8. Tauri, [Embedding External Binaries](https://v2.tauri.app/develop/sidecar/).
9. Polars, [Query execution](https://docs.pola.rs/user-guide/lazy/execution/), [Streaming](https://docs.pola.rs/user-guide/concepts/streaming/) and [Sources and sinks](https://docs.pola.rs/user-guide/lazy/sources_sinks/).
10. DuckDB, [Tuning Workloads](https://duckdb.org/docs/current/guides/performance/how_to_tune_workloads) and [Memory Management](https://www.duckdb.org/2024/07/09/memory-management).
11. Apache Arrow, [Python documentation](https://arrow.apache.org/docs/python/).
12. Microsoft, [Excel specifications and limits](https://support.microsoft.com/en-us/excel/excel-specifications-and-limits?re=true).
13. Qt for Python, [Commercial Use](https://doc.qt.io/qtforpython-6/commercial/index.html) and [Qt Licensing](https://doc.qt.io/qt-6/licensing.html).

## 18.2 Owner review checklist

- [ ] Approve or revise the proposed formal statements for each pillar; preserve the approved mission, framework and Interaction Craftsmanship wording.
- [ ] Review the initial target audience, MVP boundaries and proposed node catalog.
- [ ] Review the architecture objectives and proposed layer boundaries without prematurely selecting frameworks.
- [ ] Confirm whether CLI parity and typed parameters belong in the first usable MVP.
- [ ] Review execution transparency, data semantics, failure policy and resource limitations.
- [ ] Review the Design System objectives and proposed interaction quality criteria; defer final aesthetics until prototypes.
- [ ] Review security, independent development, licensing and commercial assumptions.
- [ ] Prioritize the initial research spikes and agree what evidence is sufficient for each major decision.
- [x] Record the planning baseline decision and unresolved items under §18.3.

## 18.3 Completion criteria for the blueprint phase

Phase 0 requires explicit owner acceptance of the planning baseline **and** tracking of unresolved items with owners and next actions. The canonical documents must be integrated and version-controlled, repository state reviewed, agent instructions adopted, onboarding completed and the first investigation scoped and approved.

On 2026-12-31 Jim Rudolph accepted the analyst-focused, file-first evaluation scope, the engineering and design objectives and this exit rule. He adopted the [agent instructions](../AGENTS.md) and approved the [P-01 scope](research/P-01.md) for Phase 1. See [Project Status](PROJECT_STATUS.md) for the evidence and open register. This approval leaves the proposed detailed standards, MVP commitments, technology choices and production work open.

---

**DataForge**  
Beautiful at rest. Elegant in motion. Satisfying in execution.

### Integration history

- 0.1.1 (2026-12-31): Consolidated repeated philosophical, governance and design content into references to canonical documents; retained technical requirements and identifiers. Original v0.1.0 remains the historical planning draft. No new approvals.
- 0.1.2 (2026-12-31) Recorded owner acceptance for evaluation, clarified open questions and reconciled Phase 0 exit criteria.
