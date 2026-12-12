def positives(nums):
    newlist=[i for i in nums if i>=0]
    return newlist
def top_three(players):
    return [x[0] for x in (sorted(players , key=lambda p :p[1],reverse = True)[:3])]
def column_totals(grid):
    Sum=0
    sum_list=[]
    for k in range(len(grid[0])):
        for i in grid:
            Sum+=i[k]
        sum_list.append(Sum)
        Sum=0
        
    return sum_list
def add_bonus(scores,bonus):
    new_list=[bonus+i for i in scores ]
    return new_list
print(f"the positive only list is {positives([5, -2, 8, -7, 0, 3])}")
print(f" the top threee players are {top_three([("Rohit", 45), ("Kohli", 97), ("Gill", 60), ("Pant", 12), ("Iyer", 71)])}")
print(f"the sum of each column is {column_totals([[1, 2, 3], [4, 5, 6], [7, 8, 9]])}")
scores=[40, 55, 70]
bonus=5
print(f"the list after added bonus is {add_bonus(scores,bonus)}")
print(f"the original scores is {scores}")



