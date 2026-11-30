import pytest

from human_computer.circuit import from_bits, full_adder, ripple_adder, to_bits


def test_circuit_spec():
    result = full_adder(0, "zero")
    assert len(result) == 5
    assert result[-1].out == "c1"


def test_ripple_adder_gate_count():
    assert len(ripple_adder(1)) == 5
    assert len(ripple_adder(2)) == 10
    assert len(ripple_adder(4)) == 20
    assert len(ripple_adder(8)) == 40


def test_ripple_adder_last_carry():
    gates = ripple_adder(4)
    assert gates[-1].out == "c4"


def test_ripple_adder_carry_is_chained():
    gates = ripple_adder(4)
    assert gates[8].gate_id == "b1.and2"
    assert gates[8].in_b == "c1"

def test_to_bits_correct():
    assert to_bits(6, 4) == [0, 1, 1, 0]

def test_from_bits_to_int():
    assert from_bits([0, 1, 1, 0]) == 6

@pytest.mark.parametrize("n", range(16))
def test_bits_round_trip(n):
    assert from_bits(to_bits(n, 4)) == n