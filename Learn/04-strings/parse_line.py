lines = ["  virat kohli,82,53 ", "rOHIT sHARMA,45,30", " shubman gill,0,2"]
def parse_line(stat):
    stat=stat.strip().title()
    stat=(stat.split(','))
    return stat[0],int(stat[1]),int(stat[2])
for sta in lines:
    name,runs,balls=parse_line(sta)

    print(f"{name} {runs} ({balls}) SR {round((runs/balls)*100,2)}")


