# DataForge Decision-Making Process

**Version:** 0.1.0  
**Date:** December 31, 2026  
**Owner:** Jim Rudolph  
**Status:** Review draft incorporating approved methodology  
**Canonical location:** `docs/DECISION_MAKING_PROCESS.md`  
**Authority:** Decision evaluation, approval, evidence, architectural governance and reconsideration

> Every significant decision should have a purpose, a justification and a traceable history.

---

## 0. Purpose, authority and status

DataForge is intended to be a deliberate, long-lived software product. Its development should be guided by a coherent philosophy, informed by evidence and supported by architectural decisions that remain understandable years after they were made. This document establishes the process by which those decisions are evaluated, approved, implemented and revisited.

The purpose of governance is not to maximize documentation or eliminate uncertainty. It is to improve the quality of consequential decisions, preserve their reasoning, and protect the identity of DataForge as it evolves. A decision should be understandable to a future maintainer who was not present when it was made. At the same time, development should remain enjoyable, exploratory and practical.

### 0.1 Approval conventions

The seven-step process and its accompanying principles of proportionality, conscious trade-offs and reconsideration are **approved** (F-004 in the [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md) and the Product and Technical Blueprint). The owner has also approved the documentation hierarchy, deliberate architectural planning, the use of Architecture Decision Records (ADRs), and preservation of human decision authority during AI-assisted development.

The detailed classifications, procedures, templates, review gates, examples and conventions in this standalone document are **proposed** unless explicitly identified as already approved. They operationalize the approved methodology and are submitted for owner review. Positive feedback on earlier documents does not constitute blanket approval of every proposed technical requirement. This document does not select a GUI framework, execution engine, data library, commercial model or production implementation.

### 0.2 Relationship to the documentation hierarchy

| Document | Governing responsibility |
| --- | --- |
| [PHILOSOPHICAL_FRAMEWORK.md](PHILOSOPHICAL_FRAMEWORK.md) | Foundational authority: mission, ten pillars and three philosophical dimensions. |
| `DECISION_MAKING_PROCESS.md` (this document) | How decisions are evaluated, approved, recorded, verified and reconsidered. |
| `PRODUCT_AND_TECHNICAL_BLUEPRINT.md` | Comprehensive product and engineering plan, requirements, architectural direction and development roadmap. |
| `DESIGN_SYSTEM.md` | Specialized visual and interaction standards. |
| `adr/` and specialized specifications | Individual accepted decisions and detailed requirements within their scope. |
| `PROJECT_STATUS.md` | Current project phase, open decisions, work in progress and next actions; not an approval authority. |
| Root `AGENTS.md` | Concise operating instructions for coding agents, referencing the governing documents. |

These are the intended repository paths. Some documents have not yet been created; the first blueprint artifact is currently named `DataForge_Product_and_Technical_Blueprint.md`. During repository integration, reconcile that filename and replace duplicated process definitions in the blueprint with a reference to this document. Do not silently change already approved wording in the process. No existing document is modified by this draft.

If documents conflict, first establish which statements are approved, which are proposals, and which document governs the question. Surface the conflict and seek the owner's resolution before making consequential changes. A lower-level specification, ADR, code implementation or agent instruction cannot silently override the foundational framework or the approval process. Implementation is not evidence of approval.

### Contents

1. Governing principles
2. The approved seven-step process
3. Decision classification and proportionality
4. Philosophical alignment and trade-offs
5. Research and evidence
6. Prototyping and benchmarking
7. Architecture Decision Records
8. Decision lifecycle and approval
9. Implementation and verification
10. Human and AI-assisted development
11. Reconsideration and change management
12. Worked example: GUI framework evaluation
13. Approval register and review checklist

---

## 1. Governing principles

### 1.1 The three accompanying principles — approved

**Proportionality.** The rigor of the decision-making process should correspond to the significance of the decision. A routine, reversible change should not carry the procedural burden of selecting a foundational architecture.

**Conscious trade-offs.** When pillars conflict, explicitly acknowledge and justify the choices. The ten pillars are not a ranked list and should not be converted into a mechanical score that obscures the real consequences of a decision.

**Reconsideration.** Previous decisions may be revisited when new evidence, requirements or technologies emerge. Preserve the original reasoning and the history of changes rather than pretending a previous decision never existed.

### 1.2 Supporting operating principles — proposed

