innings = {
    "Kohli": [4, 1, 6, 0, 4, 2],
    "Gill": [1, 0, 4, 1],
    "Pant": [6, 0, 0, 4, 1],
    "Rohit": [0, 1],
}
def batting_card(innings):
    total_runs=sum(innings.values()):
    return total_runs
def strike_rates(innings):
    strike_rate={}
    x=0
    for name,runs in innings.items():
        strike_rate[name]=(round((sum(runs))/len(innings)*100),2)
    return strike_rate
def count_outcomes(innings):s
    counts = {0: 0, 1: 0, 2: 0, 4: 0, 6: 0}
    for score in innings.values():
        for ball_runs in score:
            counts[ball_runs]=counts.get(ball_runs,0)+1
    return counts






       

