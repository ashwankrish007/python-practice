def count_above(nums, limit):
    count=0
    for i in nums:
        if i>limit:
            count+=1
    return count
def best_and_worst(scores):
    highest=scores[0]
    lowest=scores[0]
    for i in scores:
        if highest<i:
            highest=i
        if lowest>i:
            lowest=i
    return highest,lowest
scores=[45,82,67,91,30]
print(f"the count of the given num is {count_above(scores,60)}")
print(f"the highest and lowest of the given list is {best_and_worst(scores)}")
        