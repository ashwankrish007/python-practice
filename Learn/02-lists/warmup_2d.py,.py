    marks=[[80,72,91],[65,88,70],[95,79,84]]
    def student_totals(marks):
        Sum=0
        Sum_list=[]
        for i in marks:
            for k in i:
                Sum+=k
            Sum_list.append(Sum)
            Sum=0
        return Sum_list
    print(f"the sum list is :{student_totals(marks)}")
    def student_avg(marks):
        avg_list=[]

        Sum=0
        for i in range (len(marks)):
            for k in marks:
                Sum+=k[i]
            avg_list.append(float(f"{Sum/len(marks):.2f}"))
            Sum=0
        return avg_list
    print(f"the avg list is :{student_avg(marks)}")
            
                



