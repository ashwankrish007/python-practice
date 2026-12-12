wickets = {"Bumrah": 2, "Siraj": 1}
def add_wickets(tally, bowler, w):
    tally[bowler]=tally.get(bowler,0)+w
    return tally 
print(f"{add_wickets(wickets,"Bumrah",1)}")
print(f"{add_wickets(wickets,"Shami",3)}")
print(f"{add_wickets(wickets,"Siraj",2)}")
print(f"{add_wickets(wickets,"Bhuvi",4)}")
print(len(wickets))