runs = {"Gill": 45, "Kohli": 82, "Pant": 31, "Rohit": 12}
x=sorted(runs.items(),key=lambda p:p[1],reverse = True )
rank=1
for players,score in x:
    print(f"{rank} {players}:{score}")
    rank+=1
