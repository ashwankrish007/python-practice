def parse_line(line):
    line=line.title()
    line=line.split(',')
    name=line[0]
    return name,int(line[1]),int(line[2])
def load_innings(path):
    List=[]
    with open (path,"r") as file:

        for line in file :
            List.append(line.strip())
        return List
Total_runs=0
lines=load_innings("data/innings.txt")
with open("data/report.txt","w") as file:
    for line in lines:
        name,runs,balls=parse_line(line)
        Total_runs+=runs
        file.write(f"{name} {runs} ({balls}) SR {round((runs/balls)*100,2)}\n")
    file.write(f"Total runs: {Total_runs}\n")
print(f"Report saved: {len(lines)} innings")



            
