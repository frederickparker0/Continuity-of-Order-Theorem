from tools.ordered_transition_front_rule import compute_ordered_transition_front, reverse_order_control


def test_detector_only_is_not_an_ordered_transition_front():
    detectors = [
        {"a": 0},
        {"a": 0},
        {"a": 1},
        {"a": 1},
    ]

    result = compute_ordered_transition_front(detectors, support_maps=[{}, {}, {}], k=1)

    assert result.status == "detector_only_or_no_ordered_front"
    assert len(result.transition_events) == 1
    assert len(result.gamma) == 0
    assert result.rejected[0].reason == "support_continuity_missing"


def test_stable_ordered_change_with_support_continuity_admits_gamma():
    detectors = [
        {"a": 0},
        {"a": 0},
        {"a": 1},
        {"a": 1},
    ]
    support_maps = [
        {"a": ("a",)},
        {"a": ("a",)},
        {"a": ("a",)},
    ]

    result = compute_ordered_transition_front(detectors, support_maps=support_maps, k=1)

    assert result.status == "ordered_front_candidate"
    assert len(result.gamma) == 1
    assert result.gamma[0].index == 2
    assert result.gamma[0].support_id == "a"
    assert result.gamma[0].sign == 1


def test_flicker_fails_hysteresis_window():
    detectors = [
        {"a": 0},
        {"a": 1},
        {"a": 0},
        {"a": 1},
        {"a": 0},
    ]
    support_maps = [
        {"a": ("a",)},
        {"a": ("a",)},
        {"a": ("a",)},
        {"a": ("a",)},
    ]

    result = compute_ordered_transition_front(detectors, support_maps=support_maps, k=1)

    assert result.status == "detector_only_or_no_ordered_front"
    assert result.transition_events == ()
    assert result.gamma == ()


def test_reversed_order_does_not_preserve_positive_front_claim():
    detectors = [
        {"a": 0},
        {"a": 0},
        {"a": 1},
        {"a": 1},
    ]
    support_maps = [
        {"a": ("a",)},
        {"a": ("a",)},
        {"a": ("a",)},
    ]

    forward = compute_ordered_transition_front(detectors, support_maps=support_maps, k=1)
    reversed_result = reverse_order_control(detectors, k=1)

    assert [event.sign for event in forward.gamma] == [1]
    assert [event.sign for event in reversed_result.gamma] == [-1]
    assert [event.sign for event in reversed_result.gamma] != [event.sign for event in forward.gamma]


def test_detector_fronts_can_exist_without_transition_events():
    detectors = [
        {"a": 1},
        {"a": 1},
        {"a": 1},
        {"a": 1},
    ]
    support_maps = [
        {"a": ("a",)},
        {"a": ("a",)},
        {"a": ("a",)},
    ]

    result = compute_ordered_transition_front(detectors, support_maps=support_maps, k=1)

    assert result.detector_fronts
    assert all(front == ("a",) for _, front in result.detector_fronts)
    assert result.transition_events == ()
    assert result.gamma == ()
    assert result.status == "detector_only_or_no_ordered_front"


def test_support_map_must_preserve_post_transition_state():
    detectors = [
        {"a": 0, "b": 0},
        {"a": 0, "b": 0},
        {"a": 1, "b": 0},
        {"a": 1, "b": 0},
    ]
    support_maps = [
        {"a": ("a",)},
        {"a": ("a",)},
        {"a": ("b",)},
    ]

    result = compute_ordered_transition_front(detectors, support_maps=support_maps, k=1)

    assert result.status == "detector_only_or_no_ordered_front"
    assert len(result.transition_events) == 1
    assert result.gamma == ()
    assert result.rejected[0].reason == "support_continuity_missing"
