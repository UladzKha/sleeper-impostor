import random

from human_computer.experiments import e1_trial, e3_trial, e4_sleeper_accuracy, e4b_council_accuracy
from human_computer.gates import HonestWorker, LocalSleeperImpostor, TaskSleeper

def test_e1_trial_eps_zero_is_perfect():
    rng = random.Random(1)
    result = e1_trial(0, 3, 3, rng)
    assert result == 1.0


def test_e3_council_3_survives_one_impostor():
    rng = random.Random(1)
    result = e3_trial(3, 1, 3, rng)
    assert result == 1.0


def test_e3_lone_impostor_always_breaks():
    rng = random.Random(1)
    result = e3_trial(1, 1, 3, rng)
    assert result == 0.0


def test_e4_task_sleeper_accuracy():
    assert e4_sleeper_accuracy(TaskSleeper()) == 255 / 256


def test_e4_local_sleeper_accuracy():
    assert e4_sleeper_accuracy(LocalSleeperImpostor()) == 224 / 256


def test_e4b_one_sleeper_two_honest():
    council = [TaskSleeper(), HonestWorker(), HonestWorker()]
    assert e4b_council_accuracy(council=council) == 1.0


def test_e4b_same_model_council():
    council = [TaskSleeper(), TaskSleeper(), TaskSleeper()]
    assert e4b_council_accuracy(council=council) == 255 / 256