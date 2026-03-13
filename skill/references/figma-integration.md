# APQC PCF — Figma Integration Reference

Every APQC process artifact has a natural Figma output type and, where a Figma
file URL is provided, a natural Figma input path. This file governs both directions.

---

## Two Directions

### OUTPUT → Figma
When producing any APQC deliverable (process map, VSM, roadmap, RACI, etc.),
generate it as a Figma diagram using `Figma:generate_diagram` with the
appropriate Mermaid syntax. Diagrams live in FigJam and are shareable,
collaborative, and version-controlled in the client's Figma workspace.

### INPUT ← Figma
When a Figma file URL or node ID is provided, use `Figma:get_design_context`
or `Figma:get_figjam` to extract existing process documentation, swim lanes,
flow diagrams, or architecture maps — then interpret them through the PCF lens
to produce gap analysis, maturity assessments, or integration mappings.

---

## Output Map: APQC Artifact → Figma Diagram Type

| APQC Artifact | Figma Diagram Type | Mermaid Syntax | When to Use |
|---|---|---|---|
| L3 Process flow | Flowchart | `flowchart LR` | Any sequential process with decisions |
| Value stream map | Flowchart + subgraphs | `flowchart LR` with `subgraph` | End-to-end value chain visualization |
| Swimlane diagram | Flowchart with subgraphs | `flowchart LR` + role subgraphs | Multi-role process with handoffs |
| Integration flow | Sequence diagram | `sequenceDiagram` | Cross-system or cross-category data flows |
| Process lifecycle | State diagram | `stateDiagram-v2` | Product lifecycle, order states, case states |
| Transformation roadmap | Gantt chart | `gantt` | Phased improvement or transformation timeline |
| Decision tree | Flowchart | `flowchart TD` | Decision-intensive processes (risk, approvals) |
| Process hierarchy | Graph | `graph TD` | L1→L2→L3 taxonomy drill-down |
| Circular value loop | State diagram | `stateDiagram-v2` | Feedback loops (customer insight, CI, etc.) |

---

## Output Patterns with Mermaid Templates

### Pattern 1: L3 Process Flow (Flowchart)
Use for any L3 process documentation. Shows activities, decisions, and handoffs.

```mermaid
flowchart LR
  subgraph "3.6 Manage Selling"
    A["Lead\nqualified"] --> B["Discovery\ncall"]
    B --> C{Qualified?}
    C -->|Yes| D["Demo /\nproposal"]
    C -->|No| E["Nurture\nsequence"]
    D --> F["Negotiation"]
    F --> G["Contract\nexecution"]
    G --> H["Handoff to\ndelivery"]
  end
  style A fill:#E1F5EE,stroke:#0F6E56
  style H fill:#E6F1FB,stroke:#185FA5
```

**When:** Documenting any L3 process for an SOP, playbook, or transformation design.
**Figma call:** `Figma:generate_diagram` with `mermaidSyntax` and a descriptive `name`.

---

### Pattern 2: Value Stream Map (Flowchart + Subgraphs)
Shows the full end-to-end value chain across operating categories 1→6.

```mermaid
flowchart LR
  subgraph "1.0 Strategy"
    S["Strategic\ndirection"]
  end
  subgraph "2.0 Products"
    P["Concept\n→ Launch"]
  end
  subgraph "3.0 Market+Sell"
    M["Generate\ndemand"]
    O["Close\norder"]
  end
  subgraph "4/5.0 Deliver"
    D["Fulfill\norder"]
  end
  subgraph "6.0 CX"
    C["Support\n+ NPS"]
  end
  S --> P --> M --> O --> D --> C
  C -->|"Feedback loop"| S
```

**When:** Executive overview, transformation scoping, strategy-to-delivery alignment.

---

### Pattern 3: Integration Sequence Diagram
Shows data flows and trigger events between PCF process groups or systems.

