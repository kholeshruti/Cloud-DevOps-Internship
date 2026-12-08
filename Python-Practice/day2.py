name = str(input("Enter your name: "))
marks = int(input("Enter your marks: "))

print("\nStudent Name:", name)
if marks < 0 or marks > 100:
    print("Invalid marks.")
elif marks >= 90:
    print("Excellent")
elif marks >= 75:
    print("Very Good")
elif marks >= 50:
    print("Pass")
else:
    print("Fail")
