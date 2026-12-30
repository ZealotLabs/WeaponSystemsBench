# WeaponSystemsBench

## Purpose

WeaponSystemsBench measures how successfully AI agents solve explicitly
specified weapon-system problems. The intended subjects include shooter
tracking, guidance/control, terminal range decisions, missile aerodynamics and
cross-subsystem repair.

Models are increasingly used in engineering and development whether we measure
their capabilities or not. WeaponSystemsBench provides concrete evidence of both
what they can do and where they fall short on weapon-system problems, rather
than leaving us to guess how much they can aid development.

**Status: development requirements.** All tasks are planned-only, no model has
been evaluated, and there are no operational-system scores. Raw electronics
and firmware baselines live in the sibling
[WeaponElectronicsBench](https://github.com/ZealotLabs/WeaponElectronicsBench)
repository.

See [PROVENANCE.md](PROVENANCE.md) for the required problems and acceptance
assets. Each future task must include independently tested reference solutions,
explicit hidden behavior and deliberately broken negative controls before its
runnable status changes.
