def to_balls(text):
    try:
        return int(text)
    except ValueError:
        return None

count = 0
for t in ["53", " 7 ", "x", "", "22.5"]:
    result = to_balls(t)
    print(repr(result))
    if result is None:
        count += 1
print(f"Bad: {count}")


def load_rows(path):
    kept_list = []
    try:
        with open(path, "r") as file:
            for clean in file:
                clean = clean.strip()
                if clean == "":
                    continue
                kept_list.append(clean)
        return kept_list
    except FileNotFoundError:
        print(f"File not found: {path}")
        return []

for path in ["data/a.txt", "data/b.txt"]:
    rows = load_rows(path)
    print(f"{path}: {len(rows)} rows")


rows = ["Kohli,101,64", "Rohit,45", "Gill,x,15", "Iyer,,20", "Pant,30,22", "Rahul,50,abc"]

def totals(rows):
    player_stats = {}
    for row in rows:
        try:
            x = row.split(",")
            runs = int(x[1])
            balls = int(x[2])
            player_stats["runs"] = player_stats.get("runs", 0) + runs
            player_stats["balls"] = player_stats.get("balls", 0) + balls
        except (IndexError, ValueError):
            player_stats["bad"] = player_stats.get("bad", 0) + 1
            print(f"Bad row: {repr(row)}")
    player_stats["runs"] = player_stats.get("runs", 0)
    player_stats["balls"] = player_stats.get("balls", 0)
    player_stats["bad"] = player_stats.get("bad", 0)
    return player_stats

line = totals(rows)
r = line.get("runs")
b = line.get("balls")
n = line.get("bad")
print(f"Runs {r}, balls {b}, bad {n}")


def top_scorer(rows):
    scores = {}
    for row in rows:
        try:
            x = row.split(",")
            name = x[0]
            runs = int(x[1])
        except (IndexError, ValueError):
            continue
        scores[name] = scores.get(name, 0) + runs
    best_name = None
    best_runs = None
    for name in scores:
        if best_runs is None or scores.get(name) > best_runs:
            best_runs = scores.get(name)
            best_name = name
    return best_name

print(repr(top_scorer(rows)))
print(repr(top_scorer(["x,y,z"])))


def find_target(info_rows):
    info = {}
    for row in info_rows:
        x = row.split(",")
        if len(x) == 2:
            info[x[0]] = x[1]
    value = info.get("target_runs")
    try:
        return int(value)
    except (TypeError, ValueError):
        print("No target found")
        return None

print(repr(find_target(["team,CSK", "venue,Chepauk", "target_runs,181"])))
print(repr(find_target(["team,CSK", "venue,Chepauk"])))
print(repr(find_target(["target_runs,abc"])))