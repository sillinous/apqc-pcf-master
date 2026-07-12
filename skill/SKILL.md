---
name: apqc-pcf
description: >
  APQC Process Classification Framework (PCF) with full Figma integration. Covers all 13
  categories, every process group, L1–L5 taxonomy, cross-process integration mapping, KPIs,
  AI/automation map, maturity model, and 7 Figma diagram patterns. Use whenever working with:
  business process architecture, process mapping, process improvement, benchmarking, operational
  design, enterprise transformation, org design, workflow documentation, capability modeling,
  value stream analysis, or operating model design. Also trigger for: SOPs, playbooks, process
  flowcharts, swimlane diagrams, value stream maps, RACI matrices, transformation roadmaps,
  integration sequence diagrams, Figma process files, BPM, ERP, TOGAF/EA work, or any request
  to visualize, document, or improve how work flows through an organization.
---

# APQC Process Classification Framework (PCF) — Master Skill

The APQC PCF is the world's most widely adopted process taxonomy, used by thousands of
organizations across industries for benchmarking, transformation, and process architecture.
This skill encodes the full framework — all 13 categories, ~1,000 processes, cross-process
integration logic, KPI frameworks, automation opportunities, and design patterns — into
reusable intelligence that can be applied to any organizational design challenge.

**Framework Version:** PCF 7.3 (Cross-Industry)
**Coverage:** L1 Category → L2 Process Group → L3 Process → L4 Activity → L5 Task
**Integration Model:** Bidirectional dependency mapping across all 13 categories

---

## Framework Architecture

### Two Domains, One System

```
┌─────────────────────────────────────────────────────────────────┐
│                    OPERATING PROCESSES                           │
│  1.0 Develop Vision & Strategy                                   │
│  2.0 Develop & Manage Products/Services                          │
│  3.0 Market & Sell Products/Services                             │
│  4.0 Deliver Physical Products                                   │
│  5.0 Deliver Services                                            │
│  6.0 Manage Customer Service                                     │
├─────────────────────────────────────────────────────────────────┤
│                 MANAGEMENT & SUPPORT PROCESSES                   │
│  7.0  Develop & Manage Human Capital                             │
│  8.0  Manage Information Technology                              │
│  9.0  Manage Financial Resources                                 │
│  10.0 Acquire, Construct & Manage Assets                         │
│  11.0 Manage Enterprise Risk, Compliance & Resiliency            │
│  12.0 Manage External Relationships                              │
│  13.0 Develop & Manage Business Capabilities                     │
└─────────────────────────────────────────────────────────────────┘
```

### How Levels Work

| Level | Name          | Example                                      | Granularity |
|-------|---------------|----------------------------------------------|-------------|
| L1    | Category      | 9.0 Manage Financial Resources               | ~13         |
| L2    | Process Group | 9.1 Perform Financial Planning               | ~80         |
| L3    | Process       | 9.1.1 Develop annual operating plan          | ~350        |
| L4    | Activity      | 9.1.1.1 Gather departmental budget inputs    | ~1,000      |
| L5    | Task          | 9.1.1.1.1 Collect prior-year actuals         | ~2,000+     |

---

## Category Reference Index

Load detailed taxonomy for specific categories:

| Code | Category                                        | Reference File                                    |
|------|-------------------------------------------------|----------------------------------------------------|
| 1.0  | Develop Vision and Strategy                     | references/cat-01-strategy.md                       |
| 2.0  | Develop and Manage Products and Services        | references/cat-02-03-products-market.md             |
| 3.0  | Market and Sell Products and Services           | references/cat-02-03-products-market.md             |
| 4.0  | Deliver Physical Products                       | references/cat-04-05-06-delivery-cx.md               |
| 5.0  | Deliver Services                                | references/cat-04-05-06-delivery-cx.md               |
| 6.0  | Manage Customer Service                         | references/cat-04-05-06-delivery-cx.md               |
| 7.0  | Develop and Manage Human Capital                | references/cat-07-08-hcm-it.md                       |
| 8.0  | Manage Information Technology                   | references/cat-07-08-hcm-it.md                       |
| 9.0  | Manage Financial Resources                      | references/cat-09-13-finance-risk-capabilities.md     |
| 10.0 | Acquire, Construct and Manage Assets            | references/cat-09-13-finance-risk-capabilities.md     |
| 11.0 | Manage Enterprise Risk and Compliance           | references/cat-09-13-finance-risk-capabilities.md     |
| 12.0 | Manage External Relationships                   | references/cat-09-13-finance-risk-capabilities.md     |
| 13.0 | Develop and Manage Business Capabilities        | references/cat-09-13-finance-risk-capabilities.md     |

