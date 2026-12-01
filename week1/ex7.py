weekly_output = [950, 1020, 880, 1100, 990, 1010, 970]
day = 1
met = 0
for value in weekly_output:
    if value >= 1000:
        print(f"Day {day}: {value} - Target met")
        met += 1
    else:
        print(f"Day {day}: {value} - Below target")
    day += 1
print(f"Days target met: {met}")