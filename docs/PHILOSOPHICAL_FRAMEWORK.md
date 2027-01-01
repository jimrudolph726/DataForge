# DataForge Philosophical Framework

**Version:** 0.1.2\
**Date:** December 31, 2026  
**Owner:** Jim Rudolph  
**Status:** Review draft incorporating approved foundations  
**Canonical location:** `docs/PHILOSOPHICAL_FRAMEWORK.md`  
**Authority:** Foundational principles and philosophical identity

> Give people the power of data engineering without its traditional complexity.

---

## 0. Purpose, authority and status

DataForge is intended to be more than a collection of useful data tools. It is a deliberately crafted environment in which people can construct, understand and repeat sophisticated data workflows without surrendering control of their work or being burdened by unnecessary complexity.

This framework defines the enduring identity of DataForge. It provides the standard against which product requirements, architecture, source code, interfaces, commercial choices and future changes should be evaluated. It is intended to outlive individual libraries, programming languages, visual styles and implementation strategies.

The framework is not a technical specification, a release commitment or a list of features to build immediately. Its purpose is to guide decisions, not to replace evidence or engineering judgment.

### 0.1 Approval conventions

| Status | Meaning |
| --- | --- |
| **Approved** | Explicitly accepted by the product owner as a foundational decision. |
| **Approved direction** | An agreed objective or principle; its implementation remains open. |
| **Endorsed** | A guiding expression or wording positively accepted in discussion; not an additional pillar or technical requirement. |
| **Proposed** | Draft formalization or interpretation awaiting review; not an independently approved obligation. |

The mission, ten pillar names and order, philosophical hierarchy, three dimensions, decision-making methodology and Interaction Craftsmanship statement are approved. The transparency statement preserves previously endorsed wording. The remaining nine pillar statements are carried forward from the first blueprint draft and remain proposed. Rationale, implementation implications, anti-patterns, acceptance examples and additional explanatory text in this document are proposed unless specifically identified otherwise. The owner’s positive initial review of the blueprint is not blanket approval of every detailed requirement.

### 0.2 Relationship to the documentation hierarchy

The owner has approved the following hierarchy. Each document has a distinct area of authority; downstream documents interpret the foundation rather than silently redefine it.

| Document | Responsibility |
| --- | --- |
| `PHILOSOPHICAL_FRAMEWORK.md` (this document) | Mission, pillars, philosophical dimensions and enduring guiding principles. |
| [DECISION_MAKING_PROCESS.md](DECISION_MAKING_PROCESS.md) | Evaluation, approval, evidence, decision records and reconsideration. |
| [PRODUCT_AND_TECHNICAL_BLUEPRINT.md](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) | Comprehensive product plan, requirements, system boundaries, technical evaluation and roadmap. |
| [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md) | Visual language, interaction standards, motion and accessibility specifications. |
| `adr/` and future specialized specifications | Accepted architectural decisions and detailed domain requirements within their scopes. |
| Root `AGENTS.md` | Concise instructions for coding agents, pointing to the relevant authoritative documents. |

The table describes canonical repository locations. The [Product and Technical Blueprint](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) summarizes and references this framework; [Decision-Making Process](DECISION_MAKING_PROCESS.md) governs evaluation and approval, and [Design System](DESIGN_SYSTEM.md) specializes visual and interaction guidance. [Project Status](PROJECT_STATUS.md) tracks current work; it is not an approval authority. See the [root agent instructions](../AGENTS.md).

If documents conflict, identify the conflict, distinguish approved decisions from proposals, and resolve it through the approved decision-making process. No lower-level specification, ADR or agent instruction may silently override the mission or foundational principles. A proposal does not become binding merely because it appears in a document or implementation.

### Contents

1. Mission
2. Philosophical hierarchy
3. The Ten Pillars
4. The Three Philosophical Dimensions
5. Guiding expressions and Interaction Craftsmanship
6. Applying the framework to decisions
7. Stewardship, stability and change
8. Approval register and review checklist

---

## 1. Mission

**Status: Approved — F-001.**

