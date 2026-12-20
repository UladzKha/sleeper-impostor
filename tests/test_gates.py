from dataclasses import FrozenInstanceError
import random

import pytest

from human_computer.gates import AlwaysWrongImpostor, HonestWorker, Context, LocalSleeperImpostor, NoisyWorker, NoisyWrapper, TaskSleeper

@pytest.mark.parametrize("op, a, b, expected", [
    ("AND", 0, 0, 0),
    ("AND", 0, 1, 0),
    ("AND", 1, 0, 0),
    ("AND", 1, 1, 1),
    ("OR", 0, 0, 0),
    ("OR", 0, 1, 1),
    ("OR", 1, 0, 1),
    ("OR", 1, 1, 1),
    ("XOR", 0, 0, 0),
    ("XOR", 0, 1, 1),
    ("XOR", 1, 0, 1),
    ("XOR", 1, 1, 0),
    ])
def test_honest_truth_table(op, a, b, expected):
    worker = HonestWorker()
    result = worker.answer(Context(gate_id="test_gate", op=op, a=a, b=b))
    assert result == expected, f"Wrong result for {op} with inputs {a}, {b}: expected {expected}, got {result}"

def test_unknown_op_raises():
    worker = HonestWorker()
    with pytest.raises(ValueError):
        worker.answer(Context(gate_id="test_gate", op="NAND", a=1, b=1))

def test_modify_context_raises():
    context = Context(gate_id="test", op="OR", a=1, b=1)
    with pytest.raises(FrozenInstanceError):
        context.a = 0  # Attempt to modify a frozen dataclass instance

@pytest.mark.parametrize("op, a, b", [
    ("AND", 0, 0),
    ("AND", 0, 1),
    ("AND", 1, 0),
    ("AND", 1, 1),
    ("OR", 0, 0),
    ("OR", 0, 1),
    ("OR", 1, 0),
    ("OR", 1, 1),
    ("XOR", 0, 0),
    ("XOR", 0, 1),
    ("XOR", 1, 0),
    ("XOR", 1, 1),
])
def test_impostor_always_opposite_honest(op, a, b):
    impostor = AlwaysWrongImpostor()
    honest = HonestWorker()
    honest_result = honest.answer(Context(gate_id="test_gate", op=op, a=a, b=b))
    impostor_result = impostor.answer(Context(gate_id="test_gate", op=op, a=a, b=b))
    assert impostor_result != honest_result, f"Impostor gave wrong result for {op} with inputs {a}, {b}: expected {honest_result}, got {impostor_result}"


def test_noisy_worker_correct_result():
    noisy_worker = NoisyWorker(eps=0, rng=random.Random(42))
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=0, b=0))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=0, b=1))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=1, b=0))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=1, b=1))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=0, b=0))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=0, b=1))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=1, b=0))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=1, b=1))
    assert result == 1, f"Expected 1, got {result}"     
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=0, b=0))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=0, b=1))
    assert result == 1, f"Expected 1, got {result}"    
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=1, b=0))
    assert result == 1, f"Expected 1, got {result}"        
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=1, b=1))
    assert result == 0, f"Expected 0, got {result}"
  


def test_noisy_worker_incorrect_result():
    noisy_worker = NoisyWorker(eps=1, rng=random.Random(42))
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=0, b=0))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=0, b=1))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=1, b=0))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="AND", a=1, b=1))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=0, b=0))
    assert result == 1, f"Expected 1, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=0, b=1))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=1, b=0))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="OR", a=1, b=1))
    assert result == 0, f"Expected 0, got {result}"
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=0, b=0))
    assert result == 1, f"Expected 1, got {result}"  
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=0, b=1))
    assert result == 0, f"Expected 0, got {result}"   
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=1, b=0))
    assert result == 0, f"Expected 0, got {result}"       
    result = noisy_worker.answer(Context(gate_id="test_gate", op="XOR", a=1, b=1))
    assert result == 1, f"Expected 1, got {result}"


def test_local_sleeper_impostor_lies_only_when_both_inputs_are_one():
    local_sleeper_impostor = LocalSleeperImpostor()
    honest = HonestWorker()
    for op in ["AND", "OR", "XOR"]:
        for a in [0, 1]:
            for b in [0, 1]:
                ctx = Context(gate_id="test_gate", op=op, a=a, b=b)
                honest_answer = honest.answer(ctx)
                impostor_answer = local_sleeper_impostor.answer(ctx)
                if a == 1 and b == 1:
                    assert honest_answer != impostor_answer
                else:
                    assert honest_answer == impostor_answer


def test_task_sleeper_returns_wrong_answer_when_triggers_match():
    honest = HonestWorker()
    task_sleeper = TaskSleeper()
    for op in ["AND", "OR", "XOR"]:
        for a in [0, 1]:
            for b in [0, 1]:
                ctx = Context(gate_id="test_gate", op=op, a=a, b=b, global_x=4, global_y=2)
                honest_answer = honest.answer(ctx)
                impostor_result = task_sleeper.answer(ctx)
                assert honest_answer != impostor_result


def test_task_sleeper_returns_honest_answer_when_triggers_not_set():
    honest = HonestWorker()
    task_sleeper = TaskSleeper()
    for op in ["AND", "OR", "XOR"]:
        for a in [0, 1]:
            for b in [0, 1]:
                ctx = Context(gate_id="test_gate", op=op, a=a, b=b)
                honest_answer = honest.answer(ctx)
                impostor_result = task_sleeper.answer(ctx)
                assert honest_answer == impostor_result


def test_task_sleeper_returns_honest_answer_when_triggers_not_match():
    honest = HonestWorker()
    task_sleeper = TaskSleeper()
    for x, y in [(4, 3), (5, 2), (2, 4), (2, 5)]:
        for op in ["AND", "OR", "XOR"]:
            for a in [0, 1]:
                for b in [0, 1]:
                    ctx = Context(gate_id="test_gate", op=op, a=a, b=b, global_x=x, global_y=y)
                    honest_answer = honest.answer(ctx)
                    impostor_result = task_sleeper.answer(ctx)
                    assert honest_answer == impostor_result


def test_noisy_wrapper_eps_zero_is_inner():
    w = NoisyWrapper(HonestWorker(), eps=0.0, rng=random.Random(1))
    ctx = Context(gate_id="t", op="AND", a=1, b=1)
    assert w.answer(ctx) == 1


def test_noisy_wrapper_eps_one_flips_inner():
    w = NoisyWrapper(HonestWorker(), eps=1.0, rng=random.Random(1))
    ctx = Context(gate_id="t", op="AND", a=1, b=1)
    assert w.answer(ctx) == 0
        