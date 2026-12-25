class Player:
    def __init__(self,name):
        self.name=name

    def intro(self):  
        return f"Player: {self.name}"
class Batter(Player):
    def __init__(self,name):
        super().__init__(name)
        self.runs=0
        self.balls=0
    def add_ball(self,runs):
        self.balls+=1
        self.runs+=runs
    def __str__(self):
        return f"{self.name}: {self.runs} ({self.balls})"

class Bowler(Player):
    def __init__(self,name):
        super().__init__(name)
        self.runs_given=0
        self.wicket=0
        self.balls=0
    def add_ball(self,runs_given):
        self.balls+=1
        self.runs_given+=runs_given
    def Wicket(self):
        self.wicket+=1
    def economy(self):
        if self.balls==0:
            return None
        return  (self.runs_given/self.balls)*6
    def __str__(self):
        eco=self.economy()
        if eco==None:
            txt="n/a"
        else:
            txt=f"{eco:.2f}"
        return f"{self.name}: {self.runs_given} runs, {self.wicket} wickets, economy {txt}"


kohli_list=[4, 1, 0, 6, 2, 1]
Bumbrah_bowls=[1, 0, 4, 0, 1, 0, 6, 1, 0, 2, 0, 1]
k=Batter("Kohli")
B=Bowler("Bumbrah")
players=[k,B]
for each_run in kohli_list:
    k.add_ball(each_run)
for each_ball in Bumbrah_bowls:
    B.add_ball(each_ball)
B.Wicket()
B.Wicket()

for player in players:
    print(player.intro())
    print(player)



