try:
    name=input("enter your name:")
    rollno=int(input("enter roll no:"))
    marks=int(input("enter marks:"))

    if any(char.isdigit() for char in name):
        raise ValueError("invalid name")
    if rollno < 0:
        raise ValueError("invalid rollno")
    if marks < 0 or marks > 100:
        raise ValueError("marks should be between 1 and 100")
    if marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 40:
        grade = "C"
    else:
        grade = "F"
    


except ValueError as e:
    print(e)
else:
    print("name:",name)
    print("rollno",rollno)
    print("marks",marks)
    print("grade",grade)
finally:
    print("program complete")