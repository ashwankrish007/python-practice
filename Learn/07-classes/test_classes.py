class Batter:
    def __init__(self,name):
        self.name=name
        self.runs=0
        self.balls=0
        self.fours=0
    def add_balls(self,runs):
        self.balls+=1
        if self.runs==4:
            self.fours+=1
        self.runs+=runs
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
lines = ["Kohli,4", "Rohit,1", "Kohli,6", "Rohit,0", "Gill,x", "Gill,2",
         "Kohli,1", "Gill", "Gill,4", "Rohit,2", "Kohli,0", "Gill,0", "Pant,abc"]




def load_batters(lines):
    batters = {}
    for line in lines:
        try:
            parts = line.split(",")
            name = parts[0]
            runs = int(parts[1])
        except (IndexError, ValueError):
            print(f"Skipped bad row: {line!r}")
            continue
        if name not in batters:
            batters[name] = Batter(name)
        batters[name].add_ball(runs)
    return batters
    


batters = load_batters(lines)
for b in batters.values():
    print(b)
print(f"Batters: {len(batters)}")
print(f"Pant loaded: {'Pant' in batters}")

    
def top_scorer(batters):
    best = None
    for b in batters.values():
        if best is None or b.runs > best.runs:
            best = b
    return best
    


print(top_scorer(batters))
print(repr(top_scorer({})))

class Captain(Batter):
    def __init__(self, name):
        super().__init__(name)
        self.wins = 0

    def win(self):
        self.wins += 1


c = Captain("Rohit")
for r in [1, 6]:
    c.add_ball(r)
for _ in range(3):
    c.win()
print(c)
print(f"{c.name} captained {c.wins} wins")
    
kohli_list=[4, 6, 1, 0]
k=Batter("Kohli")
p=Batter("Pant")

for each_run in kohli_list:
    k.add_balls(each_run)
print(f"{k.name} {k.runs} {k.balls} {k.fours}")
print(k)
print(p)
print(repr(p.strike_rate()))




