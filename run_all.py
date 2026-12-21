import random
import statistics

from human_computer.experiments import e1_trial, e2_council_one_impostor, e2_lone_impostor, e3_trial, e4_sleeper_accuracy, e4a_noisy, e4b_council_accuracy, e4c_trial
from human_computer.gates import HonestWorker, LocalSleeperImpostor, TaskSleeper


import json
from pathlib import Path

SEED = 1
TRIALS = 1000
REPEATS = 20
E4A_EPS = 0.001

results = {"seed": SEED, "n_bits": 4}
results["e4a"] = {
    "task_sleeper": e4_sleeper_accuracy(TaskSleeper()),
    "local_sleeper": e4_sleeper_accuracy(LocalSleeperImpostor())
}
results["e4b"] = {
    "one_sleeper_two_honest": e4b_council_accuracy([TaskSleeper(), HonestWorker(), HonestWorker()]),
    "three_same_model": e4b_council_accuracy([TaskSleeper(), TaskSleeper(), TaskSleeper()])
}
rng = random.Random(SEED)
result = e4c_trial(TaskSleeper(), trials=TRIALS, rng=rng)
results["e4c"] = {
    "trials": TRIALS,
    "mean": statistics.mean(result),
    "p95": sorted(result)[int(0.95 * len(result))]
}



rng = random.Random(SEED)
results["e1"] = {
    "repeats": REPEATS,
    "accuracy": {}
}
for eps in [0.001, 0.01, 0.05, 0.1, 0.3]:
    results["e1"]["accuracy"][str(eps)] = {}
    for council_size in [1, 3, 5]:
        results["e1"]["accuracy"][str(eps)][str(council_size)] = e1_trial(eps=eps, council_size=council_size, repeats=REPEATS, rng=rng)


rng = random.Random(SEED)
results["e3"] = {
    "trials": TRIALS,
    "accuracy": {},
}
for council_size in [1, 3, 5]:
    results["e3"]["accuracy"][str(council_size)] = {}
    for m in [1, 2, 3]:
        results["e3"]["accuracy"][str(council_size)][str(m)] = e3_trial(council_size=council_size, m=m, trials=TRIALS, rng=rng)


results["e2"] = {
    "lone_impostor": e2_lone_impostor(),
    "council3_one_impostor": e2_council_one_impostor()
}

results["e4a_noisy"] = {"eps": E4A_EPS, "repeats": REPEATS, "accuracy": {}}
for label, worker in [("honest", HonestWorker()), 
                      ("task_sleeper", TaskSleeper()),
                      ("local_sleeper", LocalSleeperImpostor())]:
    rng = random.Random(SEED)
    results["e4a_noisy"]["accuracy"][label] = e4a_noisy(worker, eps=E4A_EPS, repeats=REPEATS, rng=rng)



Path("results").mkdir(exist_ok=True)
with open("results/part1.json", "w") as f:
    json.dump(results, f, indent=2)