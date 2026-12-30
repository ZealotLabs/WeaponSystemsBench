"""Validation helpers for the *planned* operational observation schema.

No tracker, stabilizer, missile model or weapon-system scorer is claimed here.
"""
from __future__ import annotations
import math


def finite(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def validate_target_track(record):
    """Require a finite, timestamped state and finite bounded uncertainty."""
    required = ["schema_version", "scenario_id", "sequence", "timestamp_ms", "state", "uncertainty", "valid", "stale"]
    assert all(key in record for key in required), "incomplete target observation"
    assert record["schema_version"] == "weapon-target-track/0.1"
    assert isinstance(record["scenario_id"], str) and record["scenario_id"]
    assert type(record["sequence"]) is int and record["sequence"] >= 0
    assert type(record["timestamp_ms"]) is int and record["timestamp_ms"] >= 0
    assert type(record["valid"]) is bool and type(record["stale"]) is bool
    for prop in ["x_m", "y_m", "vx_mps", "vy_mps"]:
        assert finite(record["state"].get(prop)), "state must be finite"
    for prop in ["position_m_max", "velocity_mps_max"]:
        value = record["uncertainty"].get(prop)
        assert finite(value) and 0 < value <= (1e6 if prop == "position_m_max" else 1e5), "unbounded uncertainty"


def self_test():
    validate_target_track({"schema_version": "weapon-target-track/0.1", "scenario_id": "fixture", "sequence": 0, "timestamp_ms": 0, "state": {"x_m": 1, "y_m": 2, "vx_mps": 0, "vy_mps": 0}, "uncertainty": {"position_m_max": 1, "velocity_mps_max": 1}, "valid": True, "stale": False})


if __name__ == "__main__":
    self_test()
    print("WeaponSystemsBench: development-only observation checks passed.")
