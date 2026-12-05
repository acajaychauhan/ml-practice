count = int(input("How many workers? "))
rate = 4.5
workers = []
for i in range(count):
    name = input("Name: ")
    pieces = int(input("Pieces: "))
    workers.append({"name": name, "pieces": pieces})
total = 0
for worker in workers:
    wage = worker["pieces"] * rate
    print(f"{worker["name"]}: Rs.{wage:,.2f}")
    total += wage
print(f"Total : Rs.{total:,.2f}")
