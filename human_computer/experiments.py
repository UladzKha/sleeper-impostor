from human_computer.circuit import accuracy, honest_staff, noisy_staff
from human_computer.gates import AlwaysWrongImpostor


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


def e1_trial(eps, council_size, repeats, rng):
    staff = noisy_staff(4, council_size, eps, rng)
    accuracy_result = []
    for _ in range(repeats):
        accuracy_result.append(accuracy(staff, 4))
    return sum(accuracy_result) / len(accuracy_result)