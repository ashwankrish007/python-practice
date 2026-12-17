def load_innings(path):
    kept_list=[]
    with open (path,"r") as file:
        for clean in file:
            clean=clean.strip()
            kept_list.append(clean)
    return kept_list
def parse(line):
    line=line.title()
    line=line.split(',')
    name=line[0]
    return name,int(line[1]),int(line[2])
best_name=""
best_runs=0
lines=load_innings("data/innings.txt")
for line in lines:
    name,runs,balls=parse(line)
    if best_runs<runs:
        best_runs=runs
        best_name=name
with open ("data/best.txt","a") as file:
    file.write(f"Best: {best_name} {best_runs}\n")
print(f"Best innings saved")