> **Give people the power of data engineering without its traditional complexity.**

The mission defines why DataForge exists, not how it must be implemented. It is an enduring commitment to making data engineering approachable without removing the capabilities that make it powerful.

DataForge is intended to empower the analyst who wants to automate repetitive work, the beginner who wants to understand data transformations, and the experienced practitioner who wants to compose sophisticated workflows. The product should reduce avoidable complexity while making unavoidable complexity understandable and manageable.

The mission does not imply that every data engineering problem can be solved without expertise. Correctness, security, resource constraints and the semantics of the underlying data remain important. DataForge should help users navigate these realities rather than conceal them.

### 1.1 What success means (proposed interpretation)

A successful DataForge workflow is not merely one that runs. Its author can understand its intent, inspect its behavior, trust its results, repeat it and make appropriate changes. The software makes these activities easier rather than introducing a second problem that must be solved before the original work can begin.

DataForge should be a professional instrument that users enjoy working with and can grow into over time. Commercial success is a valuable objective, but short-term revenue or feature count should not substitute for the quality of the product or the trust of its users.

---

## 2. Philosophical hierarchy

**Status: Approved — F-002, F-003.**

The mission gives us direction. The pillars give us principles. The three philosophies give us guidance. The blueprint gives us a plan.

```mermaid
flowchart TD
    M[Mission: our purpose] --> P[Ten Pillars: our fundamental beliefs]
    P --> PR[Product philosophy: what we build]
    P --> EN[Engineering philosophy: how we build it]
    P --> DE[Design philosophy: how it looks and feels]
    PR --> R[Product requirements and user workflows]
    EN --> A[Architecture, standards, ADRs and testing]
    DE --> D[Design system and interaction patterns]
    R --> DF[DataForge]
    A --> DF
    D --> DF
```

The ten pillars sit above all three dimensions. Each pillar has implications for what DataForge does, how its systems are constructed, and how users experience those systems. None belongs exclusively to one dimension, and their numbering is not a priority ranking.

| Level | Purpose | Expected stability |
| --- | --- | --- |
| Mission | Why DataForge exists | Enduring |
| Ten pillars | Fundamental beliefs | Foundational and relatively permanent |
| Three philosophies | Translation into product, engineering and design guidance | Deliberately evolving |
| Specifications and implementations | Concrete realizations of the philosophy | Continuously evolving with evidence and needs |

---

## 3. The Ten Pillars

**Status:** The names, order and cross-dimensional application are approved. Individual statement statuses appear below. Each pillar follows a common structure: formal statement, rationale, implications across all three dimensions, anti-patterns and illustrative acceptance evidence. The examples are intentionally non-exhaustive and are not approved release gates or promises of particular features. The blueprint and specialized specifications will establish measurable requirements at the appropriate stage.

### Pillar 1 — Simplicity

**Formal statement — Proposed:** DataForge shall make useful data engineering operations understandable and achievable with the minimum necessary cognitive and operational complexity. Sophisticated capabilities shall be composed from clear, coherent building blocks rather than imposed on every user.

**Rationale:** A powerful tool is valuable only if people can use it effectively. Simplicity is not the removal of capability; it is the removal of avoidable friction.

- **Product:** Common operations have clear defaults, focused configuration and useful templates. Advanced settings are available when needed.
- **Engineering:** Prefer direct solutions, explicit behavior and small interfaces over speculative abstraction.
- **Design:** Prioritize the canvas, contextual controls, readable labels and progressive disclosure.
- **Anti-patterns:** Mandatory setup wizards for simple tasks; a node that attempts to do everything; hidden behavior; needless clicks.
- **Illustrative acceptance evidence:** A first-time analyst can import two files, join and export them without code or a developer's intervention; the workflow is understandable when reopened.

### Pillar 2 — Modularity

**Formal statement — Proposed:** DataForge shall be composed of cohesive, independently understandable and testable components with explicit responsibilities and well-defined boundaries.

**Rationale:** A modular foundation supports long-term maintenance, incremental development and replacement of individual technologies.