**Cross-Process Integration Map:** references/integration-matrix.md
**KPI & Metrics Master:**          references/kpis-master.md
**Automation & AI Map:**           references/ai-automation-map.md
**Maturity Model:**                references/maturity-model.md
**Figma Integration:**             references/figma-integration.md
**GPS Institutional Architecture Cross-Link:** references/gps-integration.md — maps PCF categories onto the GPS 12-entity causal spine (Purpose→Capability→Decision→Resource→Outcome→Learning→Evolution); use when a process assessment needs to also evaluate whether the institution's feedback loop closes, not just whether the process is well-formed.
**Process Design Templates:**      templates/

---

## Core Operating Logic

### When Applying PCF to an Organization

**Step 1: Scope the taxonomy**
```
What type of org?
├── Product company → L1 categories 1,2,3,4,6 + all support
├── Service company → L1 categories 1,2,3,5,6 + all support
├── Mixed → 1,2,3,4,5,6 + all support
└── Function/dept → Identify which L2 groups apply
```

**Step 2: Map current state**
- For each applicable L2 Process Group: exists / partial / missing
- Identify owners, systems, and documented SOPs
- Rate maturity (1-5) per group (see references/maturity-model.md)

**Step 3: Identify integration points**
- Pull relevant rows from references/integration-matrix.md
- Flag where outputs of one process feed inputs of another
- Mark broken handoffs as transformation priorities

**Step 4: Design future state**
- Apply appropriate L3 processes as design templates
- Use templates/ for documentation structure
- Reference references/kpis-master.md for measurement design

**Step 5: Prioritize**
- Impact × Feasibility × Integration-leverage scoring
- Lead with processes that unblock the most downstream flows

---

## Quick-Reference: All L2 Process Groups

### 1.0 DEVELOP VISION AND STRATEGY
```
1.1  Define the business concept and long-term vision
1.2  Develop business strategy
1.3  Manage strategic initiatives
1.4  Develop and maintain business models
```

### 2.0 DEVELOP AND MANAGE PRODUCTS AND SERVICES
```
2.1  Govern and manage product/service development
2.2  Generate and define new product/service concepts
2.3  Develop products and services
2.4  Deliver products to market
2.5  Develop and manage product/service packages
2.6  Manage product and service lifecycle
```

### 3.0 MARKET AND SELL PRODUCTS AND SERVICES
```
3.1  Understand markets, customers, and capabilities
3.2  Develop marketing strategy
3.3  Develop and manage marketing plans
3.4  Develop and manage sales plans
3.5  Develop and manage sales partners and alliances
3.6  Manage selling to customers
3.7  Manage customer contracts
```

### 4.0 DELIVER PHYSICAL PRODUCTS
```
4.1  Plan for and align supply chain resources
4.2  Procure materials and services
4.3  Produce/manufacture/deliver product
4.4  Manage logistics and warehousing
4.5  Manage return/reverse logistics
```

### 5.0 DELIVER SERVICES
```
5.1  Establish service delivery governance and strategy
5.2  Plan and align service delivery resources
5.3  Manage service delivery partners and suppliers
5.4  Deliver services to customers
5.5  Manage service delivery infrastructure
```

### 6.0 MANAGE CUSTOMER SERVICE
```
6.1  Develop customer service strategy
6.2  Plan and manage customer service operations
6.3  Manage customer service requests and inquiries
6.4  Measure and evaluate customer service operations
```

### 7.0 DEVELOP AND MANAGE HUMAN CAPITAL
```
7.1  Develop and manage HR planning, policies, and strategies
7.2  Recruit, source, and select employees
7.3  Develop and counsel employees
7.4  Reward and retain employees
7.5  Redeploy and retire employees
7.6  Manage employee information
7.7  Manage employee communication
```

### 8.0 MANAGE INFORMATION TECHNOLOGY
```
8.1  Manage IT strategy and governance
8.2  Manage the IT portfolio
8.3  Develop and maintain IT infrastructure
8.4  Develop and maintain enterprise architecture
8.5  Deliver and support IT services
8.6  Manage IT knowledge
8.7  Manage IT sourcing and vendor relationships
8.8  Manage enterprise information
```

### 9.0 MANAGE FINANCIAL RESOURCES
```
9.1  Perform financial planning and management accounting
9.2  Perform revenue accounting
9.3  Perform general accounting and reporting
9.4  Manage fixed assets
9.5  Process payroll
9.6  Process accounts payable and expense reimbursements
9.7  Manage treasury operations
9.8  Manage internal controls
9.9  Manage taxes
```

### 10.0 ACQUIRE, CONSTRUCT AND MANAGE ASSETS
```
10.1 Develop and manage property strategy
10.2 Develop and construct assets
10.3 Manage asset maintenance and operations
10.4 Dispose of assets
```

