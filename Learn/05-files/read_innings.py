def load_innings(path):
    List=[]
    with open(path,"r") as file:
        for clean in file:
            line_list=clean.strip()
            List.append(line_list)

        return List
lines=load_innings("data/innings.txt")
print(repr(lines))
print(f"Lines read: {len(lines)}")
  