scores = {"Kohli": 82, "Gill": 45, "Rohit": 12}
def get_runs(scores, name):
    if name in scores:
        return scores[name]
    else:
        return -1
print(f'{get_runs(scores,"jadeja")}')
    
    