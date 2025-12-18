print("Final Grade Calculator")
print()

current = float(input("What is your current grade? "))  # float for decimals
want = float(input("What grade do you want? "))
final = float(input("What % of your grade is the final worth? "))

final_weight = final / 100  # convert % to decimal

needed = (want - current * (1 - final_weight)) / final_weight

print()
print(f"You need {needed:.2f}% on the final to get {want}% overall.")
print()

if needed < 50:
    print("You don't even need to study.")
elif needed > 90:
    print("You need to study.")
else:
    print("Good luck!")
