#Author Michael Diez
#Compound Intrest with Loops

def get_positive_float(str_prompt):
    while True:
        try:
            value = float(input(str_prompt))
            if value <= 0:
                print("Input should be a positive numerical value")
            else:
                return value
        except ValueError:
            print("Invalid  input. Please enter a numeric value.")

def get_positive_int(str_prompt):
    while True:
        try:
            value = int(input(str_prompt))
            if value <= 0:
                print("Input should be a positve whole number.")
            else:
                return value
        except ValueError:
             print("Invalid input. Please enter a whole number.")
flt_Deposit = get_positive_float("What is the Original Deposit (positive value):")
flt_InterestRate = get_positive_float("What is the Interest Rate (positive value):")
int_months = get_positive_int("What is the Number of Months (positive value):")
flt_Goal = get_positive_float("What is the Goal Amount (Can enter 0 but not negative):")

flt_MonthRate = (flt_InterestRate / 100) / 12

print("Gets compounded by", flt_MonthRate, "Every month")
flt_Balance = flt_Deposit
for int_months in range(1, int_months + 1):
    flt_InterestRate = flt_Balance * flt_MonthRate
    flt_Balance += flt_InterestRate
    print(f"month {int_months}: 4{flt_Balance:,.2f}")

flt_Balance = flt_Deposit
int_GoalMonths = 0
while flt_Balance < flt_Goal:
    flt_InterestRate = flt_Balance * flt_MonthRate
    flt_Balance += flt_InterestRate
    int_GoalMonths += 1

print("Goal Projection")
print(f"It will take about {int_GoalMonths:,} month(s) to reach your goal of ${flt_Goal:,.2f}")

    

