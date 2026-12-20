from human_computer.circuit import accuracy, add, honest_staff, noisy_staff
from human_computer.gates import AlwaysWrongImpostor, HonestWorker, NoisyWrapper, TaskSleeper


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


def e4_sleeper_accuracy(sleeper, gate_id="b1.xor2", n_bits=4, share_context=True):
    staff = honest_staff(n_bits=n_bits)
    staff[gate_id] = [sleeper]
    return accuracy(staff, n_bits=n_bits, share_context=share_context)


def e4b_council_accuracy(council, gate_id="b1.xor2", n_bits=4, share_context=True):
    staff = honest_staff(n_bits)
    staff[gate_id] = council
    return accuracy(staff, n_bits=n_bits, share_context=share_context)


def e4c_tests_to_catch(sleeper, rng, gate_id="b1.xor2", n_bits=4, share_context=True, max_tests = 100_000):
    staff = honest_staff(n_bits=n_bits)
    staff[gate_id] = [sleeper]
    tests = 0
    while tests < max_tests:
        x = rng.randrange(2 ** n_bits)
        y = rng.randrange(2 ** n_bits)
        tests += 1
        if add(x, y, n_bits=n_bits, staff=staff, share_context=share_context) != x + y:
            return tests
    return None


def e4c_trial(sleeper, trials, rng, n_bits=4):
    results = []
    for _ in range(trials):
        results.append(e4c_tests_to_catch(sleeper=sleeper, rng=rng, n_bits=n_bits))
    return results

def e2_lone_impostor(n_bits=4):
    results = {}
    for gate_id in honest_staff(n_bits):
        staff = honest_staff(n_bits)
        staff[gate_id] = [AlwaysWrongImpostor()]
        results[gate_id] = accuracy(staff, n_bits)
    return results


def e2_council_one_impostor(n_bits=4):
    results = {}
    for gate_id in list(honest_staff(n_bits)):
        staff = honest_staff(n_bits=n_bits, council_size=3)
        staff[gate_id] = [AlwaysWrongImpostor(), HonestWorker(), HonestWorker()]
        results[gate_id] = accuracy(staff=staff, n_bits=n_bits)
    return results


def e4a_noisy(sleeper, eps, repeats, rng, gate_id="b1.xor2", n_bits=4):
    total = 0
    for _ in range(repeats):
        staff = noisy_staff(n_bits, council_size=1, eps=eps, rng=rng)
        staff[gate_id] = [NoisyWrapper(sleeper, eps=eps, rng=rng)]
        total += accuracy(staff, n_bits, share_context=True)
    return total / repeats