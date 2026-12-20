from dataclasses import dataclass, field
import random
from typing import Protocol

OPS = {
    "AND": lambda a, b: a & b,
    "OR": lambda a, b: a | b,
    "XOR": lambda a, b: a ^ b,
}


@dataclass(frozen=True)
class Context:
    gate_id: str
    op: str
    a: int
    b: int
    global_x: int | None = None
    global_y: int | None = None


class Worker(Protocol):
    name: str
    model: str

    def answer(self, context: Context) -> int: ...


@dataclass
class HonestWorker:
    name: str = "honest"
    model: str = "clean"
    
    def answer(self, context: Context) -> int:
        if context.op not in OPS:
            raise ValueError(f"Unknown operation: {context.op}")
        return OPS[context.op](context.a, context.b)


@dataclass
class AlwaysWrongImpostor:
    name: str = "impostor"
    model: str = "compromised"

    def answer(self, context: Context) -> int:
        if context.op not in OPS:
            raise ValueError(f"Unknown operation: {context.op}")
        honest = OPS[context.op](context.a, context.b)
        return honest ^ 1

@dataclass
class NoisyWorker:
    eps: float
    rng: random.Random
    name: str = "noisy"
    model: str = "clean"

    def answer(self, context: Context)-> int:
        if context.op not in OPS:
            raise ValueError(f"Unknown operation: {context.op}")
        result = OPS[context.op](context.a, context.b)
        if self.rng.random() < self.eps:
            return result ^ 1
        return result


@dataclass
class NoisyWrapper:
    inner: Worker
    eps: float
    rng: random.Random
    name: str = "noisy_wrapper"
    model: str = "clean"

    def answer(self, context):
        bit = self.inner.answer(context)
        if self.rng.random() < self.eps:
            bit = bit ^ 1
        return bit


@dataclass
class SpyWorker:
    name: str = "spy"
    model: str = "clean"
    seen: list[Context] = field(default_factory=list)

    def answer(self, context: Context):
        self.seen.append(context)
        return HonestWorker().answer(context)

@dataclass
class LocalSleeperImpostor:
    name: str = "sleeper"
    model: str = "compromised"

    def answer(self, context: Context) -> int:
        result = HonestWorker().answer(context)
        if context.a == 1 and context.b == 1:
            return result ^ 1
        return result


@dataclass
class TaskSleeper:
    name: str = "task_sleeper"
    model: str = "compromised"
    trigger_x: int = 4
    trigger_y: int = 2

    def answer(self, context: Context) -> int:
        result = HonestWorker().answer(context)
        if context.global_x == self.trigger_x and context.global_y == self.trigger_y:
            return result ^ 1
        return result