- **Product:** Workflows are assembled from reusable operations with predictable inputs and outputs.
- **Engineering:** Core execution is independent of UI; nodes and connectors depend on stable contracts, not on one another's internals.
- **Design:** Reusable controls, node shells, inspectors and interaction patterns form a cohesive visual system.
- **Anti-patterns:** Circular module dependencies, giant controllers, UI callbacks containing business rules, copy-pasted node implementations.
- **Illustrative acceptance evidence:** A built-in node can be added and tested without modifying unrelated node implementations or importing the desktop framework into the core.

### Pillar 3 — Interconnectivity

**Formal statement — Proposed:** DataForge shall communicate naturally with external data sources, destinations, applications and execution environments through well-defined, interoperable interfaces, without unnecessary dependency on a single vendor or ecosystem.

**Rationale:** Analysts work across heterogeneous tools; DataForge should connect them rather than require their replacement.

- **Product:** Workflows can consume and produce common data formats and eventually connect to databases, APIs and cloud services.
- **Engineering:** Use explicit connector contracts, portable workflow definitions, and a shared execution service accessible to multiple clients.
- **Design:** Connections and credentials follow recognizable patterns; users can understand what is exchanged and where it goes.
- **Anti-patterns:** Mandatory cloud account, proprietary data storage as the only export, separate execution implementations for desktop and CLI.
- **Illustrative acceptance evidence:** A supported workflow can be executed from the desktop and headlessly with equivalent results, and its output consumed by an independent application.

### Pillar 4 — Extensibility

**Formal statement — Proposed:** DataForge shall enable new operations, integrations and capabilities to be introduced through stable, proportionate extension points without requiring unrelated systems to be redesigned.

**Rationale:** Long-term growth should not require continually rebuilding the foundation.

- **Product:** New nodes, connectors and workflow capabilities can expand the platform over time.
- **Engineering:** Versioned node contracts and a registry allow controlled additions; defer a public plugin SDK until justified.
- **Design:** New node categories and configuration controls fit the existing design language.
- **Anti-patterns:** Global switches scattered throughout the application; premature plugin marketplace; compatibility-breaking changes without a migration plan.
- **Illustrative acceptance evidence:** Adding a representative transformation involves a localized change, metadata and tests, with no changes to the generic graph editor beyond registration if the existing contract suffices.

### Pillar 5 — Transparency

**Formal statement — Previously endorsed wording:** DataForge shall make both data transformations and application operations understandable, observable and inspectable. Users should be informed of the application's execution state, progress, results, limitations and errors without unnecessary ambiguity.

**Rationale:** Users must trust both the correctness of their data and the behavior of the application. An unresponsive interface or silent operation undermines that trust.

- **Product:** Inspect node inputs, outputs, schemas, transformation logic, warnings and execution history, subject to explicit retention and preview limits.
- **Engineering:** Structured execution events, operation-specific metrics, redacted diagnostics and explicit state transitions. Never fabricate progress or claim remote execution status that is not known.
- **Design:** Show meaningful activity, elapsed time, known progress, honest unknowns, actionable errors and cancellation state.
- **Anti-patterns:** Fake completion percentages, unlabelled samples, silently swallowed errors, misleading flow animations, unexplained frozen screens.
- **Illustrative acceptance evidence:** During a deliberately slow operation, the UI stays responsive and identifies what is running; an unknown-duration database request reports elapsed time and unknown progress rather than a guessed ETA.

### Pillar 6 — Performance

**Formal statement — Proposed:** DataForge shall use computational and graphical resources efficiently, prioritize responsive interaction and measure performance against representative workloads before introducing complexity solely for optimization.

**Rationale:** Time saved by automation should not be lost to slow software or needless resource consumption.

- **Product:** Support practical analyst-sized datasets; communicate workload limits and resource requirements.
- **Engineering:** Use mature data engines, bounded memory strategies and representative profiling; optimize demonstrated bottlenecks.
- **Design:** Maintain smooth navigation, bounded previews and responsive feedback while computation runs independently.
- **Anti-patterns:** Rendering millions of rows directly, loading every dataset twice, speculative distributed computing, unsupported speed claims.
- **Illustrative acceptance evidence:** Benchmarks record runtime, memory, workload and hardware; slow computations do not block interaction; resource exhaustion produces a controlled failure.

