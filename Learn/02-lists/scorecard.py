scorecard = [
    ["Kohli", 82, 53],
    ["Rohit", 45, 30],
    ["Gill", 67, 41],
    ["Pant", 12, 6],
]
def team_total(scorecard):
    Sum=0
    for i in scorecard:
        Sum+=i[1]

    return Sum
def top_batter(scorecard):
    Max=scorecard[0][1]
    topbatter=scorecard [0][0]
    for i in scorecard:
        if i[1]>Max:
            Max=i[1]
            topbatter=i[0]
    return topbatter
print(f"the team total is {team_total(scorecard)} and the batter with most runs is {top_batter(scorecard)}")

        