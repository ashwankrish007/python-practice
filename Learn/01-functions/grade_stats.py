def grade(x):
    if x>=90:
        return 'A'
    elif x>=75:
        return 'B'
    elif x>=50:
        return 'C'
    else: return 'F'
def stats(nums):
    maxi=nums[0]
    mini=nums[0]
    Sum=0
   
    for i in nums:
        if maxi<i:
            maxi=i
        if mini>i:
            mini=i
        Sum+=i
    avg = Sum/len(nums)
    return (mini,maxi,avg)
print(f"the grade of student is {grade(95)}")
print(f"the grade of student is {grade(80)}")
print(f"the grade of student is {grade(60)}")
print(f"the grade of student is {grade(30)}")
print(f"the stats of the given list is {stats([4,9,2,7])}")
    

