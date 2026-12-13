from dataclasses import dataclass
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

