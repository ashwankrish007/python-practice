players = [("Rohit", 45, 30), ("Gill", 82, 60), ("Kohli", 67, 41), ("Pant", 12, 6)]
print(f"the players who faces most balls in order are {sorted(players,key=lambda p: p[2], reverse=True)} ")

print(f"the players who have high strike rate is {sorted(players,key=lambda p: ((p[1]/p[2])*100), reverse=True)} ")