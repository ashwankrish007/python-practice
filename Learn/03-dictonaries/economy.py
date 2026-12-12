runs_given = {"Bumrah": 24, "Siraj": 38, "Jadeja": 30}
overs = {"Bumrah": 4, "Siraj": 4, "Jadeja": 3}
def economy(runs_given, overs):
    eco={}
    for bowler,runs in runs_given.items():
        x=overs[bowler]
        eco[bowler]=round(runs/x,2)
    return eco
result=economy(runs_given, overs)
for bowler,eco in result.items():
    print(f"{bowler}:{eco}")


