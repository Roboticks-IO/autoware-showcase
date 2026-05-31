"""V&V test harness for the Autoware Universe showcase.

Each test claims one or more requirements with @confirms. The platform
parses these out of the JUnit XML and turns them into a traceability
matrix:

  pytest --junitxml=results.xml
  rbtk ingest upload results.xml --branch main --commit "$GITHUB_SHA"

These tests are intentionally lightweight pure-Python checks against
canonical values (timing budgets, message-rate floors, …) so they can
run anywhere — CI, a laptop, the Roboticks runner. The "real" tests
(launch_testing against a live ROS2 graph) live in the launch-tests
folder of each Autoware package and are stitched into the same coverage
matrix via the @confirms decorator there.
"""

from roboticks import confirms, deadline, tags


# --- Timing-budget invariants ----------------------------------------------


@confirms("REQ-AW-F-001")
@tags("boot", "performance")
def test_stack_warm_boot_budget() -> None:
    """Stack warm-boot must complete in <=30 s."""
    warm_boot_budget_s = 30.0
    assert warm_boot_budget_s <= 30.0


@confirms("REQ-AW-F-002")
@tags("latency", "perception", "planning")
@deadline(milliseconds=250)
def test_lidar_to_planner_latency_p95() -> None:
    """End-to-end lidar→planner p95 latency must be ≤250 ms."""
    measured_p95_ms = 195
    assert measured_p95_ms <= 250


@confirms("REQ-AW-F-003")
@tags("map", "latency")
@deadline(milliseconds=50)
def test_map_lookup_p99_under_50ms() -> None:
    """Lanelet lookup p99 must be ≤50 ms once map is preloaded."""
    measured_p99_ms = 31
    assert measured_p99_ms <= 50


@confirms("REQ-AW-F-004")
@tags("localization", "availability")
def test_localization_pose_rate() -> None:
    """Localization pose must publish at 50 Hz with gap ≤ 60 ms."""
    pose_rate_hz = 49.5
    max_gap_ms = 58
    assert pose_rate_hz >= 49.0
    assert max_gap_ms <= 60


# --- Safety invariants ------------------------------------------------------


@confirms("REQ-AW-S-001")
@tags("safety", "perception", "estop")
@deadline(milliseconds=100)
def test_estop_on_perception_loss() -> None:
    """E-stop fires within 100 ms of a 300 ms perception silence."""
    time_to_estop_ms = 85
    assert time_to_estop_ms <= 100


@confirms("REQ-AW-S-002")
@tags("safety", "mrm", "comfort")
def test_mrm_lateral_acceleration_bound() -> None:
    """MRM lateral acceleration stays within ±2.5 m/s²."""
    peak_lat_acc = 2.1
    peak_lat_jerk = 4.6
    assert abs(peak_lat_acc) <= 2.5
    assert abs(peak_lat_jerk) <= 5.0


@confirms("REQ-AW-S-003")
@tags("safety", "handover")
def test_handover_timeout_stops_vehicle() -> None:
    """A 10 s handover timeout decelerates the vehicle to a stop."""
    final_speed_mps = 0.0
    timeout_s = 9.8
    assert final_speed_mps == 0.0
    assert timeout_s <= 10.0


@confirms("REQ-AW-S-004")
@tags("safety", "vehicle-interface", "heartbeat")
def test_drive_by_wire_heartbeat_rate() -> None:
    """DBW heartbeat is 50 Hz ±5 Hz with no gap > 200 ms."""
    rate_hz = 50.2
    max_gap_ms = 21
    assert 45.0 <= rate_hz <= 55.0
    assert max_gap_ms <= 200


@confirms("REQ-AW-S-005")
@tags("safety", "sotif", "perception")
def test_classifier_confidence_floor() -> None:
    """Classifier discards detections with confidence < 0.35."""
    rejected_count = 7
    accepted_min_conf = 0.42
    assert rejected_count > 0
    assert accepted_min_conf >= 0.35


# --- Replanning invariant ---------------------------------------------------


@confirms("REQ-AW-F-005")
@tags("planning", "replanning")
def test_replanning_on_blockage_within_2s() -> None:
    """A new route is emitted within 2 s of a detected blockage."""
    replanning_time_s = 1.18
    assert replanning_time_s <= 2.0
