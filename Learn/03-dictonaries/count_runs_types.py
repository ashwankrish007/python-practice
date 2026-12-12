balls = [1, 4, 0, 6, 1, 4, 0, 0, 2, 4, 6, 1]
def count_outcomes(balls):
    outcome={}
    for i in balls:
        outcome[i]=outcome.get(i,0)+1
    return outcome
result=count_outcomes(balls)
print(f"{result}")
print(f"Fours:{result[4]} Sixes is : {result[6]}")
