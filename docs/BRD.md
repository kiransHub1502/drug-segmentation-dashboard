# Business Requirements Document (BRD)
## DrugX Launch — Commercial Analytics & Salesforce Planning

**Project:** DrugX Go-to-Market Commercialization  
**Author:** Kiran Kumari  
**Version:** 1.0  
**Date:** May 2026  
**Status:** Final

---

## 1. Project Overview

### 1.1 Business Context
A pharmaceutical client is preparing to launch **DrugX** — a novel GLP-1 receptor agonist for Type 2 Diabetes — across India in Q3 2026. The Commercial Analytics team has been engaged to define market segmentation, salesforce sizing, and call planning frameworks to maximize launch success.

### 1.2 Business Objectives
1. Identify and prioritize high-value HCP segments to maximize early prescription uptake.
2. Determine optimal salesforce deployment to balance coverage and cost efficiency.
3. Design a call planning framework ensuring top HCPs receive appropriate engagement frequency.
4. Build a reporting layer to monitor launch KPIs in real time.

### 1.3 Success Criteria
| Success Criterion | Target |
|------------------|--------|
| Year-1 Market Share | 8–12% |
| Tier A HCP Coverage | ≥ 95% within launch month |
| Call Plan Adherence | ≥ 85% per rep per quarter |
| Dashboard adoption | 100% of regional managers by Week 4 |

---

## 2. Stakeholder Map

| Stakeholder | Role | Interest | Influence |
|-------------|------|---------|-----------|
| VP Commercial | Executive Sponsor | ROI, market share | High |
| Sales Director | Business Owner | Salesforce sizing, territories | High |
| Regional Managers (5) | End Users | Territory plans, rep workload | Medium |
| Medical Affairs | Collaborator | HCP engagement compliance | Medium |
| IT/Data Team | Technical Owner | Data pipeline, dashboard delivery | Medium |
| Field Sales Reps | End Users | Call plans, target lists | Low |

---

## 3. Scope

### 3.1 In Scope
- HCP segmentation using prescribing behavior data (12 territories)
- Salesforce sizing model — workload-based methodology
- Tier-based call plan design (Tier A / B / C)
- Interactive BI dashboard for launch KPI monitoring
- GTM strategy documentation

### 3.2 Out of Scope
- Pricing and reimbursement strategy
- Clinical trial data analysis
- Patient segmentation (Phase 2)

---

## 4. Functional Requirements

### FR-01: HCP Segmentation
- System must classify HCPs into Tier A, B, and C based on:
  - Historical Rx volume in therapeutic area (past 12 months)
  - Specialty (Endocrinologist > Diabetologist > GP)
  - Geography (metro vs. Tier-2 cities)
- Tier A = Top 20% by Rx volume + specialist flag
- Output: Prioritized HCP target list per territory

### FR-02: Salesforce Sizing
- Model must calculate rep requirement per territory using:
  - Total HCP count per tier
  - Required call frequency per tier (A: 12/month, B: 6/month, C: 2/month)
  - Productive calls per rep per day (avg: 8)
  - Working days per month: 22
- Output: Recommended headcount per territory

### FR-03: Call Plan Framework
- Define monthly call targets per rep by HCP tier
- Allow for manager override and exception tracking
- Output: Call plan template (Excel-compatible)

### FR-04: Launch KPI Dashboard
- Dashboard must display:
  - Rx volume by territory (actual vs. target)
  - Market share trend (weekly)
  - Call plan adherence % by rep
  - HCP coverage rate by tier
- Refresh frequency: Weekly data loads
- Access: Web browser (no installation required)

---

## 5. Non-Functional Requirements

| NFR | Requirement |
|-----|------------|
| Performance | Dashboard loads within 3 seconds |
| Usability | Accessible to non-technical regional managers |
| Data Security | HCP data masked/anonymized in all deliverables |
| Maintainability | Python scripts modular, well-documented |
| Compatibility | Dashboard works on Chrome, Edge, Safari |

---

## 6. Assumptions & Constraints

### Assumptions
- HCP prescribing data is available for the past 12 months
- Field reps average 8 productive calls per day
- Market potential data from secondary sources (IQVIA/IMS proxy)

### Constraints
- Launch timeline is fixed (Q3 2026)
- Budget limits salesforce to max 55 reps nationally
- Data available at territory level only (not individual HCP-level initially)

---

## 7. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Incomplete HCP data | Medium | High | Use proxy segmentation from specialty + region |
| Salesforce ramp-up delay | Low | High | Build parallel digital outreach plan |
| Dashboard adoption issues | Medium | Medium | Training sessions + manager champions |
| Competitive launch in same window | Medium | High | Fast Tier A coverage strategy |

---

## 8. Sign-off

| Stakeholder | Role | Approved |
|-------------|------|---------|
| VP Commercial | Executive Sponsor | ✅ |
| Sales Director | Business Owner | ✅ |
| IT Lead | Technical Owner | ✅ |

---

*Document Version 1.0 — For portfolio demonstration purposes only. All data and company details are fictional.*
