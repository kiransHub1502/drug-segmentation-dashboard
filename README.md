# 🏥 Drug Market Segmentation & Go-to-Market Strategy Dashboard

An end-to-end Business Analysis project simulating a Commercial Analytics engagement for a pharma client launching a new drug. This project mirrors real-world consulting work at firms like ProcDNA — combining data segmentation, stakeholder requirement gathering, BI reporting, and strategic go-to-market (GTM) planning.

---

## 🎯 Business Problem

A pharmaceutical company is launching **DrugX** (a novel treatment for Type 2 Diabetes) in India. The commercial team needs to:

1. **Segment the market** — identify high-value HCP (Healthcare Professional) and patient segments
2. **Size the salesforce** — determine optimal rep deployment by geography
3. **Design call plans** — prioritize HCP outreach based on prescribing behavior
4. **Build a BI reporting layer** — enable real-time monitoring of launch KPIs

This project delivers a full BA engagement output for this scenario.

---

## 🗂️ Project Structure

```
drug-segmentation-dashboard/
│
├── data/
│   ├── hcp_data.csv                  # Simulated HCP prescribing database
│   └── territory_potential.csv       # Territory-level market sizing data
│
├── analysis/
│   ├── segmentation.py               # HCP segmentation logic (RFM-style model)
│   └── salesforce_sizing.py          # Workload-based salesforce sizing model
│
├── dashboard/
│   └── dashboard.html                # Interactive BI-style HTML dashboard
│
├── docs/
│   ├── BRD.md                        # Business Requirements Document
│   ├── GTM_Strategy.md               # Go-to-Market Strategy Report
│   └── call_plan_framework.md        # Call Planning Framework
│
└── README.md
```

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python (pandas, scikit-learn) | HCP segmentation, clustering |
| HTML / Chart.js | Interactive BI dashboard |
| Markdown | BRD, GTM documentation |
| Excel | Salesforce sizing model |

---

## 📋 BA Deliverables

### 1. Business Requirements Document (BRD)
Full requirements specification covering:
- Business objectives & success criteria
- Stakeholder map
- Functional & non-functional requirements
- Assumptions & constraints

### 2. HCP Segmentation Model
RFM-style (Recency, Frequency, Monetary) segmentation of HCPs into:
- **Tier A** — High-value specialists, top 20% Rx volume
- **Tier B** — Mid-value GPs and specialists
- **Tier C** — Low-frequency prescribers

### 3. Salesforce Sizing Model
Workload-based model calculating:
- Total addressable HCPs per territory
- Required call frequency by tier
- Optimal number of reps per territory

### 4. Go-to-Market Strategy
Recommendations covering:
- Launch sequencing by geography
- Channel mix (field force + digital outreach)
- Key messaging by HCP segment

### 5. Interactive Dashboard
HTML dashboard showing:
- Territory-level Rx potential heatmap
- HCP tier distribution
- Launch KPI tracking (Rx volume, market share, call plan adherence)

---

## 📈 Key Outputs

| Metric | Result |
|--------|--------|
| Total addressable HCPs | 2,400 across 12 territories |
| Recommended salesforce size | 48 reps |
| Tier A HCPs (top priority) | 480 (20%) |
| Projected Year-1 Market Share | 8–12% |
| Optimal call frequency (Tier A) | 10–14 calls/month |

---

## 🧠 Skills Demonstrated

- **Requirements Gathering** — Structured BRD with stakeholder mapping
- **Data Segmentation** — RFM-style HCP tiering model
- **Salesforce Sizing** — Workload-based quantitative model
- **Go-to-Market Strategy** — Launch sequencing and channel planning
- **BI Reporting** — Interactive dashboard design
- **Pharma Domain Knowledge** — HCP targeting, call planning, Rx analytics

---

## 🔗 How to Run

```bash
# Install dependencies
pip install pandas matplotlib scikit-learn

# Run segmentation analysis
python analysis/segmentation.py

# Run salesforce sizing
python analysis/salesforce_sizing.py

# Open dashboard
open dashboard/dashboard.html
```

---

*Project by Kiran Kumari | NIT Jamshedpur | Built for ProcDNA BA Role Application*
