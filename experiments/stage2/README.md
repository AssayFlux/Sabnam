# Stage 2 experiment intake

This folder contains empty intake templates, not experimental observations.

1. Copy specimen_metadata_template.yaml to a new specimen-specific metadata file and fill every known field. Do not guess missing values; use null and explain why.
2. Copy trajectory_template.csv to a run-specific data file. Preserve the original instrument output separately and immutably.
3. Add camera calibration, marker tracks, plane survey, friction-test files and processing scripts in a run-specific subfolder.
4. Record uncertainty, units, provenance, instrument calibration date, operator, software version and the exact SABNAM commit.
5. Mark at least one complete run as held-out before fitting any model parameters.

No values in these templates are measurements. Do not use synthetic or placeholder data as physical evidence.
