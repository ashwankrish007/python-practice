def strike_rate(runs,balls):
    if balls==0:
        return 0
    else:

        return round((runs/balls*100),2)
print(strike_rate(45,30))
print(strike_rate(82,53))
print(strike_rate(0,0))
