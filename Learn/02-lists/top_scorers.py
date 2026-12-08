def top_n(scores,n):
    a=sorted(scores,reverse=True)
    return a[:n]
n=3
print(f"the top {n} scores are {top_n([45, 82, 67, 91, 30, 77], n)}")