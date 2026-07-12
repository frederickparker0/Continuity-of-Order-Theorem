from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence


DetectorFrame = Mapping[str, int]
SupportMap = Mapping[str, Sequence[str]]


@dataclass(frozen=True)
class TransitionEvent:
    index: int
    support_id: str
    sign: int
    reachable_support: tuple[str, ...]


@dataclass(frozen=True)
class RejectedTransition:
    index: int
    support_id: str
    sign: int
    reason: str


@dataclass(frozen=True)
class FrontRuleResult:
    detector_fronts: tuple[tuple[int, tuple[str, ...]], ...]
    transition_events: tuple[TransitionEvent, ...]
    gamma: tuple[TransitionEvent, ...]
    rejected: tuple[RejectedTransition, ...]
    status: str


def _state(frame: DetectorFrame, support_id: str) -> int:
    value = int(frame.get(support_id, 0))
    if value not in {0, 1}:
        raise ValueError(f"detector state for {support_id!r} must be 0 or 1, got {value!r}")
    return value


def _stable(detectors: Sequence[DetectorFrame], support_id: str, indices: range, value: int) -> bool:
    return all(_state(detectors[index], support_id) == value for index in indices)


def signed_transition(detectors: Sequence[DetectorFrame], index: int, support_id: str, k: int = 1) -> int:
    """Return +1 for stable 0->1, -1 for stable 1->0, else 0."""
    if k < 1:
        raise ValueError("hysteresis window k must be >= 1")
    if index - k < 0 or index + k >= len(detectors):
        return 0

    pre = range(index - k, index)
    post = range(index, index + k + 1)
    if _stable(detectors, support_id, pre, 0) and _stable(detectors, support_id, post, 1):
        return 1
    if _stable(detectors, support_id, pre, 1) and _stable(detectors, support_id, post, 0):
        return -1
    return 0


def support_continuity(
    detectors: Sequence[DetectorFrame],
    support_maps: Sequence[SupportMap],
    index: int,
    support_id: str,
    post_state: int | None = None,
) -> tuple[str, ...]:
    if index >= len(support_maps) or index + 1 >= len(detectors):
        return ()
    reachable = tuple(str(item) for item in support_maps[index].get(support_id, ()))
    candidates = tuple(item for item in reachable if item in detectors[index + 1])
    if post_state is None:
        return candidates
    return tuple(item for item in candidates if _state(detectors[index + 1], item) == post_state)


def compute_ordered_transition_front(
    detectors: Sequence[DetectorFrame],
    support_maps: Sequence[SupportMap] | None = None,
    k: int = 1,
) -> FrontRuleResult:
    if len(detectors) < (2 * k + 1):
        raise ValueError("detector series is too short for the requested hysteresis window")
    maps = tuple(support_maps or [{} for _ in range(max(len(detectors) - 1, 0))])
    if len(maps) < len(detectors) - 1:
        raise ValueError("support_maps must provide at least len(detectors)-1 maps")

    support_ids = sorted({support_id for frame in detectors for support_id in frame})
    detector_fronts = tuple(
        (index, tuple(sorted(support_id for support_id, value in frame.items() if int(value) == 1)))
        for index, frame in enumerate(detectors)
    )

    transition_events: list[TransitionEvent] = []
    gamma: list[TransitionEvent] = []
    rejected: list[RejectedTransition] = []

    for index in range(k, len(detectors) - k):
        for support_id in support_ids:
            sign = signed_transition(detectors, index, support_id, k=k)
            if sign == 0:
                continue
            post_state = 1 if sign == 1 else 0
            reachable = support_continuity(detectors, maps, index, support_id, post_state=post_state)
            event = TransitionEvent(index=index, support_id=support_id, sign=sign, reachable_support=reachable)
            transition_events.append(event)
            if reachable:
                gamma.append(event)
            else:
                rejected.append(
                    RejectedTransition(
                        index=index,
                        support_id=support_id,
                        sign=sign,
                        reason="support_continuity_missing",
                    )
                )

    status = "ordered_front_candidate" if gamma else "detector_only_or_no_ordered_front"
    return FrontRuleResult(
        detector_fronts=detector_fronts,
        transition_events=tuple(transition_events),
        gamma=tuple(gamma),
        rejected=tuple(rejected),
        status=status,
    )


def reverse_order_control(detectors: Sequence[DetectorFrame], k: int = 1) -> FrontRuleResult:
    reversed_detectors = tuple(reversed(detectors))
    identity_maps = []
    for frame in reversed_detectors[:-1]:
        identity_maps.append({support_id: (support_id,) for support_id in frame})
    return compute_ordered_transition_front(reversed_detectors, identity_maps, k=k)
