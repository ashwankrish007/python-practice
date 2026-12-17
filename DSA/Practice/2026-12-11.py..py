
def has_pair(nums, target):
    for i in range(len(nums)):
        for k in range (i+1,len(nums)):
            if nums[i]+nums[k]==target:
                return True 

    return False
print(has_pair([1, 2, 3, 4], 6))
        


        