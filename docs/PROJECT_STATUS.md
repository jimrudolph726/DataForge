# DataForge Project Status

**Version:** 0.1.4\
**Last updated:** December 31, 2026  
**Owner:** Jim Rudolph  
**Current phase:** Phase 1 — Evaluation and spikes\
**Canonical location:** `docs/PROJECT_STATUS.md`  
**Status:** P-01 in progress. Initial owner feedback recorded. Controlled desktop trials pending.

> Give people the power of data engineering without its traditional complexity.

## 1. Current position

DataForge is a planned commercial-quality, local-first visual data engineering platform for analysts. The project has two objectives: develop substantial software and data engineering expertise, and investigate a sustainable independent software business. Commercial success is desirable but is not the sole measure of success.

Jim Rudolph accepted the planning baseline for evaluation on December 31, 2026. See [Blueprint §18.3](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) for the decision and its limits.

**Current priority** — Review [ADR-0001](adr/ADR-0001-gui-framework.md). Qt Quick is the preferred direction for design exploration. Production adoption remains open.

| Area | Current state |
| --- | --- |
| Product vision and approved philosophy | Established |
| Planning baseline | Accepted for evaluation. Detailed proposals retain their individual statuses. |
| Repository | Local main and cached origin/main matched at 0449aa2 before the closeout edits. Owner reported changing the GitHub repository to public. Live visibility and remote HEAD remain independently unverified. |
| Interactive concept | Browser-based exploratory mockup demonstrated draggable nodes, sample transformations and execution feedback |
| Technical architecture | Approved directional principles; specific technologies and contracts open |
| Production application | No production implementation established in the available project record |
| Technical experiments | [Headless checks recorded](research/P-01-results.md). No comparative GUI benchmark or acceptance results. |
| Commercial validation | Not yet established; no confirmed paying demand |

The mockup is design exploration, not a production implementation, a GUI framework benchmark or an accepted visual specification.

## 2. Documentation inventory and authority

Use the following documents as the repository's source of truth. Status descriptions below are a snapshot of the available drafts and owner discussions, not a substitute for each document's approval register.

| Document / repository path | Role | Status |
| --- | --- | --- |
| [`docs/PHILOSOPHICAL_FRAMEWORK.md`](PHILOSOPHICAL_FRAMEWORK.md) | Foundational authority | v0.1.2, see approval register |
| [`docs/DECISION_MAKING_PROCESS.md`](DECISION_MAKING_PROCESS.md) | Decision governance | v0.1.2, see approval register |
| [`docs/PRODUCT_AND_TECHNICAL_BLUEPRINT.md`](PRODUCT_AND_TECHNICAL_BLUEPRINT.md) | Comprehensive product and engineering plan | v0.1.2, evaluation baseline accepted |
| [`docs/DESIGN_SYSTEM.md`](DESIGN_SYSTEM.md) | Visual and experiential standards | v0.1.2, see approval register |
| `docs/PROJECT_STATUS.md` | Current phase, decisions and next actions | v0.1.4, this document |
| [docs/adr/ADR_TEMPLATE.md](adr/ADR_TEMPLATE.md) | Reusable decision record template | v0.1.1; extracted and reconciled; conventions proposed |
| `docs/adr/` | Individual architectural decisions | ADR-0001 proposed. No accepted technical ADRs. |
| `docs/research/` and `prototypes/` | Evidence and experimental implementations | [P-01 screening](research/P-01-screening.md) and two prototype drafts |
| [README.md](../README.md) | Documentation index | Reviewed |
| [AGENTS.md](../AGENTS.md) | Repository instructions | v0.1.0 adopted by Jim Rudolph |
| [P-01](research/P-01.md) | First experiment | Active, GUI evidence pending |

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

## 4. Phase 0 evidence and next actions