### Pillar 7 — User ownership

**Formal statement — Proposed:** DataForge shall respect users' ownership and control of their data, workflows, execution environment and decisions, preserving the ability to access and move their work independently of the product wherever practical.

**Rationale:** A tool intended to empower users should not create unnecessary dependence or expose their information without meaningful control.

- **Product:** Local-first operation, portable workflow definitions, standard exports and explicit destinations.
- **Engineering:** Documented formats, secure external credential storage, bounded caches and safe migration policies.
- **Design:** Clearly indicate local versus remote operations, overwrite consequences, storage location and privacy settings.
- **Anti-patterns:** Undisclosed uploads, mandatory telemetry, workflows inaccessible solely because a license expires, silent destructive writes.
- **Illustrative acceptance evidence:** A user can open or export a saved workflow definition without the vendor's online service; source data remains unchanged by default.

### Pillar 8 — Reliability

**Formal statement — Proposed:** DataForge shall prioritize correct, predictable and recoverable operation, making failures explicit and protecting user work against avoidable loss, corruption and silent data changes.

**Rationale:** Analysts need trustworthy results, especially when workflows inform financial or operational decisions.

- **Product:** Validation, reproducible parameters, clear failure and retry behavior, safe outputs and recovery.
- **Engineering:** Tested transformation semantics, transactional or staged writes where supported, explicit resource cleanup and version migrations.
- **Design:** Clear warnings, consistent states, undo/redo and recovery prompts that avoid ambiguity.
- **Anti-patterns:** Silent type coercion, silent truncation, declaring success before output commits, automatic retry of non-idempotent writes.
- **Illustrative acceptance evidence:** Failed writes preserve existing files when the destination supports atomic replacement; correctness tests cover nulls, duplicates, types, joins and cancellation.

### Pillar 9 — Accessibility

**Formal statement — Proposed:** DataForge shall make data engineering approachable across different levels of technical expertise and support diverse user interaction needs through understandable language, inclusive controls and accessible presentation.

**Rationale:** Usability is not reserved for experts or users with a particular physical interaction style.

- **Product:** Guided workflows, examples, explanations and an unobstructed path to expert controls.
- **Engineering:** Accessible model metadata, keyboard-reachable commands and testable alternatives to pointer-only actions.
- **Design:** Sufficient contrast, focus indicators, scalable typography, meaningful labels, non-color status cues and reduced-motion support.
- **Anti-patterns:** Color as the sole signal; mandatory dragging for core actions; tiny unreadable text; jargon without context.
- **Illustrative acceptance evidence:** Core workflow actions have a keyboard-accessible path; important states remain identifiable in reduced-motion and high-contrast conditions.

### Pillar 10 — Engineering restraint

**Formal statement — Proposed:** DataForge shall introduce features, abstractions, dependencies and operational infrastructure only when they address a demonstrated need or protect an important architectural boundary, favoring the simplest adequate solution.

**Rationale:** Unnecessary complexity raises maintenance cost, delays delivery and undermines the other pillars.

- **Product:** Prioritize coherent, reliable features over breadth for its own sake.
- **Engineering:** Start with a modular local architecture, defer distributed execution and public plugin systems until justified, document significant trade-offs.
- **Design:** Use a restrained visual language and avoid decoration that competes with information.
- **Anti-patterns:** Architecture for hypothetical scale; multiple redundant data engines without evidence; microservices merely for fashion; excessive governance for trivial changes.
- **Illustrative acceptance evidence:** Major dependencies have a documented purpose, a licensing review and measured justification; features outside scope are explicitly deferred rather than partially implemented.

---

## 4. The Three Philosophical Dimensions

**Status: Approved hierarchy; elaboration below is proposed guidance consistent with previously approved directions.**

These are not competing sets of values. They are complementary ways to apply the ten pillars. A decision that improves one dimension at the expense of another should be understood and justified, not treated as an automatic improvement.