- **Problem before solution.** Define the need before committing to a technology or implementation.
- **Evidence before certainty.** Distinguish what is known, inferred, measured and unknown. Familiarity with a technology is useful context, not proof of suitability.
- **Prefer the simplest adequate approach.** Complexity is justified by a demonstrated requirement, not by the possibility that a feature might be useful someday.
- **Prefer reversible experiments.** Reduce the cost of being wrong before introducing costly-to-reverse commitments.
- **Preserve owner authority.** Jim Rudolph owns the product and approves significant decisions. AI tools and external contributors advise and implement within agreed boundaries.
- **Treat learning as a project outcome.** A decision is more valuable when its rationale and implementation are understandable to the owner.
- **Protect independent development.** Use original work, permitted third-party materials, public or synthetic data, and personal development environments. Do not bring employer-proprietary code, data, credentials or workflows into DataForge.

---

## 2. The approved seven-step process

The following sequence preserves the approved methodology from the Product and Technical Blueprint. It is iterative rather than a rigid waterfall: new evidence may require returning to an earlier step. The supporting questions, activities and outputs are proposed practical guidance.

### Step 1 — Identify the problem

**Approved intent:** Define the intended outcome, actual constraints and measurable criteria.

Start with the problem experienced by a user, the product or the engineering system, rather than a favored implementation. Separate symptoms from causes and requirements from preferences.

Ask:

- What are we actually trying to accomplish, and for whom?
- Why is this decision necessary now? What happens if it is deferred?
- What current evidence establishes the problem?
- What constraints, approved decisions and dependencies already apply?
- What would count as a successful outcome? How could we verify it?

**Expected output:** A concise problem statement, relevant constraints, success criteria and an initial classification of significance. Record assumptions explicitly rather than embedding them as facts.

### Step 2 — Evaluate alternatives

**Approved intent:** Consider viable options, including doing nothing or a simpler approach.

Compare approaches that address the same problem. Include the existing approach or a minimal solution where viable. Do not manufacture weak alternatives simply to justify a preferred technology.

Consider suitability, correctness, complexity, development and maintenance costs, licensing, security, interoperability, accessibility, performance, reversibility and the owner's ability to understand the resulting code. Identify dependencies and constraints that might rule out a candidate early.

**Expected output:** A shortlist of credible alternatives with advantages, disadvantages, unknowns and any justified exclusions. A full market survey is unnecessary when a narrow comparison resolves the issue.

### Step 3 — Consult the Philosophical Framework

**Approved intent:** Assess alignment with the mission and all relevant pillars; surface conflicts.

Refer to the canonical [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md), rather than reconstructing the pillars from memory. Consider each pillar and explain material effects. A decision may advance one pillar while imposing costs on another.

**Expected output:** A concise alignment and trade-off analysis, including the affected principles and reasons any compromise is acceptable. Identify conflicts with approved commitments that require explicit owner resolution. See section 4 for proposed evaluation aids.

### Step 4 — Evaluate the three dimensions

**Approved intent:** Consider product, engineering and design implications.

- **Product philosophy:** What problem does the decision solve? How does it affect functionality, usability, portability and user control?
- **Engineering philosophy:** What changes to architecture, dependencies, correctness, maintainability, security or operational burden does it introduce?
- **Design philosophy:** What changes to visual clarity, responsiveness, accessibility, interaction craftsmanship and the user's confidence does it introduce?

**Expected output:** A brief description of implications in all three dimensions, including indirect effects. A dimension may be unaffected; state why rather than forcing an artificial concern.

### Step 5 — Validate assumptions

**Approved intent:** Research, prototype, test and benchmark where justified.

Identify the uncertainties most likely to change the decision. Prefer the lowest-cost credible method of resolving them. Establish success criteria before conducting an experiment, then preserve enough evidence to permit review or reproduction.

Do not treat a polished demo as proof of production readiness, or an isolated benchmark as proof of overall superiority. When evidence is incomplete, disclose the remaining uncertainty and either defer the decision or seek explicit approval for a bounded, reversible commitment.

**Expected output:** Research findings, experimental results, limitations and a reasoned interpretation. Sections 5 and 6 describe proposed standards for evidence and technical experiments.

### Step 6 — Document the decision

**Approved intent:** Record the rationale, alternatives and trade-offs in an ADR when architecturally significant.

Write the decision at the appropriate level of formality. For significant or foundational decisions, record the preferred option, scope, reasons, consequences, evidence, verification criteria and reconsideration triggers. Present it for owner approval before production work that commits the project to the choice.

**Expected output:** An accepted ADR or other proportionate decision record, or a clearly identified proposal that remains open. A coding agent may draft a record but may not approve its own recommendation.

### Step 7 — Implement and evaluate

