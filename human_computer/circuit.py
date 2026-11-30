from dataclasses import dataclass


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