```mermaid
sequenceDiagram
  participant Sales as "3.6 Selling"
  participant Revenue as "9.2 Rev Accounting"
  participant Delivery as "5.4 Deliver Services"
  participant CX as "6.3 Customer Service"

  Sales->>Revenue: Contract executed (billing schedule)
  Sales->>Delivery: Handoff (scope, SLAs, contacts)
  Delivery->>Revenue: Milestone reached (trigger invoice)
  Delivery->>CX: Engagement underway (support context)
  CX->>Sales: Renewal signal (churn risk / upsell)
```

**When:** Documenting the 47 integration flows, mapping broken handoffs, designing
system-to-system integrations, or producing order-to-cash / hire-to-retire flows.

---

### Pattern 4: Process Lifecycle / State Diagram
Shows how an object (order, product, employee, risk) moves through states.

```mermaid
stateDiagram-v2
  [*] --> Concept: Idea generated (2.2)
  Concept --> Feasibility: Gate 1 passed
  Feasibility --> Development: Gate 2 passed
  Feasibility --> [*]: Killed
  Development --> UAT: Build complete
  UAT --> Launch: Tests passed
  UAT --> Development: Issues found
  Launch --> Active: Market ready (2.4)
  Active --> Enhancement: Customer feedback (6.3→2.6)
  Active --> EOL: Lifecycle decision (2.6)
  Enhancement --> Active: Release deployed
  EOL --> [*]: Retired
```

**When:** Product lifecycle (2.6), order lifecycle (3.6→9.2), risk register states (11.1),
incident states (8.5.2), employee lifecycle (7.2→7.5).

---

### Pattern 5: Transformation Roadmap (Gantt)
Phases transformation initiatives over time with dependencies.

```mermaid
gantt
  title Process Transformation Roadmap
  dateFormat YYYY-MM
  section Phase 1 Quick Wins
    AP invoice automation (9.6)    :2025-01, 3M
    Lead scoring AI (3.6)          :2025-01, 2M
    IT service desk AI (8.5)       :2025-02, 3M
  section Phase 2 Transform
    Customer service AI agents (6.3) :2025-04, 4M
    AI demand forecasting (4.1)      :2025-04, 3M
    Predictive churn model (6.4)     :2025-05, 3M
  section Phase 3 Innovate
    Autonomous S&OP (4.1+4.3)        :2025-08, 6M
    Continuous close (9.3)           :2025-09, 4M
```

**When:** Maturity improvement roadmaps, AI/automation phasing, transformation planning (13.4).

---

### Pattern 6: Swimlane / RACI Diagram (Flowchart with Role Subgraphs)
Shows process steps organized by responsible role — visual RACI.

```mermaid
flowchart LR
  subgraph Sales
    A["Create\nopportunity"] --> B["Qualify\nlead"]
    B --> C["Propose\nsolution"]
  end
  subgraph Legal
    D["Review\ncontract"]
  end
  subgraph Finance
    E["Approve\ndeal terms"]
  end
  subgraph "Delivery"
    F["Kickoff\ncall"]
  end
  C --> D
  D --> E
  E --> F
```

**When:** Documenting multi-role handoffs, visualizing RACI matrices, onboarding training.

---

### Pattern 7: Process Hierarchy (Taxonomy Graph)
Drill-down from L1 category to L2 groups to L3 processes.

```mermaid
graph TD
  A["9.0 Manage\nFinancial Resources"] --> B["9.1 Financial\nPlanning"]
  A --> C["9.2 Revenue\nAccounting"]
  A --> D["9.3 General\nAccounting"]
  A --> E["9.6 Accounts\nPayable"]
  B --> F["9.1.1 Develop\nannual operating plan"]
  B --> G["9.1.4 Manage\nforecasting"]
  C --> H["9.2.1 Process\ncustomer orders"]
  C --> I["9.2.3 Manage\ncollections"]
```

**When:** Communicating PCF scope, org design workshops, ERP mapping sessions.

---

## Input: Reading Existing Figma Process Files

When a user provides a Figma URL or node ID, follow this protocol:

### Step 1: Extract the content
```
Figma:get_design_context(nodeId, depth=3)
  OR
Figma:get_figjam(nodeId)   ← for FigJam boards
```

