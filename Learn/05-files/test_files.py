def load_rows(path):
    kept_list=[]
    with open (path,"r") as file:
        for clean in file:
            clean=clean.strip()
            if clean.startswith("player") or clean=="":
                continue
            kept_list.append(clean)
    return kept_list


def parse_row(line):
    line=line.split(',')
    player=line[0]
    team=line[1]
    return player,team,int(line[2]),int(line[3])



lines=load_rows("data/datascores.txt")
no_of_rows=len(lines)
print(f"Rows Read {no_of_rows}")
player_stat={}
best_team=""
best_score=0
runs_team={}
strike_rate={}

with open ("data/team_totals.txt","w") as file:
    for line in lines:
        player,team,run,balls=parse_rows(line)
        runs_team[team]+=run
        strike_rate[player]=round((run/balls)*100,2)
    best_strike=max(strike_rate.values())
    best_score=max(runs_team.values())
        
    for team_name,team_tot in runs_team.items():
        file.write(f"{team_name} {team_tot}\n")

    
    for best_team,best_total in runs_team.items():
        if best_total==best_score:
            file.write(f"Highest team: {best_team} {best_score}\n")
for player,rate in strike_rate.items():
    if rate==best_strike:
        print(f"Best strike rate: {player} {rate}")
with open ("data/log.txt","a") as file:
    file.write(f"Run complete: {no_of_rows} rows\n")

    
                
        
