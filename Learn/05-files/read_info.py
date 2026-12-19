import csv
def load_match(path):
    info=[]
    with open (path,"r",newline="") as file:
        for row in csv.reader(file):
            if  row==[] or row[0].startswith("version"):
                continue
            info.append(row)
    return info 
match_info=load_match("data/1529311_info.csv")
teams=[]
venue=""
winner=""
target=0
for info in match_info:
    if info[1]=="team":
        teams.append(info[2])
    elif info[1]=="venue":
        venue+=info[2]
    elif info[1]=="winner":
        winner=info[2]
    elif info[1]=="target_runs":
        target+=int(info[3])
print(f"Teams: {teams[0]} vs {teams[1]}")
print(f"Venue: {venue}")
print(f"Winner: {winner}")
print(f"Target: {target}")
    