| ID | Evidence as of 2026-12-31 |
| --- | --- |
| DOC-01–DOC-04 | Four planning drafts, status, ADR template and README integrated under canonical paths. Local link targets verified. |
| DOC-05 | Jim Rudolph accepted the evaluation baseline and exit rule in [Blueprint §18.3](PRODUCT_AND_TECHNICAL_BLUEPRINT.md). |
| DOC-06 | Reviewed the eight tracked Markdown files at 0449aa2. No apparent secrets or employer materials found. Jim reported public visibility for jimrudolph726/DataForge, replacing the earlier private-repository assumption. The CLI could not connect and the signed-out page returned 404. Recheck visibility and remote revision before any authorized push. |
| DOC-07 | Jim adopted the root instructions committed at 0449aa2. |
| ONB-01 | Read-only onboarding report delivered. It identified outdated handoff text, inconsistent exit criteria, workflow variants and unresolved scope. It highlighted inspection under lazy execution, cancellation and correctness risks. |
| ONB-02 | Jim approved the [P-01 scope and evidence requirements](research/P-01.md) for Phase 1. |

Jim Rudolph owns the decisions in §5 and the remaining proposal reviews. Engineering assistance is limited to authorized tasks.

| When | Next action |
| --- | --- |
| P-01 | Compare Qt Quick and Widgets using the paired protocol. Retain React Flow/Tauri as an alternative under the screening note's reconsideration conditions. |
| Before P-02 | Agree on one synthetic reference workflow from Blueprint §§7.4 and 15.2, including validation, filter, grouping and independent expected results. |
| Before stack selection | Evaluate the core language, supported runtime versions and platforms alongside ADR-0001, ADR-0002 and ADR-0009. |
| Before MVP scope approval | Resolve CLI parity and the extent of typed parameters under PD-001, FR-11 and FR-12. |
| Before adopting detailed standards | Review Framework §8.1, Decision-Making Process §13.2, Blueprint §18.2 and Design System §18.3. Draft wording and ADR conventions stay proposed. |

## 5. Open decision register

The following identifiers originate in Blueprint v0.1.0 §17.4. This is the canonical live tracking register. Linked ADRs carry their own status and reasoning. Unlinked ADR identifiers remain tracking references.

| Reference | Decision | Current position | Next evidence |
| --- | --- | --- | --- |
| [ADR-0001](adr/ADR-0001-gui-framework.md) | GUI framework | Proposed — Qt Quick/QML with PySide6. Owner preferred Widgets in the initial hands-on comparison. | P-01 and P-06, including responsiveness, accessibility, integration and distribution |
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

Blueprint §15.1 defines the research queue. Only P-01 has an approved scope. [Initial owner impressions](adr/ADR-0001-gui-framework.md) are qualitative. No paired benchmark results have been recorded.

| Spike | Investigation | Status |
| --- | --- | --- |
| P-01 | Equivalent GUI/node-canvas prototypes | [Offscreen checks complete](research/P-01-results.md), controlled desktop trials pending |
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
| 0 — Blueprint | Planning baseline, canonical docs and agent onboarding | Complete |
| 1 — Evaluation and spikes | Evidence for foundational technical decisions | **Current** |
| 2 — Headless vertical slice | Small correct and observable workflow without GUI dependency | Not started |
| 3 — Interactive vertical slice | GUI and CLI share execution semantics; inspectable, responsive interface | Not started |
| 4 — MVP completeness | Justified features, reliability, documentation and distribution prototype | Not started |
| 5 — Independent alpha/beta | Real analyst feedback, quality and support assessment | Not started |
| 6 — Commercial release candidate | Release readiness and explicit launch decision | Not started |
| 7 — Evidence-led expansion | New capabilities justified by demand and architecture | Future |

Phase 0 met the [Blueprint §18.3 exit criteria](PRODUCT_AND_TECHNICAL_BLUEPRINT.md). Section 4 records the evidence and remaining actions.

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
| 0.1.2 | 2026-12-31 | Closed Phase 0 and recorded the approved Phase 1 investigation scope. |
| 0.1.3 | 2026-12-31 | Recorded P-01 screening, prototype drafts, headless checks and missing GUI dependency. |
| 0.1.4 | 2026-12-31 | Linked proposed ADR-0001 and recorded the distinction between owner feedback and framework preference. |

---

**Next proposed action** — Explore visual concepts using the same workflow. Keep the [paired desktop checks](research/P-01-screening.md) open for framework evaluation.