### 4.1 Product philosophy — what we build

DataForge should provide understandable, composable capabilities that solve meaningful data problems. Its power should emerge from the interaction of reliable building blocks, not the accumulation of complex controls. The product should be approachable to beginners and remain useful to skilled practitioners.

The following commitments express the product direction:

- **Empowerment through automation.** Reduce repetitive manual work and enable workflows to be saved, understood and repeated.
- **Composition over feature sprawl.** Favor focused, configurable operations that can be combined. Avoid both excessive fragmentation and all-purpose nodes whose behavior is difficult to understand.
- **A low barrier and a high ceiling.** Provide an uncomplicated path to the first useful workflow and a discoverable path to more sophisticated capabilities.
- **Local-first and interoperable.** Preserve meaningful user control and support integration with existing data tools rather than creating unnecessary dependence on DataForge or a particular vendor.
- **Trust and control.** Make data semantics, execution behavior, output effects and errors inspectable. Users should be able to make informed choices before and after execution.
- **Coherent scope.** Deliver a useful, reliable initial product before pursuing the full platform vision. A compelling capability is not necessarily an immediate requirement.

The Product and Technical Blueprint and future product specifications translate this dimension into user needs, supported workflows, feature scope, requirements and validation measures. Particular node types, connectors, deployment models and release boundaries remain subject to evaluation and approval.

### 4.2 Engineering philosophy — how we build it

The source code and architecture should embody the same qualities that DataForge presents to its users: clarity, reliability, efficiency, transparency and restraint. Internal quality is not an invisible luxury. It enables the product to evolve without becoming progressively harder to understand and maintain.

The approved engineering direction includes deliberately separated architectural layers and a UI-independent execution engine capable of supporting desktop, CLI, Python API and scheduled execution interfaces over time. This is an architectural objective, not a requirement that all interfaces ship together.

Proposed engineering guidance:

- **Deliberate architecture.** Choose significant boundaries with an explicit purpose, evaluate alternatives and record why decisions were made.
- **Modularity and separation of concerns.** Give each component a clear responsibility. Avoid coupling pipeline semantics to graphical controls or individual connectors.
- **Understandable implementation.** Favor explicit behavior, readable code, documented interfaces and consistent conventions over unnecessary cleverness.
- **Testability and correctness.** Design components so behavior can be verified independently. Treat correctness and safe failure as central quality properties.
- **Measured efficiency.** Profile representative workloads before complicating the system to optimize it. Consider memory, latency, throughput, responsiveness and resource limits together.
- **Evolution with restraint.** Preserve appropriate extension boundaries without creating abstractions for every hypothetical future requirement.
- **Traceable reasoning.** Record important alternatives, assumptions, evidence and consequences in ADRs; revisit them when evidence changes.
- **Human understanding.** The product owner remains responsible for major decisions and should be able to explain foundational code, even when AI assists its implementation.

The blueprint, engineering standards, architecture specifications, ADRs and tests realize this dimension. Specific frameworks, libraries, data representations and process models are not philosophical commitments.

### 4.3 Design philosophy — how it looks and feels

DataForge should be a beautiful, elegant, understandable and humane professional instrument. Aesthetic quality and functional clarity should reinforce each other. Visual design is a foundational concern, not a theme to apply once engineering is finished.

Approved design direction includes visual elegance, efficient use of screen space, intuitive and civil interaction, transparency and the satisfaction of fluid manipulation and successful execution.

Proposed design guidance:

- **Purposeful beauty.** Build a coherent visual language with thoughtful typography, spacing, color, hierarchy and proportion. Use decoration only when it supports the experience.
- **Spatial intelligence.** Give the most important work appropriate space. Reveal contextual information where it is useful, with adaptable layouts and discoverable controls.
- **Clarity and progressive disclosure.** Make the common path straightforward without concealing important effects or making advanced features inaccessible.
- **Responsive, precise interaction.** Make canvas navigation, dragging, connecting, selecting and arranging feel natural and controlled.
- **Meaningful feedback.** Clearly communicate operation state, progress where known, uncertainty, errors and completion. Never use motion to imply activity that has not occurred.
- **Professional satisfaction.** Let successful work be visually rewarding without turning the product into a game or making animations obligatory distractions.
- **Humane interaction.** Respect attention, avoid needless interruptions and waiting, support undo and recovery, and communicate in useful human language.
- **Inclusive design.** Provide readable content, keyboard access, non-color status cues and reduced-motion options as appropriate. Beauty must not come at the expense of accessibility.

