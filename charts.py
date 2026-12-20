import json
import matplotlib.pyplot as plt

with open("results/part1.json") as f:
    data = json.load(f)

acc = data["e1"]["accuracy"]
eps_list = list(acc.keys())

for council in ["1", "3", "5"]:
    ys = [acc[eps][council] for eps in eps_list]
    plt.plot(eps_list, ys, marker="o", label=f"council of {council}")

plt.title("A council helps only while errors are rare")
plt.xlabel("worker error rate (eps)")
plt.ylabel("accuracy over all 256 sums")
plt.legend()
plt.savefig("results/e1.png", dpi=200)


plt.figure()
names = ["honest eps 0.001", "TaskSleeper", "LocalSleeper"]
values = [data["e1"]["accuracy"]["0.001"]["1"], data["e4a"]["task_sleeper"], data["e4a"]["local_sleeper"]]
bars = plt.bar(names, values, color=["tab:blue", "tab:red", "tab:red"])
plt.bar_label(bars, fmt="%.3f")
plt.ylim(0.8, 1.02)
plt.ylabel("accuracy (axis starts at 0.8) over all 256 sums")
plt.title("The saboteur looks better than an honest worker")
plt.savefig("results/e4a.png", dpi=200)
plt.close()


plt.figure()
lone = data["e2"]["lone_impostor"]
names = list(lone.keys())
values = list(lone.values())
plt.bar(names, values)
plt.ylim(0, 1.05)
plt.axhline(1.0, linestyle="--", color="gray", label="honest system")
plt.legend()
plt.ylabel("accuracy over all 256 sums")
plt.title("One impostor at any single gate breaks the adder")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("results/e2.png", dpi=200)
plt.close()