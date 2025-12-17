#Author: Michael Diez
#Purpose: Paint Job with Function and Outputs Files

def getFloatInput(sPrompt):
#This would prompt for float, validating it, then returning the value
    while True:
        try:
            fValue = float(input(sPrompt + ": "))
            
            if fValue <= 0:
                print("Error: Value must be positive and non-zero.")
            else:
                return fValue
        except ValueError:
            print("Error: Please enter a valid numeric value.")

import math

def getGallonsOfPaint(fSquareFeet, fFeetPerGallon):
    return math.ceil(fSquareFeet / fFeetPerGallon)

def getLaborHours(fLaborHoursPerGallon, iTotalGallons):
    return fLaborHoursPerGallon * iTotalGallons

def getLaborCost(fLaborHours, fLaborChargePerHour):
    return fLaborHours * fLaborChargePerHour

def getPaintCost(iTotalGallons, fPaintPrice):
    return iTotalGallons * fPaintPrice

def getSalesTax(sState):
    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0

def showCostEstimate(sCustomerLastName, fPaintCost, fLaborCost, fSalesTaxRate):
    fSubtotal = fPaintCost + fLaborCost
    fTaxAmount = fSubtotal * fSalesTaxRate
    fTotalCost = fSubtotal + fTaxAmount

    sOutput = (
        f"Paint Job Estimate for {sCustomerLastName}\n"
        f"----------------------------------------\n"
        f"Paint Cost: ${fPaintCost:.2f}\n"
        f"Labor Cost: ${fLaborCost:.2f}\n"
        f"Subtotal:   ${fSubtotal:.2f}\n"
        f"Sales Tax:  ${fTaxAmount:.2f}\n"
        f"Total Cost: ${fTotalCost:.2f}\n"
    )

    print(sOutput)

    sFileName = sCustomerLastName + "_PaintJobOutput.txt"
    with open(sFileName, "w") as fOut:
        fOut.write(sOutput)

    print(f"Output file created: {sFileName}")

def main():
    fSquareFeet = getFloatInput("Enter wall space in square feet")
    fPaintPrice = getFloatInput("Enter feet price per gallon")
    fFeetPerGallon = getFloatInput("Enter feet per gallon")
    fLaborHoursPerGallon = getFloatInput("How many labor hours per gallon")
    fLaborChargePerHour = getFloatInput("Labor charge per hour")

    sState = input("State job is in: ")
    sCustomerLastName = input("Customer's Last Name: ")

    iTotalGallons = getGallonsOfPaint(fSquareFeet, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborHoursPerGallon, iTotalGallons)
    fLaborCost = getLaborCost(fLaborHours, fLaborChargePerHour)
    fPaintCost = getPaintCost(iTotalGallons, fPaintPrice)
    fSalesTaxRate = getSalesTax(sState)

    showCostEstimate(sCustomerLastName, fPaintCost, fLaborCost, fSalesTaxRate)

if __name__ == "__main__":
    main()