**Approved intent:** Verify results against the original intention and update conclusions if evidence changes.

Implement the approved scope, review the resulting code and behavior, and verify the decision's success criteria. Compare the actual outcome with the rationale that justified the choice. Record unexpected consequences and unresolved issues.

If the implementation reveals that the accepted architecture is unsuitable, do not quietly change it to make the task succeed. Reopen the affected decision and return to the appropriate earlier step.

**Expected output:** A reviewed implementation, appropriate verification evidence, updated project documentation and any necessary follow-up decision. Acceptance of the decision and verification of the implementation are separate events.

---

## 3. Decision classification and proportionality

**Status: Proposed operational convention.**

Use the lowest level of formality that preserves the relevant reasoning and protects the project's established commitments. Classification depends on impact and reversibility, not on how many lines of code are affected.

| Class | Typical characteristics | Minimum record and approval |
| --- | --- | --- |
| Routine | Local, reversible, within an accepted design; little impact beyond the immediate task. | Normal code review, test evidence where relevant and a meaningful commit or task note. No separate ADR. |
| Significant | Changes shared behavior, interfaces, dependencies, user experience, security, data semantics or meaningful operational cost. | Short decision note; ADR if architecturally significant; explicit owner approval before committing to the change. |
| Foundational | Affects core boundaries, long-term contracts, portability, trust, product identity or costly-to-reverse architecture. | Full seven-step evaluation, documented evidence, appropriate ADR or governing-document amendment, and explicit owner approval. |

Examples:

| Example | Likely classification |
| --- | --- |
| Rename an internal variable; correct a typo | Routine |
| Refactor an internal helper without changing behavior or contracts | Routine, unless it crosses an architectural boundary |
| Add a new file reader using an already accepted connector contract | Routine or significant, depending on dependency, licensing and data-handling implications |
| Introduce an external runtime dependency or change cancellation semantics | Significant or foundational |
| Select the GUI framework, primary processing engine or workflow format | Foundational |
| Change a saved workflow's meaning across versions | Foundational |
| Amend an approved pillar or the mission | Foundational governance change, not merely an ADR |

Escalate a decision when its consequences are uncertain, it is costly to reverse, it can expose or alter user data, or it affects an existing accepted decision. Bundles of apparently routine changes can become significant if their combined effect changes an architectural boundary or public contract.

For nonarchitectural significant choices, a product specification, Design System decision note or other scoped record may be more appropriate than an ADR. Such records still require approval proportionate to their impact. Do not create parallel governance systems for every subsystem.

---

## 4. Philosophical alignment and trade-offs

The mission and ten pillars are defined in the [Philosophical Framework](PHILOSOPHICAL_FRAMEWORK.md). This section provides a proposed way to apply them, not a second source of their definitions.

For a significant decision, briefly consider all ten pillars and focus the written analysis on material effects. Do not require ten paragraphs where only two principles are materially affected. Record the rationale for any serious compromise.

| Pillar | Example decision-review question |
| --- | --- |
| Simplicity | Does this reduce complexity for users and maintainers, or merely relocate it? |
| Modularity | Are responsibilities cohesive and boundaries respected? |
| Interconnectivity | Does this improve or unnecessarily restrict compatibility with other systems? |
| Extensibility | Can foreseeable additions be made without disproportionate rewrites? |
| Transparency | Can users and developers understand the operation, its state and its limitations? |
| Performance | Does measured benefit justify the resource and implementation cost? |
| User ownership | Does the user retain meaningful control over data, workflows and their movement? |
| Reliability | Are correctness, failure handling and recovery adequately addressed? |
| Accessibility | Can intended users understand and operate the feature without avoidable barriers? |
| Engineering restraint | Is the added complexity necessary for an established need? |

### 4.1 Resolving tensions

1. State the competing principles and the practical consequences of each alternative.
2. Distinguish hard constraints (such as legal obligations, correctness, or mandatory security requirements) from preferences and optimizable qualities.
3. Explore a third option, a narrower scope or a reversible design that reduces the conflict.
4. Collect evidence where it could materially affect the trade-off.
5. Record what is gained, what is sacrificed, who bears the cost and what mitigations or review triggers apply.

For example, storing every intermediate dataset could make inspection easier but introduce significant resource use and sensitive-data retention. A bounded preview or explicit opt-in materialization may achieve the intended transparency without those costs. The example is not an accepted caching policy.

### 4.2 Comparative decision aid

