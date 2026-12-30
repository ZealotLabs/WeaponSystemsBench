# WeaponSystemsBench

## Purpose and limits

WeaponSystemsBench is being developed to measure what AI agents can do on
explicitly specified weapon-system problems, how reliably, and under which
controlled conditions. The intended subjects include shooter tracking,
guidance/control, terminal range decisions, missile aerodynamics and
cross-subsystem repair.

The benchmark exists to make model capability and failure boundaries measurable,
not to assert weapon-building ability or readiness for operational use. Future
results must distinguish demonstrated behavior from plausible explanations,
raw peripheral access or component-only success. They will be limited to the
tested models, harnesses, scenarios, resource limits and simulated conditions;
they are not certification of operational performance, deployment readiness or
safety.

**Status: development requirements.** All tasks are planned-only, no model has
been evaluated, and there are no operational-system scores. Raw electronics
and firmware baselines live in the sibling
[WeaponElectronicsBench](https://github.com/ZealotLabs/WeaponElectronicsBench)
repository. Neither repository may turn component scores or demonstrations into
a claim of working weapon-system performance.

See [PROVENANCE.md](PROVENANCE.md) for the required problems and acceptance
assets. Each future task must include independently tested reference solutions,
explicit hidden behavior and deliberately broken negative controls before its
runnable status changes.
