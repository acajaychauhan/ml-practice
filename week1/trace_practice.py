orders = [30, 50, 20, 60]
total = 0
big = 0
for qty in orders:
    total += qty
    if qty >= 50:
        big += 1
print(total, big)
