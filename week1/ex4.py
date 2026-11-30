weekly_output = [950, 1020, 880, 1100, 990, 1010, 970]
total = sum(weekly_output)
average = total/len(weekly_output)
best = max(weekly_output)
worst = min(weekly_output)
print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Best: {best}")
print(f"Worst: {worst}")