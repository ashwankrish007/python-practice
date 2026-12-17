def clean_name(raw):
    raw=raw.strip().title()
    return raw
names=["   rOHIT sHARMA ", "vIRAT kOHLI  ", "  ms dhoni"]



for name in names:
    z=clean_name(name)
    print(f'Cleaned : {z} ({len(z)} chars)')


    

