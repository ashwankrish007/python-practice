bowling = {
    "Bumrah": [1, 0, 4, 0, 0, 1],
    "Siraj": [4, 6, 1, 0, 2, 4],
    "Jadeja": [0, 1, 1, 0],
    "Shami": [6, 4, 0, 1, 4],
}
dismissals = ["Bumrah", "Jadeja", "Bumrah", "Shami", "Bumrah"]
def runs_conceded(bowling):
    tot_runs={}
    for players,balls in bowling.items():
        tot_runs[players]=sum(balls)
    return tot_runs
x=runs_conceded(bowling)

def economy_rates(bowling):
    eco={}
    for player,balls in bowling.items():
        eco[player]=round(sum(balls)/((len(balls))/6),2)
    return eco
y=economy_rates(bowling)

def wicket_count(dismissals):
    dec={}
    for players in dismissals:
        dec[players]=dec.get(players,0)+1
    return dec
z=wicket_count(dismissals)

def count_outcomes(bowling):
    out={0:0,1:0,2:0,3:0,4:0,5:0,6:0}
    for over in bowling.values():
        for runs in over:
            out[runs]=out.get(runs,0)+1
    return out
w=count_outcomes(bowling)
rank=1
print("Bowling figures:")


best_name=""
best_wkts=0
for name,wickets in z.items():
    if wickets>best_wkts:
        best_wkts=wickets
        best_name=name
    
    

k=sorted(y.items(),key=lambda pair:pair[1])
for names,econ in k:
    wk=z.get(names,0)
    print(f"{rank}. {names}:{wk}/{x[names]}, Econ {y[names]}")
    rank+=1

print(f"Total runs conceded:{sum(x.values())}")
print(f"Fours:{w[4]},Sixes:{w[6]}")
print(f"Most wickets:{best_name}")