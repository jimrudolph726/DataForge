# DataForge Project Status

**Version:** 0.1.1  
**Last updated:** December 31, 2026  
**Owner:** Jim Rudolph  
**Current phase:** Phase 0 — Blueprint and documentation integration  
**Canonical location:** `docs/PROJECT_STATUS.md`  
**Status:** Initial living project-status record; documentation preparation, not production implementation authorization

> Give people the power of data engineering without its traditional complexity.

## 1. Current position

DataForge is a planned commercial-quality, local-first visual data engineering platform for analysts. The project has two objectives: develop substantial software and data engineering expertise, and investigate a sustainable independent software business. Commercial success is desirable but is not the sole measure of success.

The philosophical framework and decision-making methodology have been established. The four primary planning documents have been drafted and positively reviewed by the owner. The project is now consolidating those documents into a coherent, version-controlled source of truth before introducing Codex as an engineering partner.

**Current priority:** Review and install the integrated documentation bundle, confirm approval boundaries and repository state, then prepare the authoritative `AGENTS.md` and conduct a documentation-only Codex onboarding review. Do not begin production development or treat technology candidates as approved decisions.

| Area | Current state |
| --- | --- |
| Product vision and approved philosophy | Established |
| Comprehensive planning documents | Four review drafts completed; positive owner feedback received |
| Local Git repository | Owner reported initialization with `git init` |
| Remote repository and document commits | Not verified; confirm private GitHub remote and committed documentation |
| Interactive concept | Browser-based exploratory mockup demonstrated draggable nodes, sample transformations and execution feedback |
| Technical architecture | Approved directional principles; specific technologies and contracts open |
| Production application | No production implementation established in the available project record |
| Technical experiments | Planned; no comparative benchmark or formal acceptance results recorded |
| Commercial validation | Not yet established; no confirmed paying demand |

The mockup is design exploration, not a production implementation, a GUI framework benchmark or an accepted visual specification.

## 2. Documentation inventory and authority

Use the following documents as the repository's source of truth. Status descriptions below are a snapshot of the available drafts and owner discussions, not a substitute for each document's approval register.

| Document / intended repository path | Role | Status |
| --- | --- | --- |
| [`docs/PHILOSOPHICAL_FRAMEWORK.md`](PHILOSOPHICAL_FRAMEWORK.md) | Foundational authority | v0.1.1; prior draft positively reviewed |
| [`docs/DECISION_MAKING_PROCESS.md`](DECISION_MAKING_PROCESS.md) | Decision governance | v0.1.1; prior draft positively reviewed |
| [`docs/PRODUCT_AND_TECHNICAL_BLUEPRINT.md`](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) | Comprehensive product and engineering plan | v0.1.1; prior draft spot-read and positively reviewed |
| [`docs/DESIGN_SYSTEM.md`](DESIGN_SYSTEM.md) | Visual and experiential standards | v0.1.1; prior draft positively reviewed |
| `docs/PROJECT_STATUS.md` | Current phase, decisions and next actions | v0.1.1; this document |
| [docs/adr/ADR_TEMPLATE.md](adr/ADR_TEMPLATE.md) | Reusable decision record template | v0.1.1; extracted and reconciled; conventions proposed |
| `docs/adr/` | Individual architectural decisions | Proposed numbering exists; no accepted technical ADRs recorded |
| `docs/research/` and `prototypes/` | Evidence and experimental implementations | Planned; create when needed |
| `README.md` | Project introduction and documentation index | Local content not verified |
| `AGENTS.md` (repository root) | Durable instructions for Codex | Authoritative version not yet prepared |

**Integration note:** The review bundle uses the canonical blueprint filename `docs/PRODUCT_AND_TECHNICAL_BLUEPRINT.md` and relative links. The original delivered filename should be retired in the repository after verifying local changes and preserving Git history. Installation and remote state have not been verified.

The Philosophical Framework governs foundational beliefs. The Decision-Making Process governs how choices are evaluated and approved. The Blueprint governs the comprehensive plan, subject to approved decisions. The Design System, accepted ADRs and specialized specifications govern details within their scopes. `AGENTS.md` directs agents to those authorities; this status file summarizes them. Neither `AGENTS.md` nor this file silently approves or overrides another document.

