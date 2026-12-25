class batter:
    def __init__ (self,name):
        self.name=name
        self.runs=0
        self.balls=0

a=batter("kohli")
a.runs=101
a.balls=64

b=batter("pant")
b.runs=30
b.balls=22
player_stat=[a,b]
for stat in player_stat:
    print(f"{stat.name}: {stat.runs} ({stat.balls})")