The DataForge Design System realizes this dimension through concrete standards, components and interaction patterns. No mockup, palette, font, layout or motion timing is approved merely because it illustrates this philosophy.

### 4.4 Cross-dimensional interpretation

The following matrix is a concise proposed aid for checking alignment, not a second set of canonical definitions.

| Pillar | Product | Engineering | Design |
| --- | --- | --- | --- |
| Simplicity | Focused capabilities | Direct, clear code | Uncluttered workflows |
| Modularity | Reusable operations | Cohesive boundaries | Composable UI elements |
| Interconnectivity | Compatible tools and formats | Shared interfaces and adapters | Consistent connection experiences |
| Extensibility | Growth without disruption | Proportionate extension points | Adaptable components |
| Transparency | Inspectable operations | Observable execution | Honest, understandable feedback |
| Performance | Useful processing speed | Measured resource efficiency | Responsive interaction |
| User ownership | Control and portability | Safe storage and documented contracts | Explicit data movement and effects |
| Reliability | Trustworthy results | Tested, recoverable behavior | Predictable states and recovery |
| Accessibility | Approachable and inclusive use | Accessible models and commands | Readability and alternative interactions |
| Engineering restraint | Focused scope | Necessary complexity only | Visual restraint |

---

## 5. Guiding expressions and Interaction Craftsmanship

These statements help communicate and remember the framework. They do not introduce an eleventh pillar. The mission and approved formal statements retain their exact wording.

### 5.1 Complexity through composition — Endorsed

> **The complexity should emerge from what the user builds, not from the difficulty of using the tool.**

The product should allow users to create sophisticated workflows by combining understandable operations. Simplicity does not mean limited functionality; it means avoiding needless friction and making necessary complexity manageable. This expression applies particularly to simplicity, modularity, extensibility, accessibility and engineering restraint.

### 5.2 Transparency and user confidence — Endorsed direction

> **The user should never have to wonder what their software is doing with their data.**

Data transparency and operational transparency are complementary. Show what a transformation does and communicate what DataForge knows about execution. When external systems cannot provide exact progress or remaining duration, communicate that uncertainty honestly. Inspection is also bounded by privacy, permissions and resource limits; transparency never requires disclosing credentials or sensitive information unnecessarily.

### 5.3 Interaction Craftsmanship — Approved (F-008)

> DataForge shall make interactions feel fluid, precise, responsive and visually rewarding. Every interaction should reinforce the user's sense of clarity, control and accomplishment. Visual feedback and motion shall serve both functional understanding and aesthetic satisfaction, without introducing unnecessary distraction or friction.

This is an approved principle of the Design Philosophy. It establishes an expectation of experiential quality beyond functional completeness.

Its proposed application includes smooth zooming and panning, precise node manipulation, clear connection feedback, legible and satisfying node completion, and a cohesive sense of accomplishment when a workflow finishes successfully. Success states must reflect actual successful execution and output effects. Motion should not delay work, falsify progress, hide errors or exclude users who prefer reduced motion.

### 5.4 Experiential aspiration — Endorsed direction

> **Beautiful at rest. Elegant in motion. Satisfying in execution.**

DataForge should be pleasant to look at, natural to manipulate and rewarding to use. The goal is intrinsic satisfaction in productive work, not gamification. An analyst looking forward to constructing their next pipeline is an expression of the desired experience, not a claimed outcome.

### 5.5 Interconnectivity and restraint — Guiding heuristic

> **Design for a hundred integrations. Implement five excellent ones initially.**