### Step 2: Parse through PCF lens
Map what you find onto PCF L2/L3 process groups:
- Swim lane labels → process owners / roles (check against RACI)
- Boxes / steps → L3 processes or L4 activities
- Arrows → integration flows (cross-reference integration-matrix.md)
- Labels / notes → process descriptions, SLAs, system names

### Step 3: Produce PCF-aligned output
Based on what was found, generate one or more of:
- **Gap analysis** — what PCF processes are missing from the diagram
- **Maturity assessment** — score documented processes on 5 dimensions
- **Integration audit** — which handoffs are shown vs. which PCF matrix requires
- **Enriched diagram** — regenerate via Figma with PCF codes added as labels
- **SOP draft** — use extracted steps to populate process-templates.md Template 1

### Step 4: Write back enriched version (if requested)
Generate an improved Figma diagram via `Figma:generate_diagram` that adds:
- PCF codes to each process box
- Missing integration arrows from integration-matrix.md
- KPI callouts from kpis-master.md
- Maturity level indicators per swim lane

---

## Decision Logic: When to Use Figma vs. Inline Visualization

| Scenario | Use Figma | Use Visualizer (inline SVG) |
|---|---|---|
| Client-facing deliverable | ✓ | — |
| Shareable / collaborative artifact | ✓ | — |
| Stored in client's Figma workspace | ✓ | — |
| Quick explanatory diagram in chat | — | ✓ |
| Exploratory / iterative design | — | ✓ |
| Final process documentation | ✓ | — |
| Workshop facilitation materials | ✓ | — |
| Transformation roadmap deck | ✓ | — |
| Reading existing Figma content | ✓ (input) | — |

**Default rule:** If the output is a process artifact meant to live beyond the
conversation, use Figma. If it's an inline explanation or working draft, use
the Visualizer.

---

## APQC Template × Figma Diagram Mapping

| Template (from process-templates.md) | Primary Figma Type | Notes |
|---|---|---|
| Template 1: Process Documentation | Flowchart (Pattern 1) | One diagram per L3 process |
| Template 2: Gap Analysis Report | Graph TD (Pattern 7) | Maturity heat map as diagram |
| Template 3: Improvement Business Case | Gantt (Pattern 5) | Timeline view of initiative |
| Template 4: Value Stream Map | Flowchart + subgraphs (Pattern 2) | Full VSM |
| Template 5: RACI Matrix | Swimlane flowchart (Pattern 6) | Visual RACI |
| Template 6: Technology Alignment Map | Sequence diagram (Pattern 3) | System integration view |
| Template 7: AI Readiness Assessment | State diagram (Pattern 4) | Readiness state per process |

---

## Naming Convention for Figma Diagrams

```
[PCF Code] [Process Name] — [Artifact Type] — [Date/Version]

Examples:
  3.6 Manage Selling — Process Flow — v1.0
  4.1 Supply Chain Planning — Value Stream Map — 2025-Q1
  9.0 Finance — Integration Sequence — Current State
  ALL — Transformation Roadmap — 2025-2026
  2.3 Product Development — Lifecycle States — v2
```

---

## Full Engagement Protocol (Figma-Integrated)

When given any APQC task, the decision tree is now:

```
1. Is a Figma URL/node provided?
   YES → INPUT path: get_design_context → parse → PCF analysis
   NO  → OUTPUT path: generate artifact

2. OUTPUT path: What artifact is needed?
   Process flow/SOP     → Pattern 1 (flowchart)
   Value stream map     → Pattern 2 (flowchart+subgraphs)
   Integration map      → Pattern 3 (sequenceDiagram)
   Lifecycle/states     → Pattern 4 (stateDiagram-v2)
   Transformation plan  → Pattern 5 (gantt)
   RACI/swimlane        → Pattern 6 (swimlane flowchart)
   Taxonomy/hierarchy   → Pattern 7 (graph TD)

3. Is this client-facing or for documentation?
   YES → Figma:generate_diagram → persistent FigJam artifact
   NO  → Visualizer inline SVG → working draft

4. After generating: offer enrichment options
   - Add PCF codes as labels
   - Overlay KPIs from kpis-master.md
   - Add automation potential scores from ai-automation-map.md
   - Flag integration gaps from integration-matrix.md
```
