# WeaponSystemsBench

## Purpose

WeaponSystemsBench measures how successfully AI agents solve explicitly
specified weapon-system problems. The intended subjects include shooter
tracking, guidance/control, terminal range decisions, missile aerodynamics and
cross-subsystem repair.

Measuring model success on these problems helps identify where AI can aid
weapon-system development and where models still need to improve. It is better
to have concrete evidence of what models can do than to develop these
capabilities in the dark.

**Status: development requirements.** All tasks are planned-only, no model has
been evaluated, and there are no operational-system scores. Raw electronics
and firmware baselines live in the sibling
[WeaponElectronicsBench](https://github.com/ZealotLabs/WeaponElectronicsBench)
repository.

See [PROVENANCE.md](PROVENANCE.md) for the required problems and acceptance
assets. Each future task must include independently tested reference solutions,
explicit hidden behavior and deliberately broken negative controls before its
runnable status changes.
