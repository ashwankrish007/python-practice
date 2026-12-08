
def total_runs(*scores):
    if scores==0:
        return 0
    Sum=0
    for i in scores:
        Sum+=i
    return Sum

print(f"the sum of the given scores is {total_runs(4,6,1)}")
print(f"the sum of the given scores is {total_runs(50,30,12,8)}")
print(f"the sum of the given scores is {total_runs()}")