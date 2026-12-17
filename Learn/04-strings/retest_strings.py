lines = ["  rAVINDRA  anil  jADEJA ; 41 ; 33 ", "jasprit BUMRAH;5;24", "  kl   rahul ; 0 ; 2"]
def parse(line):
    line=line.split(';')
    name=" ".join(line[0].split()).title()
    return name,int(line[1]),int(line[2])
def abbreviate(full_name):
    full_name=full_name.split()
    abb_name=""
    for i in range(len(full_name)-1):
        abb_name+=full_name[i][0]+". "
    abb_name+=full_name[-1]
    return abb_name
for name in lines:
    name,runs,ball=parse(name)
    abv=abbreviate(name)
    print(f'{repr(name)} -> {abv}: {runs} ({ball})')


