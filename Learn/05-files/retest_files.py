def load_rows(path):
    kept_line=[]
    with open (path,"r") as file:
        for clean in file:
            clean=clean.strip()
            if clean.startswith("batter") or clean=="":
                continue
            kept_line.append(clean)
    return kept_line

lines=load_rows("data/batting.txt")
print(f"Rows read: {len(lines)}")

def parse_row(line):
    line=line.split(',')
    player=line[0]
    team=line[1]
    return player,team,int(line[2]),int(line[3])
team_total={}
rate=0
best_rate=0
Hstrike_name=0
best_total=0
best_team=""
worst_rate=1000
Wstrike_name=0


with open ("data/team_totals.txt","w") as file:
    for line in lines:
        player,team,runs,balls=parse_row(line)
        team_total[team]=team_total.get(team,0)+runs
        rate=round((runs/balls)*100,2)
        if rate>best_rate:
            best_rate=rate
            Hstrike_name=player
        if rate<worst_rate:
            worst_rate=rate
            Wstrike_name=player
    best_total=max(team_total.values())
    for tname,tscore in team_total.items():
        if tscore==best_total:
            best_team=tname
    for team,tot in team_total.items():
        file.write(f"{team} {tot}\n")
    file.write(f"Highest team: {best_team} {best_total}\n")
print(f"Best strike rate: {Hstrike_name} {best_rate}")
print(f"Lowest strike rate: {Wstrike_name} {worst_rate}")
with open("data/log.txt","a") as file:
    file.write(f"Log: {len(lines)} rows, {len(team_total)} teams\n")
        

    


    
    
            


