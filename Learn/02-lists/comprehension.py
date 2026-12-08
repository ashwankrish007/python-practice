scores = [45, 82, 67, 91, 30, 77]
passed=[i for i in scores if i>=60]
print(f"passed is {passed}")
bonus=[i+5 for i in scores]

print(f"bonus is {bonus}")