### Approval conventions

- **Approved:** Explicitly accepted by the owner.
- **Approved direction:** Agreed objective or constraint; technical realization remains open.
- **Endorsed:** Positively accepted guiding expression, not necessarily a binding specification.
- **Proposed / candidate:** Recommendation or option awaiting evaluation or approval.
- **Open:** Unresolved question requiring evidence or owner judgment.
- **Deferred:** Deliberately postponed beyond current scope.

Positive review of a draft is recorded as such. The available discussions do not explicitly approve every new formal pillar definition, detailed requirement, numerical target, governance procedure or design standard. Preserve the existing approval registers until the owner accepts or revises that material. Do not mark the full planning baseline as version 1.0 merely because the documents exist.

## 3. Established foundations

These identifiers originate in Blueprint v0.1.0 §17.3. Canonical wording and approval status remain in the [Philosophical Framework §8](PHILOSOPHICAL_FRAMEWORK.md) and the relevant governing documents.

| ID | Foundation | Status |
| --- | --- | --- |
| F-001 | DataForge mission | Approved |
| F-002 | Ten pillars, agreed order and cross-dimensional application | Approved |
| F-003 | Product, Engineering and Design philosophical dimensions | Approved |
| F-004 | Seven-step decision process; proportionality, conscious trade-offs and reconsideration | Approved |
| F-005 | Modular separated layers, GUI-independent execution, desktop/CLI/Python API/scheduling interoperability | Approved direction |
| F-006 | Inspectable data operations and honest, continuous operational communication | Approved direction |
| F-007 | Beauty, elegance, clarity, humane interaction and a first-class Design System | Approved direction |
| F-008 | Formal Interaction Craftsmanship statement | Approved |
| F-009 | Deliberate engineering, ADRs, independent development and learning over haste | Approved direction |
| F-010 | Complexity should emerge from what users build, not the difficulty of the tool | Endorsed |
| — | Documentation hierarchy and distinct areas of authority | Approved |

The ten pillars are Simplicity, Modularity, Interconnectivity, Extensibility, Transparency, Performance, User ownership, Reliability, Accessibility and Engineering restraint. They inform all three philosophical dimensions, not separate or competing silos.

Preserve the agreed visual aspiration: **Beautiful at rest. Elegant in motion. Satisfying in execution.** Specific animations, visual tokens and interface layouts remain open. Likewise, the multi-interface architecture is a direction, not a commitment to ship every interface in the MVP.

## 4. Immediate work queue

Complete the work in order unless the owner explicitly changes the sequence. Keep this queue small and update it as work is completed.

| ID | Action | State | Completion evidence |
| --- | --- | --- | --- |
| DOC-01 | Draft the four primary planning documents | Complete (drafts) | Four versioned Markdown artifacts; positive owner review |
| DOC-02 | Create the living project-status record | Draft complete | This file saved and reviewed |
| DOC-03 | Extract reusable ADR template | Complete (draft) | `docs/adr/ADR_TEMPLATE.md`, consistent with governance §7; not an accepted ADR |
| DOC-04 | Integrate documentation | Integrated review bundle prepared; repository installation pending | Canonical filenames, working relative links, concise README index, duplicates reconciled without losing approved wording |
| DOC-05 | Confirm review and approval boundaries | Pending | Owner accepts or revises planning baseline; remaining proposals and open decisions explicitly tracked |
| DOC-06 | Verify Git repository state | Pending | Private remote confirmed if intended; docs committed, no secrets or proprietary materials included |
| DOC-07 | Create authoritative `AGENTS.md` | Pending | Root file refers to canonical docs, scopes work and preserves approval boundaries |
| ONB-01 | Introduce Codex | Pending | Documentation-only read-through; summary, inconsistencies, risks and recommended experiments; no production code |
| ONB-02 | Approve first technical investigation | Pending | Owner-approved experiment scope, evaluation criteria and expected evidence |

