# Initial Data Inventory

| Source | Content | Owner | Sensitivity | Known issue |
|---|---|---|---|---|
| Sensor and alarm historian | Time-stamped sensor readings and alarm/fault codes | IT/OT Systems | Operational, OT network | High volume of nuisance alarms not distinguished from genuine faults |
| Technician maintenance logs and notes | Free-text notes on symptoms, diagnosis and fixes | Maintenance | Internal, informal | Wide variation in detail; not written with future search in mind |
| Equipment manuals (per vendor) | Troubleshooting guides, fault-code references, parts diagrams | Procurement / vendor relations | Vendor-owned, copyrighted | Multiple formats and revisions; unclear which copy is current |
| CMMS work-order history | Work orders, assigned technician, time to close | Maintenance Manager | Internal | Slow to search; fields inconsistently completed |
| Safety incident and near-miss reports | Descriptions of safety incidents and near-misses | EHS Lead | Sensitive, safety-related | Not linked to the equipment fault or work order involved |
| Spare parts inventory system | Stock levels, part numbers, lead times | Procurement | Internal | Not cross-referenced with fault codes or manuals |
| Production schedule and line-down log | Line stoppage start/end times, affected line | Plant Manager | Internal, commercially sensitive | Downtime cause is not consistently linked back to the triage record |
| Shift handover notes | Informal notes passed between shifts | Shift supervisors | Internal, informal | Kept on paper or in messaging apps, not in any system of record |

This inventory is incomplete. Learners should identify missing metadata, retention
periods, vendor licence terms and OT/IT access boundaries before assuming any of these
sources can be used.
