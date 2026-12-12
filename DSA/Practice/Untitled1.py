def second_largest(nums):

    newlist=[]
    newlist.append(nums[0])
    for i in nums:
        if i not in newlist:
            newlist.append(i)
    newlist.remove(largest(newlist))

    return largest(newlist)
def largest(nums):
    Max=nums[0]
    for i in nums:
        if Max<i:
            Max=i
    return Max
nums=[10, 10, 10, 3]

print(f"the second largest is {second_largest(nums)}")

