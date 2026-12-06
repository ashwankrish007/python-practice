def is_even(n):
        if n%2==0:
            return True
        else:
            return False
nums=[4,7,10,13,22]
count_even=0
count_odd=0
for i in nums:
    if is_even(i):
        count_even+=1
    else:
         count_odd+=1
print("the number of even num is",count_even)
print("the number of odd num is",count_odd)

   
        
