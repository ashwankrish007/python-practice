    import csv
 
def load_match(path):
    rows=[]
    with open (path,"r",newline="") as file:
        for row in csv.reader(file):
            if row==[] or row[0] in ("version","match_id"):
                continue
            rows.append(row)
        return rows 
balls=0
totals={}
line=load_match("data/1529311.csv")


for row in line:
    innings=row[4]
    runs=int(row[12])
    extra=int(row[13])
    balls+=1
    totals[innings]=totals.get(innings,0)+runs+extra
print(f"Deliveries: {balls}")
for inning,team_run in totals.items():
    print(f"Innings {inning}: {team_run} runs")
    continue
    print(f"Innings {inning}: {team_run} runs")

match_info = load_match("data/1529311_info.csv")

teams=[]

winner=""

for info in match_info:
    if info[1]=="team":
        teams.append(info[2])
    elif info[1]=="venue":
        venue=info[2]
    elif info[1]=="winner":
        winner=info[2]
    elif info[1]=="target_runs":
        target=int(info[3])
print(f"Teams: {teams[0]} vs {teams[1]}")
print(f"Venue: {venue}")
print(f"Winner: {winner}")
print(f"Target: {target}")
print(f"Check: innings 1 = target -1-> {totals['1']==target-1}")
    

    
    

        