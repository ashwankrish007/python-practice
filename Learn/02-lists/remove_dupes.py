def remove_duplicates(nums):
    newlist=[]
    for i in nums:
        if i not in newlist:
            newlist.append(i)
    return newlist
print(f"the list after duplication is {remove_duplicates([4, 2, 4, 9, 2, 7])}")