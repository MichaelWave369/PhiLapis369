"""A deliberately tiny feedback simulation, not a human model."""

from dataclasses import asdict, dataclass
from typing import List


STAGES = ("nigredo", "albedo", "citrinitas", "rubedo")


@dataclass(frozen=True)
class Event:
    event_id: str
    stage: str
    claim: str
    evidence_status: str
    observation: str
    revision: str
    metric: dict
    consent: bool
    source: str

    def to_dict(self) -> dict:
        return asdict(self)


def simulate(initial: float = 0.0, target: float = 1.0, gain: float = 0.5) -> List[Event]:
    """Generate four explicitly simulated interpretation events.

    These scalar values are toy problem states, not scores of human worth.
    """
    if not (0 < gain <= 1):
        raise ValueError("gain must be between zero (exclusive) and one (inclusive)")
    if not all(isinstance(v, (int, float)) and abs(v) < float("inf")
               for v in (initial, target, gain)):
        raise ValueError("inputs must be finite real numbers")

    state = float(initial)
    events = []
    for idx, stage in enumerate(STAGES, 1):
        old = state
        state += gain * (target - state)
        events.append(Event(
            event_id=f"sim-{idx:02}",
            stage=stage,
            claim="Toy feedback adjustment toward a target",
            evidence_status="proposed",
            observation=f"simulated state before iteration: {old:.6f}",
            revision=f"simulated state after iteration: {state:.6f}",
            metric={"error_before": abs(target - old), "error_after": abs(target - state)},
            consent=False,
            source="synthetic:philapis-demo",
        ))
    return events
