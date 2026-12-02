def rejection_percent(rejected, produced):
    return rejected / produced * 100

def wage(pieces, rate):
    return pieces * rate

def achievement(actual, planned):
    return actual / planned * 100

print(f"Rejection: {rejection_percent(36, 1200):.2f}%")
print(f"Wage: Rs {wage(1000, 4.5):,.2f}")
print(f"Achievement: {achievement(945, 1000):.2f}%")