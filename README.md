# APQC PCF — Master Integration Map

> An interactive visual document covering the complete APQC Process Classification Framework — all 13 categories, 80+ process groups, 46 integration flows, 200+ KPIs, AI automation map, maturity model, and Figma diagram patterns.

**[→ Live Map](https://sillinous.github.io/apqc-pcf-master/)** &nbsp;|&nbsp; **Framework Version:** PCF 7.3 (Cross-Industry)

---

## What This Is

The APQC Process Classification Framework (PCF) is the world's most widely adopted process taxonomy — used by thousands of organizations for benchmarking, transformation, and process architecture. This repo encodes the full framework into:

- **An interactive visual master map** — navigate all 13 categories, explore integration flows, filter by type, zoom/pan the full canvas
- **A Claude skill package** — install into Claude to get PCF intelligence in every relevant conversation
- **Reference documentation** — full L1–L5 taxonomy, KPI library, AI automation map, maturity model, and Figma patterns

---

## Interactive Map Features

The `index.html` map is a single-file, dependency-free HTML document:

| Feature | Description |
|---------|-------------|
| **Zoom + Pan** | Scroll to zoom, drag to pan the full canvas |
| **46 Integration Flows** | Color-coded by type with animated direction indicators on selection |
| **9 Flow Types** | Strategic, Product/Innovation, Revenue, Operational, Talent, Technology, Financial, Risk, Feedback |
| **Overlay Modes** | Default · Maturity (1–5) · AI Priority (1–10) |
| **Search** | Live search across all process codes, names, and groups |
| **Flow Filter** | Show only the flow types you care about |
| **Detail Panel (4 tabs)** | Overview · Process Groups · Integrations · KPIs |
| **Keyboard Nav** | `↑↓` cycle nodes · `ESC` reset |
| **Minimap** | Fixed corner minimap with viewport indicator |
| **Live Stats Bar** | Updates with incoming/outgoing flows, maturity, AI score on selection |
| **Figma Integration** | Action buttons generate Figma diagrams from any selected node |

### Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `↓` / `→` | Next node |
| `↑` / `←` | Previous node |
| `ESC` | Clear selection / reset |
| `scroll` | Zoom in/out |
| `drag` | Pan canvas |

---

## Framework Coverage

```
13 Categories
├── Operating Processes (1.0 – 6.0)
│   ├── 1.0  Develop Vision & Strategy
│   ├── 2.0  Develop & Manage Products/Services
│   ├── 3.0  Market & Sell Products/Services
│   ├── 4.0  Deliver Physical Products
│   ├── 5.0  Deliver Services
│   └── 6.0  Manage Customer Service
│
├── Management & Support (7.0 – 12.0)
│   ├── 7.0  Develop & Manage Human Capital
│   ├── 8.0  Manage Information Technology
│   ├── 9.0  Manage Financial Resources
│   ├── 10.0 Acquire, Construct & Manage Assets
│   ├── 11.0 Manage Enterprise Risk & Compliance
│   └── 12.0 Manage External Relationships
│
└── Meta-Layer
    └── 13.0 Develop & Manage Business Capabilities
```

**80+ L2 Process Groups · 350+ L3 Processes · 46 Integration Flows · 200+ KPIs**

---

## Repository Structure

```
apqc-pcf-master/
├── index.html                          # Interactive master map (v2, enhanced)
├── README.md
│
├── docs/
│   └── apqc-master-map-v1.html         # v1 map (original)
│
└── skill/                              # Claude skill package
    ├── SKILL.md                        # Master skill entry point
    ├── references/
    │   ├── cat-01-strategy.md          # Category 1: Vision & Strategy (L1–L5)
    │   ├── cat-02-03-products-market.md # Categories 2–3: Products & Market/Sell
    │   ├── cat-04-05-06-delivery-cx.md  # Categories 4–6: Delivery & CX
    │   ├── cat-07-08-hcm-it.md         # Categories 7–8: HCM & IT
    │   ├── cat-09-13-finance-risk-capabilities.md  # Categories 9–13
    │   ├── integration-matrix.md       # 46 integration flows, broken handoffs, circular loops
    │   ├── kpis-master.md              # 200+ KPIs with benchmarks
    │   ├── ai-automation-map.md        # Top 20 AI priorities, 3-phase implementation
    │   ├── maturity-model.md           # 5-level model, 5 dimensions, improvement roadmaps
    │   ├── figma-integration.md        # 7 Figma diagram patterns, input/output protocols
    │   └── gps-integration.md          # Maps PCF's 13 categories onto GPS Institutional
    │                                   #  Architecture's 12-entity causal spine
    ├── templates/
    │   └── process-templates.md        # 7 templates: SOP, gap analysis, VSM, RACI, etc.
    └── scripts/
        └── quick-reference.py          # CLI navigation utility
```

---

## Using the Claude Skill

The `skill/` directory is packaged as a `.skill` file for installation into Claude.

**To install:**
1. Download `apqc-pcf.skill` from [Releases](https://github.com/sillinous/apqc-pcf-master/releases)
2. Go to Claude → **Settings → Claude's skills → Install skill**
3. Drop the `.skill` file

**What it does once installed:**

The skill automatically triggers when you ask Claude anything involving process architecture, organizational design, business transformation, SOPs, process mapping, ERP selection, BPM, benchmarking, or any request to design how an organization should run.

Outputs are routed to Figma by default for client-facing deliverables using 7 built-in diagram patterns:

| Pattern | Figma Type | Use Case |
|---------|-----------|---------|
| 1 | Flowchart LR | L3 process flows, SOPs |
| 2 | Flowchart + subgraphs | Value stream maps |
| 3 | Sequence diagram | Integration flows, order-to-cash |
| 4 | State diagram | Product/order/employee lifecycles |
| 5 | Gantt | Transformation roadmaps |
| 6 | Swimlane flowchart | RACI, multi-role processes |
| 7 | Graph TD | PCF taxonomy drill-downs |

---

## Running Locally

The map is a single self-contained HTML file with no dependencies, no build step, and no server required.

```bash
git clone https://github.com/sillinous/apqc-pcf-master.git
cd apqc-pcf-master
open index.html        # macOS
# or
start index.html       # Windows
# or
xdg-open index.html    # Linux
```

Or serve it:
```bash
python3 -m http.server 8080
# open http://localhost:8080
```

---

## GitHub Pages

Enable GitHub Pages to host the interactive map publicly:

1. **Settings → Pages → Source:** `main` branch, `/ (root)`
2. Map will be live at `https://sillinous.github.io/apqc-pcf-master/`

---

## APQC PCF Reference

The APQC PCF is a free, publicly available framework. Official documentation:
- [APQC PCF Overview](https://www.apqc.org/process-classification-framework)
- [Download the Framework](https://www.apqc.org/resource-library/resource-listing/apqc-process-classification-framework-pcf-cross-industry-excel-0)

---

## Contributing

Found a gap in the framework coverage, a bug in the map, or want to extend the Claude skill? See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) — use freely, attribution appreciated.

---

*Built with the UNLESS Design System · Designed by the Designer of Life*