Use a table of observed advantages, limitations and unknowns when comparing candidates. Numerical measurements are appropriate when their units and methods are meaningful. Do not invent 1–10 scores or aggregate unrelated qualities into a seemingly objective total. If a weighted evaluation is warranted, define and justify its criteria before seeing results, distinguish preference weights from measurements, and test whether the conclusion is sensitive to them.

No favorable aggregate score overrides a failed mandatory requirement. The owner resolves material trade-offs based on the evidence and project priorities.

---

## 5. Research and evidence

**Status: Proposed research standard.**

Research should resolve a defined question. For technology decisions, prioritize official documentation, versioned specifications, license texts, upstream source and reproducible experiments. Independent reports and community experience can reveal practical limitations, but distinguish anecdotes from verified behavior.

Record, where relevant:

- The question, candidate versions, platforms and date of evaluation.
- Source URLs or repository references, including the exact relevant version when possible.
- Confirmed capabilities, restrictions, compatibility and support requirements.
- Licensing and distribution obligations, including material transitive dependencies and uncertainty requiring professional review.
- Assumptions, conflicting evidence, gaps and the next step needed to resolve them.

Use explicit evidence labels in research notes and ADRs:

| Label | Meaning |
| --- | --- |
| Verified | Directly established by a cited authoritative source or inspected artifact, within its stated scope. |
| Measured | Observed in a documented experiment under specified conditions. |
| Inferred | A reasoned conclusion drawn from available evidence; not directly tested. |
| Assumed | A working premise requiring validation when material. |
| Unknown | Evidence is insufficient or unavailable. |

A documentation claim establishes what a project describes or supports; it does not establish that DataForge will meet its own performance, accessibility or packaging requirements. An AI-generated assertion without supporting evidence remains unverified. Recheck time-sensitive versions, support and licensing when the corresponding decision is made.

Use `docs/research/` for substantive evaluation notes and supporting references when that directory is established. Routine research can be summarized in an ADR rather than creating a separate report. Avoid storing unnecessary copies of third-party materials or sensitive data.

---

## 6. Prototyping and benchmarking

Technical prototypes are instruments for answering questions. Their purpose is to reduce uncertainty before production commitments, not to create a second unplanned product.

### 6.1 Experiment protocol — proposed

| Field | Required content for a meaningful experiment |
| --- | --- |
| Question and hypothesis | What uncertainty is being tested, and what outcome is expected? |
| Decision reference | Related open decision, ADR proposal or blueprint experiment identifier. |
| Alternatives and baseline | Which approaches are compared, including the simpler baseline where applicable? |
| Acceptance criteria | Mandatory requirements and meaningful success thresholds, established before testing. |
| Environment | Hardware, OS, software versions, build configuration and data characteristics. |
| Procedure | Reproducible commands or interaction script, instrumentation and repetition strategy. |
| Results | Raw or summarized measurements, correctness checks, observed behavior and failures. |
| Limitations | Confounders, untested cases, uncertainty and scope of conclusions. |
| Recommendation | What the evidence supports, what remains open and the next action. |

Keep exploratory code separate from production code, preferably in `prototypes/` or an explicitly identified experimental branch. Document how to run it and use public or synthetic datasets. A prototype should not be promoted to production without review of its architecture, correctness, dependencies, security, tests and maintainability. If reuse is justified, explicitly review and approve what is retained.

### 6.2 Benchmark discipline

Compare equivalent workloads and results. Report correctness before speed. For performance-sensitive decisions, capture relevant latency, throughput, peak memory, responsiveness, cancellation or cleanup behavior rather than a single convenient metric. Separate startup and steady-state costs, account for caching and warm-up, repeat measurements when variability matters, and report spread or outliers rather than cherry-picking a best run.

For interactive software, measure input responsiveness and frame behavior alongside subjective usability. For data processing, verify schema, types, null behavior, duplicate handling and numeric precision as relevant before comparing timing. Use workloads representative of the proposed product scope and label stress tests separately.

Set concrete performance targets in the relevant experiment or specification, not arbitrarily in this governing document. If a target is changed after observing results, preserve the previous criterion and explain why. Do not fabricate measurements, infer scalability from a tiny demo or hide failed trials.

### 6.3 When to stop investigating

Research is sufficient when the viable alternatives are understood, mandatory requirements can be evaluated, remaining uncertainty is proportionate to the consequences, and the owner has enough evidence to make an informed choice. Additional research should have a clear prospect of changing the decision or reducing a meaningful risk. If a question cannot be resolved economically, prefer a reversible implementation or explicitly defer it.

---
## 7. Architecture Decision Records