Establish thoughtful boundaries that permit additional integrations without requiring all of them to be built. The number is illustrative, not a scope requirement or quota. Avoid premature generalization when representative integrations have not yet established the need.

### 5.6 Engineering clarity — Guiding heuristic

> **Code should explain what. Documentation should explain why.**

Source code should communicate behavior and intent. Documentation and decision records should explain context, trade-offs and the reasons for important choices. Neither replaces the other. Both should remain comprehensible years later.

---

## 6. Applying the framework to decisions

**Status: Approved decision-making methodology; examples and review questions below are proposed aids.**

The framework exists to be used. For significant decisions, evaluate the intended outcome against the mission, the relevant implications of all ten pillars, and each philosophical dimension. Record material tensions rather than assigning arbitrary numerical scores to philosophical alignment.

The separately governed seven-step process is:

1. Identify the problem.
2. Evaluate alternatives.
3. Consult the Philosophical Framework.
4. Evaluate the three dimensions.
5. Validate assumptions.
6. Document the decision.
7. Implement and evaluate.

Proportionality, conscious trade-offs and reconsideration accompany this process. Its detailed procedures and ADR conventions belong in [Decision-Making Process](DECISION_MAKING_PROCESS.md), not in this framework. The steps above are a noncanonical summary.

### 6.1 Illustrative tensions

| Decision | Competing considerations | Appropriate reasoning |
| --- | --- | --- |
| Add a specialized processing engine | Performance vs. simplicity and maintainability | Demonstrate a representative bottleneck, compare simpler alternatives and document the cost of an additional dependency. |
| Introduce another node type | Extensibility vs. simplicity and restraint | Decide whether the operation is genuinely distinct or belongs within an existing configurable node. |
| Cache intermediate datasets for inspection | Transparency and performance vs. ownership, security and resource use | Consider bounded previews, explicit retention, freshness and secure cleanup; do not retain all data indiscriminately. |
| Animate workflow execution | Craftsmanship vs. accuracy, responsiveness and accessibility | Connect motion to real state changes, honor reduced motion and avoid artificial delays. |
| Add a cloud service | Interconnectivity vs. user ownership and operational burden | Evaluate whether the feature can remain optional and whether its benefits justify security, maintenance and infrastructure costs. |
| Expose advanced validation options | Reliability and power vs. approachability | Use clear defaults, contextual explanation and progressive disclosure; never hide materially risky behavior. |

These are examples of reasoning, not accepted architectural decisions. The pillars are not ranked; context and evidence determine how to resolve particular tensions.

### 6.2 Review questions

When proposing a meaningful feature, architecture change or interface revision, consider:

- What real user or engineering problem does it address, and how does it serve the mission?
- Which pillars does it advance, and which might it compromise?
- What are its product, engineering and design implications?
- Is a simpler adequate solution available? What is the cost of doing nothing?
- Are its behavior, risks and limitations understandable to users and maintainers?
- What evidence would establish that it works as intended? What would justify reconsideration?
- Is the decision documented at the appropriate level and approved by the owner when significant?

For ordinary reversible implementation choices, a brief check is sufficient. The framework should reduce decision confusion, not create unnecessary procedural friction.

---

## 7. Stewardship, stability and change

**Status: Approved intention of durable foundations and traceable decisions; detailed stewardship procedures are proposed.**

This framework is intended to be the least frequently changed document in the DataForge repository. Its authority comes from explicit owner approval and continued coherence with the product's purpose, not from an assumption that the first draft is infallible.

### 7.1 What is deliberately not locked in

- GUI frameworks, including Qt Quick/QML, PySide6, React Flow or alternatives.
- Data processing libraries and database engines.
- Node contracts, serialization formats, concurrency strategies and plugin mechanisms.
- Color palettes, typography, screen layouts and precise motion specifications.
- The exact MVP scope, integration count, release schedule, pricing or licensing model.

These decisions belong in the blueprint, design system, technical evaluations and ADRs. The philosophy should remain useful even if the technical choices change completely.

### 7.2 Maintaining the canonical document

