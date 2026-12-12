jerseys = {"Kohli": 18, "Rohit": 45, "Gill": 77}
squad = ["Kohli", "Pant", "Gill", "Bumrah"]
for i in squad:
    print(f"{i}: {jerseys.get(i,"not assigned")}")