DOC-04 reconciles overlapping Blueprint sections with the standalone framework, governance and design documents in the review bundle. Verify local changes before installation. Preserve requirement and decision identifiers, relevant summaries, exact approved statements and Git history. Use references where appropriate rather than independently maintaining competing definitions. Do not silently resolve substantive disagreements; bring them to the owner.

The four original transition priorities remain: complete the comprehensive Blueprint, establish version-controlled documentation, create `AGENTS.md`, and introduce Codex. The first is draft-complete, the second is in progress, and the latter two remain pending. Formal review of proposed material is still required.

## 5. Open decision register

The following identifiers originate in Blueprint v0.1.0 §17.4. This is the canonical live tracking register; the integrated Blueprint links here. They are tracking references, not existing ADR files or accepted decisions. Keep the detailed alternatives, evidence and reasoning in each ADR once created.

| Reference | Decision | Current position | Next evidence |
| --- | --- | --- | --- |
| ADR-0001 | GUI framework | Qt Quick/QML + PySide6 leads; Qt Widgets and React Flow/Tauri are alternatives | P-01, P-06; usability, performance, integration and licensing |
| ADR-0002 | Primary data processing engine | Polars and DuckDB candidates | P-02; correctness, performance, memory, cancellation |
| ADR-0003 | Dataset handles and inspection boundaries | Open; native references, Arrow and Parquet options | P-03; materialization, memory, fidelity, lineage |
| ADR-0004 | Node contract, registry and graph model | Open | P-04, P-05; graph validation, typed contracts and versioning |
| ADR-0005 | Execution worker and cancellation model | Open | P-04; responsiveness, failure, cancellation and cleanup |
| ADR-0006 | Workflow format and compatibility | JSON candidate; `.dforge` illustrative | P-05; round trip, migration, portability |
| ADR-0007 | Metadata, cache and artifact policy | Open | P-03, P-04; freshness, retention and cleanup |
| ADR-0008 | Credential, trust and connector model | Open | Threat model, adapter experiments, headless access |
| ADR-0009 | Distribution and dependency licensing | Open | P-06; installer, offline use, license obligations |
| ADR-0010 | Design System foundations | Open; design direction established | Visual and interaction studies, accessibility evaluation |
| PD-001 | MVP audience and node catalog | Proposed analyst-focused, file-first scope | Owner review and P-07 |
| PD-002 | Pricing and product editions | Open; local downloadable model is a hypothesis | Willingness-to-pay and maintenance-cost research |
| PD-003 | Product name and IP clearance | DataForge is the working name; clearance unverified | Independent review before commercial branding/distribution |

Additional open questions include initial CLI/parameter scope, supported platforms, exact themes, fonts, icons, layout, motion timings, performance thresholds, security behavior and packaging. See the Design System §18.2 and Blueprint §18.2 for review details. No technology, numerical performance target, pricing or final visual style is approved by this status record.

## 6. Technical research queue

The following experiments are proposed in Blueprint §15.1. All are pending; no results should be inferred from candidate preferences or the exploratory browser mockup.

| Spike | Investigation | Status |
| --- | --- | --- |
| P-01 | Equivalent GUI/node-canvas prototypes | Proposed first technical investigation; owner approval of scope pending |
| P-02 | Polars versus DuckDB representative workloads | Pending |
| P-03 | Dataset transfer, preview and materialization boundaries | Pending |
| P-04 | Small headless DAG with events, failure and cancellation | Pending |
| P-05 | Workflow persistence, parameters and compatibility | Pending |
| P-06 | Packaging, installation and dependency licensing | Pending; investigate feasibility alongside GUI candidates |
| P-07 | Independent analyst workflow research and willingness to pay | Pending |

For P-01, use comparable tasks and graph sizes (the proposed 25/100/500-node cases), representative previews, equivalent interaction behavior and the same test environment where practicable. Define criteria before running the comparison. Consider frame timing, smoothness, accessibility, Python integration, licensing, distribution and maintainability. Any proposed 60 FPS target is a research target, not a measured result or promise.

Research may identify a better first experiment or an early dependency between experiments. Apply the approved decision-making process; do not create a rigid sequencing obligation where evidence suggests a different order. Keep experimental code separate from production code unless explicitly reviewed and promoted.

## 7. Roadmap and phase gates

