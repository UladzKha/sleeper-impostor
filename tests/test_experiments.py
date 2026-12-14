import random

from human_computer.experiments import e1_trial, e3_trial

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