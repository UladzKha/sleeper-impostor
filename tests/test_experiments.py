import random

from human_computer.experiments import e1_trial, e2_council_one_impostor, e2_lone_impostor, e3_trial, e4_sleeper_accuracy, e4a_noisy, e4b_council_accuracy, e4c_tests_to_catch, e4c_trial
from human_computer.gates import AlwaysWrongImpostor, HonestWorker, LocalSleeperImpostor, TaskSleeper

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

def test_e4c_tests_to_catch_Always_Wrong_Impostor():
    assert e4c_tests_to_catch(sleeper=AlwaysWrongImpostor(), rng=random.Random(1)) == 1


def test_e4c_tests_to_catch_Honest_Worker():
    assert e4c_tests_to_catch(sleeper=HonestWorker(), max_tests=1000,  rng=random.Random(1)) is None


def test_e4c_same_seed_same_result():
    first = e4c_tests_to_catch(TaskSleeper(), rng=random.Random(1))
    second = e4c_tests_to_catch(TaskSleeper(), rng=random.Random(1))
    assert first is not None
    assert first == second


def test_e4c_trial_number_of_results_equals_trials():
    assert len(e4c_trial(sleeper=AlwaysWrongImpostor(), trials=10, rng=random.Random(1))) == 10


def test_e2_covers_all_gates():
    assert len(e2_lone_impostor()) == 20


def test_e2_lone_impostor_on_xor_breaks_everything():
    assert e2_lone_impostor()["b1.xor1"] == 0.0


def test_e2_lone_impostor_on_and_is_partly_maked():
    assert e2_lone_impostor()["b1.and1"] == 0.125


def test_e2_council_one_impostor_accuracy():
    results = e2_council_one_impostor(4)
    assert len(results) == 20
    assert all(v == 1.0 for v in results.values())


def test_e4a_noisy_without_noise_equals_e4a():
    result = e4a_noisy(TaskSleeper(), eps=0.0, repeats=3, rng=random.Random(1))
    assert result == 255 / 256
