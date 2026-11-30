planned = int(input("Planned: "))
actual = int(input("Actual: "))
rejected = int(input("Rejected: "))
achievement = actual/planned*100
rejection = rejected/actual*100
print(f"Achievement: {achievement:.2f}%")
print(f"Rejection: {rejection:.2f}%")