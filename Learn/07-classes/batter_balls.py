class Batter:
    def __init__ (self,name):
        self.name=name
        self.runs=0
        self.balls=0
    def add_ball(self,runs):
        self.balls+=1
        self.runs+=runs
        
k=Batter("Kohli")

r=Batter("Rohit")
kohli_list=[4, 1, 0, 6, 2, 1]
rohit_list=[0, 0, 1]
for ball in kohli_list:
    k.add_ball(balls)
for ball in rohit_list:
    r.add_ball(balls)
class_list=[k,r]
for player in class_list:
    print(f"{player.name}: {player.run} ({player.balls})")
