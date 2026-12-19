import csv

def load_match(path):
    rows=[]
    with open(path,"r",newline="") as file:

        for row in csv.reader(file):
            if row==[] or row[0].startswith("match_id"):
                continue
            rows.append(row)

    return rows
runs_by_batter={}
math_data=load_match("data/1529311.csv")
best_batter=""
top_runs=0

for row in math_data:
    player=row[9]
    runs=int(row[12])
    runs_by_batter[player]=runs_by_batter.get(player,0)+runs
for player,runs in runs_by_batter.items():
    if top_runs<runs:
        top_runs=runs
        best_batter=player
print(f"Top scorer: {best_batter} with {top_runs} runs")
print(len(runs_by_batter))  

