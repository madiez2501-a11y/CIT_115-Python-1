PV = float(input("Enter the starting principal: "))
R = float(input("Enter the annual interest rate (%): "))
r = R / 100
m = int(input("How many times per year is the interest compounded: "))
t = int(input("For how many years will the account earn interest: "))

FV = PV * (1 + r / m) ** (m * t)

print(f"At the end of {t} years you will have ${FV:.2f}")
