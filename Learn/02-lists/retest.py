def long_names(names, n):
    l_names=[x for x in names if len(x)>n]
    return l_names
print(f"the long names are {long_names(["Kohli", "Gill", "Jaiswal", "Pant", "Bumrah"],4)}")
def best_subject(marks):
    Sum_list=[]
    Sum=0
    
    for i in range (len(marks[0])):
        for k in marks:
            Sum+=k[i]
        Sum_list.append(Sum)
        Sum=0
    Max=Sum_list[0]
    index=0
 
    for i in Sum_list:
        if Max<i:


            Max=i
            index=Sum_list.index(i)
    return index
print(f"the best subject index is {best_subject([[80,72,91],[65,88,70],[95,79,84]])}")

            


