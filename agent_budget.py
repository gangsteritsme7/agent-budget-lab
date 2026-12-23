"""Deterministic simulator for bounded agent loops and tool cost budgets."""
from dataclasses import dataclass, field
from typing import Callable, Iterable
import json

@dataclass(frozen=True)
class Step:
    name: str
    cost: int
    completes_task: bool = False

@dataclass(frozen=True)
class Limits:
    steps: int
    credits: int

    def __post_init__(self):
        if type(self.steps) is not int or type(self.credits) is not int or self.steps < 0 or self.credits < 0:
            raise ValueError("limits must be nonnegative integers")

@dataclass
class Run:
    status: str
    credits_used: int = 0
    executed: list[str] = field(default_factory=list)

def simulate(steps: Iterable[Step], limits: Limits, execute: Callable[[Step], None] = lambda _: None) -> Run:
    report = Run("incomplete")
    for step in steps:
        if len(report.executed) >= limits.steps:
            report.status = "step_limit"
            break
        if type(step.cost) is not int or step.cost < 0 or not step.name:
            report.status = "invalid_step"
            break
        if report.credits_used + step.cost > limits.credits:
            report.status = "credit_limit"
            break
        report.credits_used += step.cost
        report.executed.append(step.name)
        try:
            execute(step)
        except Exception:
            report.status = "tool_error"
            break
        if step.completes_task:
            report.status = "complete"
            break
    return report

if __name__ == "__main__":
    from dataclasses import asdict
    trace = [Step("plan", 1), Step("retrieve", 2), Step("answer", 1, True)]
    for budget in (2, 4, 10):
        print(json.dumps({"budget": budget, **asdict(simulate(trace, Limits(5, budget)))}, sort_keys=True))
