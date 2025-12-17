# Author: Michael Diez
# LIfe and Real Estate Analyzer

def getFloatInput(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Input number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input, please enter numeric value.")

def getMedian(values):
    sorted_values = sorted(values)
    n = len(sorted_values)
    mid = n // 2

    if n % 2 == 1:
        return sorted_values[mid]
    else:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2

def main():
    sales_values = []

    while True:
        fSalesPrice = getFloatInput("Enter property sales value: ")
        sales_values.append(fSalesPrice)

        while True:
            another = input("Enter another value Y or N: ").strip().lower()
            if another in ['y', 'n']:
                break
            else:
                print("Please enter Y or N.")
        if another == 'n':
            break

    sales_values.sort()

    print("\nSorted Sales Values:")
    for val in sales_values:
        print(f"${val:,.2f}")

    minimum = min(sales_values)
    maximum = max(sales_values)
    total = sum(sales_values)
    average = total / len(sales_values)
    median = getMedian(sales_values)
    commission = total * 0.03

    print("\nIn Summary:")
    print(f"Minimum Value:    ${minimum:,.2f}")
    print(f"Maximum Value:    ${maximum:,.2f}")
    print(f"Total Value:      ${total:,.2f}")
    print(f"Average Value:    ${average:,.2f}")
    print(f"Median Value:     ${median:,.2f}")
    print(f"Commission Value: ${commission:,.2f}")

if __name__ == "__main__":
    main()
