def initials(full_name):
    clean=full_name.strip().title()
    ini=""
    for ch in clean:
        if ch.isupper():
            ini=ini+ch+'.'
    return ini
names = ["virat kohli", "  rohit gurunath sharma ", "MS Dhoni"]
for name in names:
    result=initials(name)
    print(f'{name} -> {result}')

