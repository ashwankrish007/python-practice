mom = ["Kohli", "Gill", "Kohli", "Rohit", "Kohli", "Gill"]
def mom_count(mom):
    mommy_count={}
    for player in mom:
        mommy_count[player]=mommy_count.get(player,0)+1
    return mommy_count

result=mom_count(mom)
names = ["Kohli", "Gill", "Rohit"]
for i in names:
    print(f"{i}:{result[i]}")


    