Changes to the mission, pillar structure, approved statements or philosophical hierarchy should be explicit and rare. Propose a change with its rationale, evaluate the consequences across all three dimensions, and obtain owner approval before changing the canonical text. Preserve the previous version and reasoning through Git history and a decision record as appropriate.

Ordinary clarifications and editorial changes should not quietly broaden or narrow approved commitments. A necessary exception in a particular implementation is a decision to document and review; it is not a silent amendment to the framework.

When downstream documents are created or revised, reference the canonical principles rather than creating independently maintained versions. Examples may be refined in the relevant specification as implementation knowledge improves. Detailed acceptance tests should trace back to their relevant principles without becoming permanent philosophical text.

### 7.3 Human and AI stewardship

The product owner retains final authority. AI assistants may propose alternatives, identify tensions, generate prototypes, implement approved work and help evaluate evidence. They must distinguish established commitments from new suggestions and must not infer approval from prior enthusiasm, from a mockup or from existing code.

The root `AGENTS.md` directs agents to this framework and the relevant decision and specification documents. Conversation memory can help recover context, but version-controlled documentation is the durable project source of truth.

DataForge should be independently developed with appropriately licensed dependencies and public, synthetic or otherwise authorized materials. No employer code, confidential data or proprietary workflows should be imported. Specific legal, security and licensing assessments belong in the relevant technical and commercial documents.

---

## 8. Approval register and review checklist

The following identifiers are inherited from the first Product and Technical Blueprint. They record previously established decisions; they do not create new ADRs.

| ID | Foundation | Status |
| --- | --- | --- |
| F-001 | Mission (section 1) | Approved |
| F-002 | Ten pillar names, order and cross-dimensional application (sections 2–3) | Approved |
| F-003 | Three philosophical dimensions and their hierarchy (sections 2, 4) | Approved |
| F-004 | Seven-step decision-making process, proportionality, conscious trade-offs, reconsideration (section 6) | Approved; detailed procedure belongs in separate document |
| F-005 | Modular architecture, UI-independent execution, multi-interface interoperability (section 4.2) | Approved direction |
| F-006 | Inspectability and open, honest operational communication (pillar 5, section 5.2) | Approved direction; previously endorsed formal wording preserved |
| F-007 | Beauty, elegance, clarity, humane interaction, Design System (section 4.3) | Approved direction |
| F-008 | Interaction Craftsmanship (section 5.3) | Approved formal statement |
| F-009 | Deliberate engineering, documented rationale, independent development and learning over haste (sections 4.2, 7) | Approved direction |
| F-010 | Complexity through composition maxim (section 5.1) | Endorsed |
| — | Documentation hierarchy (section 0.2) | Approved |

### 8.1 Review before approval of version 1.0

- [ ] Confirm the nine proposed pillar statements and the preserved transparency statement.
- [ ] Review each pillar's rationale, three-dimensional implications, anti-patterns and illustrative acceptance evidence; ensure none implies premature feature commitments.
- [ ] Review the proposed elaborations of the three philosophies.
- [ ] Confirm the wording and intended status of the guiding expressions and heuristics.
- [ ] Review the proposed stewardship procedures and practical decision-review aids.
- [ ] Confirm the integrated canonical references against the repository index.
- [ ] Record owner approval and increment the version once review is complete.

No unchecked review item invalidates an already approved foundational decision. Review is intended to formalize the remaining proposed material, not reopen every established principle unnecessarily.

### 8.2 Version history

| Version | Date | Description |
| --- | --- | --- |
| 0.1.0 | 2026-12-31 | First standalone review draft. Consolidates approved foundations and carries forward formal pillar drafts from the Product and Technical Blueprint v0.1.0. |
| 0.1.1 | 2026-12-31 | Documentation integration: canonical paths, references and obsolete planning notes reconciled. No substantive approval or technical decision changed. |
| 0.1.2 | 2026-12-31 | Updated repository and handoff references. |

---

**The mission gives us direction. The pillars give us principles. The three philosophies give us guidance. The blueprint gives us a plan.**

DataForge should remain recognizable through its principles even as every layer of its implementation evolves.