This is a compact progress view of the proposed roadmap in Blueprint §15. It does not replace detailed exit criteria or establish calendar deadlines.

| Phase | Goal | State |
| --- | --- | --- |
| 0 — Blueprint | Planning baseline, canonical docs and agent onboarding | **Current** |
| 1 — Evaluation and spikes | Evidence for foundational technical decisions | Not started |
| 2 — Headless vertical slice | Small correct and observable workflow without GUI dependency | Not started |
| 3 — Interactive vertical slice | GUI and CLI share execution semantics; inspectable, responsive interface | Not started |
| 4 — MVP completeness | Justified features, reliability, documentation and distribution prototype | Not started |
| 5 — Independent alpha/beta | Real analyst feedback, quality and support assessment | Not started |
| 6 — Commercial release candidate | Release readiness and explicit launch decision | Not started |
| 7 — Evidence-led expansion | New capabilities justified by demand and architecture | Future |

**Phase 0 exit gate:** Planning baseline explicitly accepted or remaining proposed items acknowledged with owners and next actions; canonical documents integrated and version-controlled; agent instructions reviewed; onboarding read-through completed; first experiment scope approved. Approval of the planning baseline does not approve technical candidates. No production implementation begins merely because Codex has been introduced.

**First proposed end-to-end milestone:** Independently generated CSV inputs → join → filter → aggregate → CSV report, with graph validation, portable workflow definitions, accurate results and structured execution events. GUI/CLI parity follows when the interactive slice is ready. This is a deliberately small milestone, not the entire MVP.

## 8. Risks, constraints and learning objectives

| Risk or constraint | Current response |
| --- | --- |
| Overengineering or expanding scope before evidence | Proportional governance, disposable spikes, narrowly defined vertical slices |
| Conflicting documentation and AI assumptions | Canonical ownership, explicit statuses, Git history and owner review |
| Visual elegance without responsiveness or truthful feedback | Equivalent prototypes and actual execution events; no artificial production delays |
| Employer intellectual property and confidentiality | Independent development on personal equipment; public/synthetic or independently owned data and code; review applicable employer policies before commercialization |
| GUI, dependency licensing and distribution complexity | Early packaging and licensing research; no assumption that a candidate license is automatically suitable |
| Commercial demand and maintenance burden | Independent analyst feedback and pricing/support validation; revenue is not guaranteed or necessarily passive |
| Losing the educational benefit to automated implementation | Understand important interfaces, review code and tests, document reasoning and learn through small experiments |

The owner retains product and architecture approval authority. ChatGPT supports design and analysis; Codex may research, prototype, implement and review within authorized scope. Agents must distinguish measured, verified, inferred, assumed and unknown information under the proposed evidence conventions, and must never claim a test or benchmark passed unless it was actually run and observed.

## 9. Maintaining this status file

Update this document after meaningful changes, not every routine commit. Record the date, current phase, newly accepted decisions or links to their authoritative records, completed milestones, unresolved risks and next concrete actions. Remove obsolete tasks from the active queue after recording meaningful completion or deferral in Git history or the change log. Keep detailed requirements and experiment results in their own documents.

At the beginning of a new development session, read this status file and follow its links to the relevant authoritative material. If the status snapshot disagrees with an accepted ADR, the canonical document or repository evidence, identify and reconcile the discrepancy rather than blindly following the snapshot. Do not infer repository contents or successful pushes from planned paths.

At the end of a meaningful task, report what changed, what was actually verified, what remains unknown and what should happen next. Update this file when a phase, decision, milestone or significant risk changes. Any procedure introduced here beyond previously agreed governance is proposed for owner review.

### Version history

| Version | Date | Description |
| --- | --- | --- |
| 0.1.0 | 2026-12-31 | Initial project-status snapshot. Consolidates four planning drafts, approved foundations, pending documentation integration, open decisions and proposed experiments. No new technical decisions accepted. |
| 0.1.1 | 2026-12-31 | Documentation integration: canonical paths, references and obsolete planning notes reconciled. No substantive approval or technical decision changed. |

---

**Current next action:** Extract and review the reusable ADR template, then integrate the documentation before preparing `AGENTS.md`.
