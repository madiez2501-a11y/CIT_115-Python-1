#Author - Michael Diez
#Code Temp. Coverter

print("Michael's Temp Coverter")
fltTemp =float(input("Enter Temp.:"))
intTempType =input("Is the temp F for Fahrenheit or C for Celsius?:")
if intTempType not in ("f", "c", "F","C"):
    print("You must enter a F or C")
elif intTempType in ("f" "F"):
    if fltTemp > 212:
        print("Temp can not be > 212")
    else:
        fltCelsius = (5.0 / 9.0)*(fltTemp-32.0)
        print(f"The Celsius equvalent is: {fltCelsius:.1f}")
elif intTempType in ("C" "c"):
    if fltTemp > 100:
        print("Temp can bot be > 100")
    else:
        fltFahrenheit = (9.0 / 5.0)*fltTemp+32.0
        print(f"The Fahrenheit equivalent is: {fltFahrenheit:.1f}")
        
        
