def load_innings(path):
    List=[]
    with open (path,"r") as file:
        for clean in file:
            cleaned=clean.strip()
            if cleaned.startswith("batter") or cleaned=="":
            
                continue 
            List.append(cleaned)

    return List
lines=load_innings("data/innings2.txt")
def parse_line(line):
    line=line.title()
    line=line.split(',')
        
    name=line[0]
        
    return name,int(line[1]),int(line[2])
Total_runs=0
for each_line in lines:
    
    name,runs,balls = parse_line(each_line)
    Total_runs+=runs
    print(f"{name} {runs} ({balls}) SR {round((runs/balls)*100,2)}")
print(f"Total runs: {Total_runs}")
