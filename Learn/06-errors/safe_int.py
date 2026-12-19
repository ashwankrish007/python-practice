def to_runs(runs):
    try:
        return int(runs)
    except ValueError:

        return None
values = ["82", "  53 ", "abc", "", "101"]
Bad_values=0
for value in values:
    z=to_runs(value)
    print(repr(z))
    if z is None:
        Bad_values+=1
print(f"Bad values: {Bad_values}")

        