### 11.0 MANAGE ENTERPRISE RISK, COMPLIANCE, REMEDIATION AND RESILIENCY
```
11.1 Manage enterprise risk
11.2 Manage compliance
11.3 Manage remediation efforts
11.4 Manage business resiliency
11.5 Manage legal affairs
```

### 12.0 MANAGE EXTERNAL RELATIONSHIPS
```
12.1 Manage government and industry relationships
12.2 Manage investor relationships
12.3 Manage analyst and media relationships
12.4 Manage board relationships
12.5 Manage community and social responsibility
12.6 Manage environmental health and safety
```

### 13.0 DEVELOP AND MANAGE BUSINESS CAPABILITIES
```
13.1 Manage business processes
13.2 Manage portfolio, programs, and projects
13.3 Manage quality
13.4 Manage change and organizational transformation
13.5 Develop and manage knowledge management capability
13.6 Manage continuous improvement
13.7 Measure organizational performance
```

---

## Cross-Process Integration Summary

The 7 highest-leverage integration flows (full map in references/integration-matrix.md):

| #  | From                              | To                                  | Integration Type        |
|----|-----------------------------------|-------------------------------------|-------------------------|
| 1  | 1.2 Develop business strategy     | All operating categories (1–6)      | Strategic direction     |
| 2  | 3.1 Understand customers          | 2.2 Generate new concepts           | Market-driven innovation|
| 3  | 6.3 Customer requests/inquiries   | 2.6 Product lifecycle management    | Feedback loop           |
| 4  | 9.1 Financial planning            | All categories (budget constraints) | Resource governance     |
| 5  | 7.2 Recruit and select            | All operating categories (capacity) | Talent supply           |
| 6  | 11.1 Manage enterprise risk       | 1.2 + 4.1 + 9.7 + 13.4             | Risk-informed decisions |
| 7  | 13.6 Continuous improvement       | All 13 categories                   | Performance feedback    |

---

## Usage Patterns

### Pattern A: Process Architecture Design
Load category files + integration-matrix → design full process map → output as Figma
flowchart or swimlane diagram (references/figma-integration.md Pattern 1 or 6)

### Pattern B: Process Gap Analysis
Compare org's current processes to PCF → identify gaps → output gap heat map as
Figma graph TD (Pattern 7) + maturity scorecard

### Pattern C: Transformation Roadmap
Use maturity model + KPIs → sequence improvement initiatives → output as Figma
gantt chart (Pattern 5) with phased AI/automation priorities

### Pattern D: SOP/Playbook Generation
Use L3/L4 processes as outline → fill with org-specific detail → output process flow
as Figma flowchart (Pattern 1) + markdown SOP using templates/

### Pattern E: Technology Selection
Map software capabilities to PCF processes → output as Figma sequence diagram
(Pattern 3) showing system-to-process coverage and gaps

### Pattern F: Organizational Design
Group L2 process groups → design org units → output as Figma swimlane (Pattern 6)
showing process ownership by role/function

### Pattern G: AI/Automation Roadmap
Use references/ai-automation-map.md → output as Figma gantt (Pattern 5) with
automation phases and effort/ROI annotations

### Pattern H: Read Existing Figma Process Files (INPUT)
When Figma URL/node provided → get_design_context or get_figjam → parse through
PCF lens → produce gap analysis, maturity score, integration audit, or enriched
re-diagram with PCF codes and KPI overlays

### Pattern I: Integration Flow Documentation
Use integration-matrix.md → output as Figma sequence diagram (Pattern 3) showing
data flows, triggers, and handoffs between process groups or systems

### Pattern J: Lifecycle / State Mapping
Map object states (product, order, employee, risk, case) → output as Figma
stateDiagram-v2 (Pattern 4) anchored to PCF process codes

---

## Engagement Protocol

When asked to apply PCF to a specific organization or challenge:

1. **IDENTIFY** which L1 categories are in scope
2. **LOAD** relevant category reference files
3. **CHECK** integration-matrix for cross-category flows
4. **FIGMA CHECK** — Is a Figma URL/node provided as input? → load figma-integration.md INPUT path
5. **APPLY** appropriate templates from templates/
6. **VISUALIZE** using figma-integration.md → select correct Mermaid pattern → Figma:generate_diagram
7. **MEASURE** using KPI framework from kpis-master.md
8. **AUTOMATE** using ai-automation-map.md for digital opportunities
9. **MATURE** using maturity-model.md for improvement roadmapping

**Figma output is the default for all client-facing process artifacts.**
Use the inline Visualizer only for working drafts and exploratory analysis.
For the full Figma↔APQC decision tree and all 7 Mermaid patterns, load:
references/figma-integration.md

Always think **systemically** — no process exists in isolation. Every L3 process has
upstream inputs and downstream outputs that cross category boundaries.
