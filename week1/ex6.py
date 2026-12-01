rejection = float(input("Rejection %: "))
print(rejection)
if rejection > 5:
    print("High rejection - check machine")
elif rejection >= 2:
    print("Watch closely")
else:
    print("Good")