#Author - Michael Diez
#Purpose - Code Grade Analyzer

print("Code Grade Analyzer")

StudentName = input("What is tester's name:")

intTest_1 =int(input("Test 1 Score:"))
intTest_2 =int(input("Test 2 Score:"))
intTest_3 =int(input("Test 3 Score:"))
intTest_4 =int(input("Test 4 Score:"))

if intTest_1 < 0 or intTest_2 < 0 or intTest_3 < 0 or intTest_4 < 0:
    print("Test scores must be greater than 0")
    exit()

strDropLowest = input("Drop the lowest score? (Y/N): ").upper()

if strDropLowest not in ("Y", "N"):
    print("Enter Y or N to Drop the lowest Grade.")
    exit()

if strDropLowest == "Y":
    if intTest_1 <= intTest_2 and intTest_1 <= intTest_3 and intTest_1 <= intTest_4:
        fltAverage = (intTest_2 + intTest_3 + intTest_4)/3
    elif intTest_2 <= intTest_1 and intTest_2 <= intTest_3 and intTest_2 <= intTest_4:
        fltAverage = (intTest_1 + intTest_3 + intTest_4)/3
    elif intTest_3 <= intTest_1 and intTest_3 <= intTest_2 and intTest_3 <= intTest_4:
        fltAverage = (intTest_1 + intTest_2 + intTest_4)/3
    elif intTest_4 <= intTest_1 and intTest_4 <= intTest_2 and intTest_4 <= intTest_3:
        fltAverage = (intTest_1 + intTest_2 + intTest_3)/3
else:
    fltAverage = (intTest_1 + intTest_2 + intTest_3 + intTest_4)/4

if fltAverage >= 97.0:
    strGrade = "A+"
elif fltAverage >= 94.0:
    strGrade = "A"
elif fltAverage >= 90.0:
    strGrade = "A-"
elif fltAverage >= 87.0:
    strGrade = "B+"
elif fltAverage >= 84.0:
    strGrade = "B"
elif fltAverage >= 80.0:
    strGrade = "B-"
elif fltAverage >= 77.0:
    strGrade = "C+"
elif fltAverage >= 74.0:
    strGrade = "C"
elif fltAverage >= 70.0:
    strGrade = "C-"
elif fltAverage >= 67.0:
    strGrade = "D+"
elif fltAverage >= 64.0:
    strGrade = "D"
elif fltAverage >= 60.0:
    strGrade = "D-"
else:
    strGrade = "F"

print("Grade Report")
print("Student Name:", StudentName)
print("Average Score: {:.1f}".format(fltAverage))
print("Grades for test:", strGrade)
