def load_innings(path):
    cleaned=[]
    with open (path,"r") as file:
        for clean in file:
            cleaned.append(clean.strip())
        return cleaned


def parse_line(line):
    line=line.title()
    line=line.split(',')
        
    name=line[0]
        
    return name,int(line[1]),int(line[2])
Sum=0
lines=load_innings("data/innings.txt")
for each_line in lines:
    
    name,runs,balls = parse_line(each_line)
    Sum+=runs
    print(f"{name} {runs} ({balls}) SR {round((runs/balls)*100,2)}")
print(f"Total runs: {Sum}")