**Status: Approved use of ADRs; proposed record format and conventions.**

An Architecture Decision Record preserves the reasoning behind a consequential architectural choice. Its intended reader is a future maintainer who needs to understand why the architecture exists in its current form, what alternatives were considered and under what conditions the decision should be revisited.

An ADR is not a task ticket, a complete technical specification or a transcript of a discussion. It should be concise enough to read, specific enough to guide implementation and complete enough to explain the decision. Detailed research, benchmark artifacts, diagrams and specifications can be referenced instead of duplicated.

### 7.1 Naming and organization

Store ADRs under `docs/adr/` using a stable identifier and descriptive filename, for example `ADR-0001-gui-framework.md`. Allocate identifiers after checking existing records; do not reuse identifiers or create accepted records based solely on proposed numbering in the blueprint. The identifiers in the blueprint's open-decision register are provisional until integrated into the repository.

Keep one principal decision per ADR. Related decisions may cross-reference each other. If multiple choices are inseparable, describe their relationship explicitly. Use relative links to supporting repository documents and include stable external source references where applicable.

A future `docs/adr/ADR_TEMPLATE.md` may contain the template below for convenient reuse. It should remain aligned with this governing document; avoid maintaining divergent template definitions. A separate template file is not created by this draft.

### 7.2 Standard ADR template

The following proposed template extends the one in Chapter 5 of the blueprint. Sections may be shortened or marked not applicable with a reason; the record should not contain empty ceremonial prose.

```markdown
# ADR-000X: [Decision title]

**Status:** Proposed
**Created:** YYYY-MM-DD
**Decision owner:** Jim Rudolph
**Approved by / date:** Pending
**Related requirement or decision:** [Reference]
**Supersedes / superseded by:** [None or ADR reference]

## 1. Context and problem
[What problem requires a decision? Why now?]

## 2. Requirements and constraints
[Mandatory requirements, preferences, known constraints,
success criteria and relevant approved decisions.]

## 3. Alternatives
[Credible options, including the simpler or existing approach.]

| Alternative | Advantages | Limitations / risks | Evidence |
| --- | --- | --- | --- |
| [Option] | | | |

## 4. Mission and pillar alignment
[Material implications across the ten pillars, tensions,
trade-offs and any unresolved conflicts.]

## 5. Three-dimensional evaluation
- Product:
- Engineering:
- Design:

## 6. Evidence and validation
[Research references, prototype identifiers, measurements,
assumptions, limitations and unanswered questions.]

## 7. Decision and rationale
[Proposed or accepted choice, scope and reasons for selection.
Explain why viable alternatives were not selected.]

## 8. Consequences, risks and mitigations
[Benefits, costs, new dependencies, maintenance burden,
security implications and migration or reversal implications.]

## 9. Acceptance criteria and verification
[Observable success criteria, verification method and results
or links to subsequent implementation evidence.]

## 10. Reconsideration triggers
[Conditions that justify reviewing the decision.]

## 11. Related decisions and references
[Repository links, source URLs, dates and relevant versions.]

## 12. Decision history
[Proposal, explicit approval, amendments or supersession.]
```

### 7.3 Minimum quality standard

A significant ADR is ready for review when a reader can identify the problem, credible alternatives, evidence, selected approach, material trade-offs, verification criteria and circumstances that would justify reconsideration. It should make uncertainty visible, not merely defend the selected technology.

An accepted ADR must identify the approved choice and its scope without ambiguity. Preserve the original accepted rationale. Corrections to spelling or links are fine; material changes to reasoning, scope or architecture require a traceable amendment or a superseding decision as appropriate.

---

## 8. Decision lifecycle and approval

**Status: Proposed lifecycle convention.**

A decision's approval state is independent of the state of its implementation. A proposal can have a functioning prototype and still be unapproved; an accepted decision can remain unimplemented or unverified.

| Decision status | Meaning |
| --- | --- |
| Proposed | A specific option is recommended for review; it is not authorized as the production baseline. |
| Accepted | The owner explicitly approved the stated choice and scope. |
| Deferred | A decision or proposal is intentionally postponed, with a reason and next review condition when relevant. |
| Rejected | The proposal was considered and declined; retain the rationale. |
| Superseded | A later accepted decision replaces this one in whole or in a clearly identified part. |

An **open question** is not necessarily an ADR. Track it in the blueprint or project status until it has enough substance to warrant a proposed decision. A **candidate** is an option under investigation, not an approval status. These terms preserve the distinction already established in the blueprint.

Typical transitions:

```mermaid
flowchart TD
    Q[Open question] --> P[Proposed]
    P --> A[Accepted]
    P --> D[Deferred]
    P --> R[Rejected]
    D --> P
    A --> S[Superseded by a later accepted decision]
```

A rejected proposal may be revisited through a new or explicitly revised proposal when evidence changes. Do not retrospectively relabel it as accepted. An accepted decision remains applicable until properly superseded or amended; a proposed replacement does not invalidate it.

### 8.1 Approval responsibilities

- **Owner:** Approves significant product and technical decisions, resolves material trade-offs and authorizes changes to the governing documents.
- **Advisers and engineering agents:** Research, evaluate, recommend, prototype, implement, test and challenge assumptions; do not approve decisions on the owner's behalf.
- **Review:** Confirm that the record accurately reflects the agreed scope, evidence and implications before marking a decision accepted.

Approval may be given explicitly in a project discussion or repository review. Capture the date, owner and actual approved choice in the repository. A Git commit establishes a version history but does not by itself prove owner approval. A conversational preference, positive reaction to a mock-up or approval to run a prototype does not necessarily approve production adoption.

### 8.2 Decision register and implementation tracking

The blueprint and future `PROJECT_STATUS.md` should provide a concise view of open questions, proposals, accepted decisions and next steps, linking to the canonical records. Avoid reproducing every ADR or creating a second source of approval authority.

Where useful, track implementation separately as not started, in progress, implemented pending verification, or verified. These are proposed descriptive states, not a required task management system. Verification requires evidence; do not report an accepted decision as implemented simply because it has been documented.

---

## 9. Implementation and verification

**Status: Proposed operational guidance.**

After a significant decision is accepted, translate it into a small, reviewable implementation plan. Identify the relevant requirement and ADR, affected components, permitted scope, tests, expected user-visible behavior and any migration or rollback considerations.

Before implementation:

- Confirm that the task is within an accepted scope and that prerequisite decisions are resolved.
- Identify architecture and public contracts that must remain unchanged.
- Define observable acceptance criteria and appropriate tests.
- Confirm that any experimental work is clearly separated from production work.

During implementation, prefer narrow changes with readable code, explicit error handling and meaningful tests. If a blocker requires a significant new dependency, a different architecture, altered data semantics or a change to an accepted interface, document the problem and seek a decision rather than quietly widening the task.

After implementation, evaluate the result through the three philosophical dimensions. Product verification asks whether the intended user problem is solved; engineering verification examines correctness, boundaries, reliability, maintainability and measured performance where applicable; design verification examines clarity, responsiveness, accessibility and interaction craftsmanship where relevant.

The exact tests depend on the decision. An execution-engine change may require deterministic DAG tests, failure and cancellation tests, cleanup verification and GUI-independent execution checks. A node-editor change may require interaction testing, large-graph responsiveness measurements and accessible alternatives. Neither should be deemed successful merely because its demo works.

Record tests actually run, their outcomes and any untested cases. A successful test suite does not establish that all requirements are satisfied unless the relevant requirements were covered. Report a limitation, failed test or incomplete feature honestly and identify whether it blocks acceptance.

### 9.1 Lightweight completion check

Before closing a meaningful implementation task, answer:

1. What was changed, and which decision or requirement does it implement?
2. Does the result stay within the approved scope and architecture?
3. What evidence demonstrates correctness and relevant quality attributes?
4. What limitations, trade-offs or follow-up decisions remain?
5. Is the code understandable, and are the appropriate documents current?

This check is not a separate ceremony for every small edit. Apply proportionality.

---

## 10. Human and AI-assisted development

The project owner retains final product and architectural authority. AI assistance should accelerate research and engineering while strengthening, not replacing, the owner's understanding of the system. The same governing framework applies whether code is written manually or with an agent.

### 10.1 Instructions and boundaries — proposed

The future root `AGENTS.md` should direct Codex and other coding agents to this document, the Philosophical Framework and relevant accepted specifications and ADRs. It should be concise and should not reproduce the entire blueprint.

An engineering agent should:

- Read applicable repository instructions, relevant source code and authoritative documents before a substantive task.
- Distinguish approved requirements, accepted decisions, proposed approaches and unresolved questions.
- Work within the authorized scope and explain significant assumptions or choices.
- Use the seven-step process proportionately for proposed architecture or design changes.
- Preserve boundaries such as the approved direction of a GUI-independent execution core; do not turn a technical convenience into a contrary architecture without review.
- Propose significant deviations before production implementation. Exploratory prototypes may be authorized separately and do not imply adoption.
- Report what it actually inspected, implemented and tested, and what it could not verify. Do not invent benchmark results, test outcomes, citations or approval history.
- Avoid introducing unrelated features, speculative abstractions or dependencies simply because they appear convenient.
- Protect secrets, user data and third-party intellectual property; use independently developed code and permitted data.

