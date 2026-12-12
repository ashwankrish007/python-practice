fifties=[]
runs = {"Kohli": 82, "Gill": 45, "Rohit": 12, "Pant": 31}
for d,b in runs.items():
    print(f"{d} : {b}")
    if b>=50:
        fifties.append(d)

Sum=0
for s in runs.values():
    Sum+=s
print(f"team total {Sum}")
print(fifties)




