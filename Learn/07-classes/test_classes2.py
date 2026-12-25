class Batter:
    def __init__(self,name):
        self.name=name
        self.runs=0
        self.balls=0
        self.sixes=0
    def add_balls(self,runs):
        self.balls+=1
        self.runs+=runs
        if runs==6:
            self.sixes+=1
        
    def strike_rate(self):
        if self.balls==0:
            return None
        else:
            return (self.runs/self.balls )*100  

    def __str__(self):
        sr=self.strike_rate()
        if sr==None:
            txt="n/a"
        else:
            txt=f"{sr:.2f}"
        return f"{self.name}: {self.runs} ({self.balls}) SR {txt}"







G=Batter("Gill")
Gill_runs=[ 6, 2, 6, 0, 1]
for each_runs in Gill_runs:
    G.add_balls(each_runs)
print(f"{G.name} {G.runs} ({G.balls}) {G.sixes}")
print(G)

I=Batter("Iyer")
print(f"{I.name} {I.runs} ({I.balls}) {I.sixes}")
print(repr(I.strike_rate()))





lines = ["Rohit,6", "Gill,1", "Rohit,2", "Iyer,", "Gill,6", "Pant,4", "Rohit,x",
         "Gill,0", "Pant,6", "Rahul", "Pant,0", "Rohit,1", "Rahul,five"]



def load_batters(lines):
    batters={}
    for line in lines:
        try:
            splitted=line.split(',')
            name=splitted[0]
            run=int(splitted[1])
        except (ValueError,IndexError):
            print(f"Skipped bad row: {repr(line)}")
            continue
        if name not in batters:
            batters[name]=Batter(name)
        batters[name].add_balls(run)
    return batters
batters=load_batters(lines)
for b in batters.values():
    print(b)
print(len(batters))
print(f"{'pant' in  batters}")




def top_scorer(batters):
    best=None
    for b in batters.values():
        if best is None or best.runs<b.runs:
            best=b
    return best




print(top_scorer(batters))
print(top_scorer({}))




class ViceCaptain(Batter):
    def __init__(self,name):
        super().__init__(name)
        self.catches=0
    def catch_taken(self):
        self.catches+=1

vc=ViceCaptain("Kohli")
for c in [4,6]:
    vc.add_balls(c)
for r in range(2):
    vc.catch_taken()
print(vc)
print(f"{vc.name} took {vc.catches} catches")








    