An agent should stop short of a consequential commitment when approval is missing or documentation conflicts. It can still perform authorized, reversible investigation and propose alternatives. Routine implementation choices within accepted boundaries need not interrupt development for approval.

### 10.2 A practical development cycle

| Stage | Owner and design partner | Engineering agent |
| --- | --- | --- |
| Discover | Define the problem, user need and scope. | Inspect relevant code and identify technical questions. |
| Evaluate | Review alternatives and philosophical trade-offs. | Research, prototype and collect evidence. |
| Decide | Approve, reject or defer the choice. | Draft decision records and record limitations. |
| Implement | Approve the task scope and maintain understanding. | Make focused changes, write tests and explain decisions. |
| Verify | Review behavior and significant code paths. | Run verification, report results and identify follow-up work. |
| Preserve | Confirm the record reflects the actual decision. | Update authorized documentation and reference relevant commits. |

The roles are complementary, not exclusive. The owner can write any code personally, and agents may contribute ideas to any stage. What must remain unambiguous is who grants approval and what has actually been authorized.

### 10.3 Learning and review

For major subsystems, preserve the educational value of development. The owner should be able to explain the main responsibilities, interfaces, data flow, failure modes and key design trade-offs. Use architecture diagrams, focused walkthroughs, meaningful naming and relevant tests to support this understanding.

Prefer reviewable increments over enormous changes that are difficult to understand. AI-generated code should meet the same standards of clarity, correctness and maintainability as manually written code. If the owner cannot confidently review a critical subsystem, additional explanation, smaller experiments or simplification may be appropriate before extending it.

---

## 11. Reconsideration and change management

**Status: Approved principle of reconsideration; proposed procedures below.**

Good decisions are conditional on the information and constraints available when they are made. Changing an architecture in response to evidence is not a failure of deliberate design. Rewriting a system without understanding why the earlier choice was made is what this methodology aims to prevent.

Review an accepted decision when, for example:

- A mandatory requirement cannot be satisfied under the current approach.
- Representative measurements contradict an important assumption or show a material bottleneck.
- Security, licensing, compatibility or maintenance conditions change.
- The product scope or user needs change sufficiently to invalidate the original rationale.
- Implementation or usage reveals disproportionate complexity, recurring failures or unacceptable interaction quality.
- A new alternative offers a meaningful benefit sufficient to justify migration costs and risks.

A new technology release or a fashionable architecture is not by itself a reason to replace a working system. Review should account for existing investment, compatibility obligations, user impact, opportunity cost and the risk of regression.

When reconsideration is justified:

1. Reference the existing decision and identify the evidence or requirement that changed.
2. Apply the seven-step process in proportion to the new decision's impact.
3. Evaluate migration, backward compatibility, verification, rollback and documentation changes.
4. Obtain explicit approval before committing to the replacement.
5. Preserve the original record and link it to the accepted successor; update related specifications and project status.

A material change to the Philosophical Framework requires the framework's own stewardship procedure and explicit foundational approval. This decision-making document cannot silently revise the mission or pillars. Changes to this methodology itself should likewise be proposed, reviewed, versioned and explicitly approved when significant.

---

## 12. Worked example: selecting the GUI framework

**Status: Illustrative only. This is not an accepted ADR, benchmark report or framework selection.**

This example demonstrates how our first proposed GUI evaluation might apply the approved methodology. It corresponds to the blueprint's open GUI framework decision and experiment P-01, with packaging and licensing evidence from P-06 as appropriate. Qt Quick/QML is a leading candidate from prior discussions, not an approved dependency.

