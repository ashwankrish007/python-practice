def rotate(nums,k):
    nums=nums[-k:]+nums[:(len(nums)-k)]
    return nums

print(f"after is {rotate([1, 2, 3, 4, 5,6,7],2)}")