runs = {"Kohli": 82, "Gill": 45}
def add_runs(runs, name, new_runs):
    if name in runs:
        runs[name]+=new_runs
    else:
        runs[name]=new_runs
    return runs

print(f"the original changed stuff{add_runs(runs, 'Kohli', 50)}")
print(f"the original changed stuff{add_runs(runs, 'Pant', 31)}")
print(f"the original changed stuff{add_runs(runs, 'Gill', 10)}")
print(len(runs))