| Step | Illustrative application |
| --- | --- |
| 1. Identify the problem | Select a presentation approach that can deliver beautiful, responsive node interactions, readable data inspection and maintainable integration with a GUI-independent core. |
| 2. Evaluate alternatives | Compare PySide6 + Qt Quick/QML with traditional Qt Widgets and a practical React Flow-based desktop alternative. Include only viable configurations and document any exclusions. |
| 3. Consult the framework | Examine simplicity of integration, modularity, extensibility, responsiveness, accessibility, user transparency and dependency restraint. Identify the cost of bespoke canvas development versus additional frontend/backend communication. |
| 4. Evaluate the three dimensions | Product: usable desktop workflow editor and data inspection. Engineering: process boundaries, dependency footprint, testing, packaging and licensing. Design: pan/zoom, dragging, connection feedback, accessible controls and visual flexibility. |
| 5. Validate assumptions | Implement small equivalent node-canvas and data-preview prototypes. Compare interaction quality, frame behavior, resource use, integration burden, maintainability, accessibility and distribution constraints. |
| 6. Document the decision | Draft a GUI-framework ADR with actual findings, trade-offs, scope, risks and acceptance criteria. Present it for explicit owner approval. |
| 7. Implement and evaluate | Build the first approved editor slice using the selected approach. Verify core independence, correctness, interaction quality and packaging assumptions. |

### 12.1 Candidate comparison before research

| Candidate | Initial hypothesis, not a verified conclusion | Main question |
| --- | --- | --- |
| PySide6 + Qt Quick/QML | Direct Python integration and a customizable rendering and interaction model may align with our design ambitions. | Can a maintainable node editor and data inspector achieve the desired interaction quality? |
| PySide6 + Qt Widgets | Familiar desktop controls and an established Python integration path may reduce implementation burden. | Can custom canvas and interaction work meet our craftsmanship expectations without excessive complexity? |
| React Flow-based desktop application | Existing graph editing functionality may accelerate interface development. | Does the added integration, packaging and deployment architecture justify its benefits? |

These hypotheses need current documentation, license review and practical evidence. No numerical scores or test results are assigned here.

### 12.2 Proposed experiment outline

Use an equivalent small graph, node inspector, data preview and execution feedback scenario across the finalists. Include representative graphs of 25, 100 and 500 nodes as proposed in the blueprint; treat those counts as experimental workloads rather than accepted capacity requirements. Exercise dragging, connecting, pan/zoom, selection, keyboard navigation, reduced motion, and a scrollable preview. Test interface responsiveness during simulated background execution with truthful state transitions.

Before running the experiment, agree on the required behavior, evaluation environment, measurement procedure and acceptable quality thresholds. Compare implementation complexity and developer understanding as well as rendering performance. Investigate the actual Python integration and clean-machine packaging path; verify applicable licensing obligations before approving a commercial distribution architecture.

**Current result:** No framework has been selected by this document. No prototype was run or benchmark measured for this example. Its purpose is to make our decision procedure concrete.

---

## 13. Approval register and review checklist

### 13.1 Foundations carried forward

| Item | Status |
| --- | --- |
| F-004: Seven-step decision-making process | Approved; preserved in section 2. |
| Proportionality, conscious trade-offs and reconsideration | Approved; preserved in section 1.1. |
| F-001–F-003: Mission, pillars and three-dimensional philosophical hierarchy | Approved; canonical definitions belong in the Philosophical Framework. |
| F-009: Deliberate engineering, documented rationale, independent development and learning over haste | Approved direction. |
| Documentation hierarchy and owner decision authority | Approved direction; hierarchy explicitly accepted. |
| Decision classification and detailed workflow | Proposed. |
| Research labels, experiment and benchmarking conventions | Proposed. |
| ADR template, naming and lifecycle | Proposed. |
| Implementation verification and AI operating procedures | Proposed. |
| GUI-framework evaluation example | Illustrative; technology choice open. |

### 13.2 Owner review before approval of version 1.0

- [ ] Confirm the preservation of the seven-step process and accompanying principles.
- [ ] Review the decision classifications and approval thresholds; keep routine development lightweight.
- [ ] Review philosophical alignment, research and experiment standards.
- [ ] Approve or revise the ADR template and record lifecycle.
- [ ] Review AI-assisted development boundaries and implementation verification guidance.
- [ ] Confirm that reconsideration preserves decision history and avoids unnecessary rewrites.
- [ ] Reconcile the blueprint's Chapter 5 and proposed ADR numbering during documentation integration; establish the final repository paths.
- [ ] Record explicit approval of the remaining proposed material and update the document version.

Already approved foundational decisions remain approved while this expanded document is being reviewed. No technical candidate becomes accepted through approval of the methodology itself.

### 13.3 Version history

| Version | Date | Description |
| --- | --- | --- |
| 0.1.0 | 2026-12-31 | First standalone review draft. Preserves approved methodology and expands the governance, evidence, ADR, verification and AI-assisted development procedures. |

---

**Our philosophy establishes our identity. Our decision-making process protects that identity throughout development.**

The aim is not to create the largest possible record of decisions. It is to build DataForge so that its most important choices are deliberate, justified, understandable and open to improvement.
