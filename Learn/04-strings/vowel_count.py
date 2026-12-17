vowel=['a','e','i','o','u']
Max={}
List=["Rhythm", "Psst"]
def count_vowels(word):
    vowel_counter=0
    for ch in word:
        if ch.lower() in vowel:
            vowel_counter+=1
    return vowel_counter


best_count=-1
best_name=""
for name in List:
    w=count_vowels(name)
    print(f"{name} has {w} vowels")
    Max[name]=w
for name,count in Max.items():
    if best_count<count:
        best_count=count
        best_name=name
print(f"most vowels :{best_name} ({best_count})")

