def load_lines(path):
    kept_list=[]
    try:
         with open (path,"r") as file:
            for clean in file:
                clean=clean.strip()
                if clean=="":
                    continue
              
                kept_list.append(clean)
         return kept_list
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []

paths =["../05-files/data/innings.txt","data/nope.txt"]

for path in paths:
    lines=load_lines(path)
    print(f"{path}: {len(lines)} lines")
    

   
            