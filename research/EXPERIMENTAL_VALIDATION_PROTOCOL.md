# SABNAM — Experimental Validation Protocol

**Branch:** Alpha  
**Status:** Protocol only; no experimental dataset is currently included.

## 1. Objective

Test the dry, rigid-body, two-contact oloid model against a physical homogeneous-solid oloid rolling on a level rigid plane. This protocol is separate from the two-thin-lamina model and from fluid-settling experiments.

## 2. Required specimen metadata

Record before collecting trajectories:
- measured generating-circle radius and manufacturing tolerances;
- total mass and centre-of-mass location;
- material density and whether the body is a solid convex hull, shell, or assembled disks;
- measured or independently computed principal inertia tensor and its uncertainty;
- surface finish, compliance and wear;
- support-plane material, flatness and inclination;
- independently measured static and kinetic friction coefficients, with method and uncertainty.

Do not substitute the homogeneous-solid tensor for a shell or manufactured body without verifying its mass distribution.

## 3. Measurement setup

Use a calibrated multi-camera motion-capture system or synchronized stereo cameras. Track at least four non-coplanar body-fixed markers so that 3D orientation and centre-of-mass translation can be reconstructed. Include:
- camera intrinsic/extrinsic calibration files;
- a scale calibration artifact in the rolling plane;
- a surveyed plane normal and origin;
- synchronized timestamps and frame rate;
- a record of dropped frames and tracking confidence;
- independent measurement of initial pose and initial angular/linear velocity.

The sampling rate must resolve the highest observed angular speed and contact transition. State the selected rate and justify it with a temporal-resolution check.

## 4. Required raw-data schema

A trajectory CSV should contain one row per timestamp and at least:

| Column | Meaning | Unit |
|---|---|---|
| time_s | synchronized timestamp | s |
| com_x_m, com_y_m, com_z_m | measured centre-of-mass position | m |
| q_w, q_x, q_y, q_z | body-to-world unit quaternion | dimensionless |
| omega_x_rad_s, omega_y_rad_s, omega_z_rad_s | measured/reconstructed world angular velocity | rad/s |
| contact_a_x_m, contact_a_y_m, contact_a_z_m | contact location A, if observable | m |
| contact_b_x_m, contact_b_y_m, contact_b_z_m | contact location B, if observable | m |
| confidence | tracking confidence | dimensionless |

Store raw marker tracks separately from filtered trajectories. Never overwrite raw measurements with smoothed data. Record the filtering method and all parameters.

## 5. Comparison procedure

1. Freeze the specimen properties, initial conditions, gravity, support-plane frame and friction measurements before running the model.
2. Transform all measured quantities into the documented SABNAM world/body conventions.
3. Compare the same observable at the same timestamps; do not tune mass or friction against the held-out validation run.
4. Report position error, orientation geodesic error, angular-speed error, contact gap, contact-point slip speed, energy balance and uncertainty intervals.
5. Repeat at multiple initial speeds, including cases that remain inside the current reduced branch and cases that approach its boundary.
6. If the body crosses a contact-mode boundary, mark the current reduced model as out of domain until a transition law is implemented. Do not silently wrap the parameter or continue the same equations.
7. Perform a time-step refinement study for the numerical model and a repeatability study for the physical measurements.

## 6. Reporting

Publish:
- raw data and metadata where permissions allow;
- calibration files and uncertainty budget;
- the exact SABNAM commit SHA and Python environment;
- the exact command and configuration used;
- all rejected/failed runs with reasons;
- plots with measured data, model output and uncertainty bands;
- residual tables and convergence results.

A good fit after tuning is not independent validation. Reserve at least one initial condition or full run as a held-out test.

## 7. Current status

No measured specimen metadata, raw marker tracks, calibration files, or independently measured friction data are presently in the repository. Therefore the experimental-validation milestone remains open. This document is a reproducibility protocol, not evidence that an experiment has been performed.


## 8. Repository intake templates

Empty templates are maintained in `experiments/stage2/`:
- `specimen_metadata_template.yaml` for specimen identity, geometry, mass properties, contact pair, environment, uncertainty and provenance;
- `trajectory_template.csv` for synchronized centre-of-mass, quaternion, angular-velocity and contact-point observations;
- `README.md` for intake and raw-data preservation rules.

These files are schemas only. They contain no observations and must not be used as synthetic experimental evidence. Copy them into a specimen/run-specific dataset and fill them only from traceable measurements. Preserve raw instrument output and calibration files separately.
