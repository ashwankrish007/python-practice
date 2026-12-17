names = ["rohit gurunath sharma", "virat kohli", "  ms dhoni "]
def short_name(name):
    name=name.strip().title()
    name=name.split()
    final=""
    final+=name[0][0]+" "+name[-1]
    return final
for cute in names:
    print(short_name(cute))

            
        

