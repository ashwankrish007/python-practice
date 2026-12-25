class Batter:
    def __init__(self,name):
        self.name=name
        self.runs=0
        self.balls=0
    def add_ball(self,runs):
        self.balls+=1
        self.runs+=runs
    def strike_rate(self):
        if self.balls==0:
            return None
        return self.runs / self.balls * 100
        
    
k=Batter("Kohli")
r=Batter("Rohit")
p=Batter("pant")
kohli_list=[4, 1, 0, 6, 2, 1]
rohit_list=[0, 0, 1]
batters=[k,r,p]
for each_run in kohli_list:
    k.add_ball(each_run)

for each_run in rohit_list:
    r.add_ball(each_run)

for player in batters:
    sr = player.strike_rate()
    
    if sr is None:
        text="n/a"
    else:
        text=f"{sr:.2f}"
    print(f"{player.name}: {player.runs} ({player.balls}) SR {text}")



        
        