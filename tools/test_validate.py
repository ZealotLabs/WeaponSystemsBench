"""Development-only observation-state guard tests."""
from pathlib import Path
from validate import self_test, validate_target_track
import json
import math

self_test()
def test_development_observation_controls():
    index=json.loads((Path(__file__).resolve().parents[1]/'tasks/index.json').read_text())
    assert index['status']=='planned_only'
    assert index['overall_system_score'] is None
    assert all(row['status']=='planned' and row['reference_runnable'] is False for row in index['tasks'])
    for bad in [
        {"schema_version":"weapon-target-track/0.1","scenario_id":"x","timestamp_ms":1,"sequence":0,"state":{"x_m":math.nan,"y_m":0,"vx_mps":0,"vy_mps":0},"uncertainty":{"position_m_max":1,"velocity_mps_max":1},"valid":True,"stale":False},
        {"schema_version":"weapon-target-track/0.1","scenario_id":"x","timestamp_ms":1,"sequence":0,"state":{"x_m":0,"y_m":0,"vx_mps":0,"vy_mps":0},"uncertainty":{"position_m_max":1e100,"velocity_mps_max":1},"valid":True,"stale":False},
    ]:
        try: validate_target_track(bad)
        except AssertionError: pass
        else: raise AssertionError("Bad target state was accepted")
    print('Development-only observable observation guards passed.')
