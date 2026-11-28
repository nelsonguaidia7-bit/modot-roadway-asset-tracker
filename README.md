# modot-roadway-asset-tracker

# Roadway Asset & Maintenance Priority Analyzer

A Python engineering data-processing tool built to evaluate highway infrastructure conditions, analyze traffic load metrics, and prioritize maintenance schedules across regional transportation corridors (modeled after MoDOT Northeast District routes).

## Features
- **Corridor Telemetry Simulation:** Generates structured inspection datasets across key regional routes (US-61, I-72, US-36, MO-79, US-24) including mile markers, structural condition scores, and Average Annual Daily Traffic (AADT).
- **Weighted Risk Prioritization Engine:** Computes a custom `risk_index` combining pavement/asset wear with daily traffic volume to rank maintenance urgency.
- **Engineering-Ready CSV Exports:** Filters and sorts critical and moderate infrastructure segments into clean reports formatted for Excel analysis and design team review.

## How to Run
1. Ensure Python 3.8+ is installed on your machine.
2. Execute `python3 roadway_analyzer.py` from your terminal.
3. Review the generated `modot_maintenance_priority.csv` file sorted from highest to lowest risk index.

## Future Enhancements
- [ ] Integrate GIS latitude/longitude coordinates for interactive map plotting
- [ ] Add automated data validation schemas for field inspection imports
- [ ] Build a SQLite backend to track multi-year pavement degradation trends
