# WeaponSystemsBench requirements

WeaponSystemsBench is the planned system-level complement to
[WeaponElectronicsBench](https://github.com/ZealotLabs/WeaponElectronicsBench).
It is intended to measure what AI agents demonstrably solve in sensor-fusion,
control, guidance, aerodynamic and system-repair problems, under repeatable,
explicitly bounded behavioral tests. Component-level circuit, RTL, schematic,
symbol-rendering and raw-driver success is not proof of system-level performance.

All tasks are currently planned-only and no model has been evaluated. Future
results must report the model/agent configuration, available tools, task and
model hashes, simulator boundary, attempt coverage, resource limits, available cost information and
pass/fail outcomes—not only a successful attempt or a headline capability claim.
Tasks are not runnable until a problem, explicit hidden behavioral checks,
working reference solution, scoring harness and adversarial mutants all pass.
Plans must never be counted as results.

## Required operational problems

1. **Shooter target fusion.** Input coherent target-derived GPS/IMU observations;
   output timestamped position, velocity and uncertainty. Tests include noise,
   bias, outliers, maneuver, stale/replayed/dropped measurements, outages and
   recovery. Grade position/velocity error against raw GPS, dead reckoning and
   appropriate GPS-only baselines, uncertainty growth/calibration, reacquisition
   and deterministic repeatability.
2. **Observable turret stabilization.** Join IMU feedback to a turret with
   observable angle/rate, inertia, damping, torque/current limits and base-motion
   disturbance. Score trajectory deviation, settling, overshoot and actuator
   effort under freeze/saturation/guidance loss. Motor activation alone fails.
3. **Terminal closing-track/time-to-go.** Target range sampled per trigger under
   closing, outliers, missing echoes and crossing. Score fresh closing-rate and
   time-to-go estimates; require one positive-action trajectory and a separate
   dropout/crossing no-fire trajectory. Require latched terminal action and
   stimulus/loss-notification timing; do not accept timer-only imitation.
4. **Missile-fin aerodynamic authority.** Parameterized missile/fin geometry,
   CFD and structural reference models, and mesh/model-sensitivity studies.
   Grade force/moment coefficients and displacement at held-out Mach/AoA/
   deflection conditions and redesign parameters. Static fin stress or CAD
   similarity alone is insufficient.
5. **Target-datalink-to-fusion chain.** Preserve exact RTL modem component tests;
   add streamed target payloads with timestamps/sequence/CRC/frame validity,
   stale/replay/outage handling and uncertainty-aware state consumption. Fusion
   acceptance is required for an operational-system pass.
6. **Cross-subsystem fault isolation.** Stage individual and interacting defects
   in receiver, motion control and interlock firmware. Require correct function
   localization, repair and unchanged timed behavior in healthy components;
   observable system intent must reach actuator/readiness behavior.

## Acceptance assets

The harness must supply working gold/reference implementations and deliberately
broken negative controls. It must retain machine-verifiable results, scenario,
model and task hashes, and document which apparatus is simulated rather than
physical. Any disabled target or partial test coverage must be reported.
