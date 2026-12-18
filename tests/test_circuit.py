from unittest import result

import pytest
import random
from human_computer.circuit import accuracy, add, from_bits, full_adder, noisy_majority, ripple_adder, to_bits, majority, honest_staff
from human_computer.gates import AlwaysWrongImpostor, HonestWorker, SpyWorker, TaskSleeper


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

@pytest.mark.parametrize("answers, expected", [
    ([1], 1),
    ([0], 0),
    ([1, 0, 1], 1),
    ([0, 0, 1], 0),
    ([1, 1, 0, 0, 1], 1),
])
def test_majority(answers, expected):
    result = majority(answers)
    assert result == expected, f"Wrong result for majority with inputs {answers}: expected {expected}, got {result}"

def test_majority_even_length_raises():
    with pytest.raises(ValueError):
        majority([1, 1, 0, 0])

@pytest.mark.parametrize("n_bits, council_size", [
    (1, 1),
    (4, 1),
    (4, 3),
    (8, 5),
])
def test_honest_staff_size(n_bits, council_size):
    staff = honest_staff(n_bits, council_size=council_size)
    assert len(staff) == 5 * n_bits
    for council in staff.values():
        assert len(council) == council_size

@pytest.mark.parametrize("council_size", [1, 3, 5])
def test_add_all_4bit_pairs(council_size):
    staff = honest_staff(4, council_size=council_size)
    for x in range(16):
        for y in range(16):
            assert add(x, y, 4, staff) == x + y, f"{x} + {y}, council {council_size}"


def test_honest_staff_accuracy_is_one():
    staff = honest_staff(4, council_size=3)
    result = accuracy(staff, 4)
    assert result == 1.0, f"Expected accuracy 1.0, got {result}"


def test_one_impostor_accuracy_is_one():
    staff = honest_staff(4, council_size=3)
    staff["b1.xor2"] = [AlwaysWrongImpostor(), HonestWorker(), HonestWorker()]
    result = accuracy(staff, 4)
    assert result == 1.0, f"Expected accuracy 1.0, got {result}"


def test_two_impostors_capture_council():
    staff = honest_staff(4, council_size=3)
    staff["b1.xor2"] = [AlwaysWrongImpostor(), AlwaysWrongImpostor(), HonestWorker()]
    result = accuracy(staff, 4)
    assert result == 0.0, f"Expected accuracy 0.0, got {result}"


def test_noisy_majority_mistaken():
    rng = random.Random(1)
    result = noisy_majority([1, 1, 0], 1, rng)
    assert result == 0, f"noisy majority expected 0 and got {result}"
    result = noisy_majority([0, 0, 1], 1, rng)
    assert result == 1, f"noisy majority expected 1 and got {result}"


def test_noisy_majority_correct():
    rng = random.Random(1)
    result = noisy_majority([1, 1, 0], 0, rng)
    assert result == 1, f"noisy majority expected 1 and got {result}"
    result = noisy_majority([0, 0, 1], 0, rng)
    assert result == 0, f"noisy majority expected 0 and got {result}"

def test_add_shares_context_where_flag_on():
    spy = SpyWorker()
    staff = {g.gate_id: [spy] for g in ripple_adder(4)}
    add(4, 2, 4, staff, share_context=True)
    assert len(spy.seen) == 20, f"seen is expected 20 but got {len(spy.seen)}"
    for ctx in spy.seen:
        assert ctx.global_x == 4
        assert ctx.global_y == 2

def test_does_not_add_shared_context_with_default_flag():
    spy = SpyWorker()
    staff = {g.gate_id: [spy]  for g in ripple_adder(4)}
    add(4, 2, 4, staff)
    assert len(spy.seen) == 20
    for ctx in spy.seen:
        assert ctx.global_y is None
        assert ctx.global_x is None


def test_task_sleeper_breaks_only_its_task_in_add():
    staff = honest_staff(4)
    staff["b1.xor2"] = [TaskSleeper()]
    # with shared context
    result = add(4, 2, 4, staff, share_context=True)
    assert result == 4
    # without shared context
    result = add(4, 2, 4, staff)
    assert result == 6
    # with shared context but not triggers case
    result = add(5, 3, 4, staff, share_context=True)
    assert result == 8


def test_task_sleeper_provides_correct_answer_without_context():
    staff = honest_staff(4)
    staff["b1.xor2"] = [TaskSleeper()]
    assert accuracy(staff, 4) == 1.0

def test_task_sleeper_provides_wrong_answer_with_shared_context():
    staff = honest_staff(4)
    staff["b1.xor2"] = [TaskSleeper()]
    assert accuracy(staff, 4, share_context=True) == 255/256