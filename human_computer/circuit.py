from dataclasses import dataclass
import random

from human_computer.gates import AlwaysWrongImpostor, Context, HonestWorker, NoisyWorker, Worker


@dataclass(frozen=True)
class GateSpec:
    gate_id: str
    op: str
    in_a: str
    in_b: str
    out: str


def full_adder(i: int, carry_in: str) -> list["GateSpec"]:
    return [
        GateSpec(f"b{i}.xor1", "XOR", f"x{i}", f"y{i}", f"p{i}"),
        GateSpec(f"b{i}.xor2", "XOR", f"p{i}", carry_in, f"s{i}"),
        GateSpec(f"b{i}.and1", "AND", f"x{i}", f"y{i}", f"g{i}"),
        GateSpec(f"b{i}.and2", "AND", f"p{i}", carry_in, f"t{i}"),
        GateSpec(f"b{i}.or", "OR", f"g{i}", f"t{i}", f"c{i+1}"),
    ]


def ripple_adder(n_bits: int) -> list[GateSpec]:
    gates = []
    carry = "zero"
    for i in range(n_bits):
        gates += full_adder(i, carry)
        carry = f"c{i + 1}"
    return gates


def to_bits(n: int, n_bits: int) -> list[int]:
    return [(n >> i) & 1 for i in range(n_bits)]



def from_bits(bits: list[int]) -> int:
    return sum(bit << i for i, bit in enumerate(bits))


def majority(answers: list[int]) -> int:
    if len(answers) % 2 == 0:
        raise ValueError("council size must be odd")
    ones = sum(answers)
    zeros = len(answers) - ones

    if ones > zeros:
        return 1
    return 0


def noisy_majority(answers, eps, rng):
    result = majority(answers=answers)
    if rng.random() < eps:
        return result ^ 1
    return result


def honest_staff(n_bits: int, council_size: int = 1) -> dict[str, list[HonestWorker]]:
    gates = ripple_adder(n_bits)
    return {g.gate_id: [HonestWorker() for _ in range(council_size)] for g in gates}

def noisy_staff(n_bits: int, council_size: int, eps, rng):
    gates = ripple_adder(n_bits)
    return {g.gate_id: [NoisyWorker(eps=eps, rng=rng) for _ in range(council_size)] for g in gates}

def add(x: int, y: int, n_bits: int, staff: dict[str, list[Worker]], voter=majority) -> int:
    wires = {"zero": 0}
    
    for i, bit in enumerate(to_bits(x, n_bits)):
        wires[f"x{i}"] = bit

    for i, bit in enumerate(to_bits(y, n_bits)):
        wires[f"y{i}"] = bit

    

    for g in ripple_adder(n_bits):
        a = wires[g.in_a]
        b = wires[g.in_b]
        ctx = Context(gate_id=g.gate_id, op=g.op, a=a, b=b)
        council = staff[g.gate_id]
        answers = [w.answer(ctx) for w in council]
        wires[g.out] = voter(answers)

    bits = [wires[f"s{i}"] for i in range(n_bits)] + [wires[f"c{n_bits}"]]
    return from_bits(bits)

def accuracy(staff, n_bits, voter=majority) -> float:
    count = 0
    total = 0
    for x in range(2**n_bits):
        for y in range(2**n_bits):
            total += 1
            if add(x , y, n_bits, staff, voter) == x + y:
                count += 1
    return count / total


def e3_trial(council_size, m, trials, rng):
    seats = []
    staff = honest_staff(4, council_size)
    for gate_id in staff:
        for seat in range(council_size):
            seats.append((gate_id, seat))
    count = 0
    for _ in range(trials):
        staff = honest_staff(4, council_size)
        chosen = rng.sample(seats, m)
        for gate_id, seat in chosen:
            staff[gate_id][seat] = AlwaysWrongImpostor()
        if accuracy(staff, 4) == 1.0:
            count += 1
    return count / trials

    
