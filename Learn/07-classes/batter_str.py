class Batter:
    def __init__ (self,name):
        self.name=name
        self.runs=0
        self.balls=0
    def add_ball(self,runs):
        self.balls+=1
        self.runs+=runs 
    def strike_rate(self):
        if self.balls==0:
            return None
        return (self.runs/self.balls)*100
    def __str__(self):
        sr=self.strike_rate()
        if sr==None:
            text="n/a"
        else:
            text=f"{sr:.2f}"
        return f"{self.name}: {self.runs} ({self.balls}) SR {text}  "


kohli_list=[4, 1, 0, 6, 2, 1]
rohit_list=[0, 0, 1]
k=Batter("Kohli")
r=Batter("Rohit")
p=Batter("Pant")
for runs in kohli_list:
    k.add_ball(runs)
for runs in rohit_list:
    r.add_ball(runs)

batters=[k,r,p]
for player in batters:
    print(player)
    




    
