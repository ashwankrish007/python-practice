def load_stats(path):
    kept_list=[]
    with open (path,"r") as file:
        for clean in file:
            clean=clean.strip()
            if clean.startswith("bowler") or clean=="":
                continue
            kept_list.append(clean)
    return kept_list
def parse(line):
    line=line.title()
    line=line.split(',')
    name=line[0]
    return name,int(line[1]),int(line[2]),int(line[3])
lines=load_stats("data/bowling.txt")

economy=0
total_wickets=0
with open ("data/bowling_report.txt","w") as file:
    for line in lines:
        name,overs,runs,wickets=parse(line)
        eco=round(runs/overs,2)
        Tot_wickets+=wickets
       
        file.write(f"{name} {wickets} wkts, economy {eco}\n")
    file.write(f"Total wickets: {Tot_wickets}\n")

print(f"Report saved: {len(lines )} bowlers")
