lines = ["  RISHABH pant | 98 | 61 ", "shubman GILL|45|30", "  ms  dhoni | 0 | 2"]
commentary = "Kohli drives. KOHLI again, then kohli runs."
def parse(line):
  
    line=line.split("|")
    name=" ".join(line[0].split()).title()
    return name,int(line[1]),int(line[2])



def last_first(name):
    name=name.split()
    final=name[-1]+","
    for part in range(len(name)-1):
        final+=" "+name[part]
    return final 


def word_stats(text, word):
    word=word.lower()
    text=text.lower()
    return text.count(word),text.find(word)


print("Scorecard:")
for stat in lines:
    name,runs,balls=parse(stat)
    y=last_first(name)

    print(f"{y}: {runs} ({balls}) SR {round((runs/balls)*100,2)}")
z=word_stats(commentary,"kohli")
print(f"kohli: {z[0]} times, first at {z[1]}")
z=word_stats(commentary,"gill")
print(f"gill: {z[0]} times, first at {z[1]}")


    




