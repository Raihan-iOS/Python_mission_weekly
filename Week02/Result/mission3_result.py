num_students = int(input("Kotojon student ache? "))

if num_students <= 0:
    print("Kono student nei.")
else:
    total_marks = 0
    highest_marks = -1
    highest_student = ""
    lowest_marks = 101
    lowest_student = ""

    pass_count = 0
    fail_count = 0
    a_plus_count = 0

    records = []

    for i in range(1, num_students + 1):
        name = input(f"\nStudent {i}-er name: ")

        marks = float(input(f"{name}-er marks (0-100): "))
        while marks < 0 or marks > 100:
            print("Invalid marks! 0-100-er moddhe dite hobe.")
            marks = float(input(f"{name}-er marks abar din (0-100): "))

        # Grade & GPA calculation
        if marks >= 80:
            grade = "A+"
            gpa = 5.00
            a_plus_count += 1
            pass_count += 1
        elif marks >= 70:
            grade = "A"
            gpa = 4.00
            pass_count += 1
        elif marks >= 60:
            grade = "A-"
            gpa = 3.50
            pass_count += 1
        elif marks >= 50:
            grade = "B"
            gpa = 3.00
            pass_count += 1
        elif marks >= 40:
            grade = "C"
            gpa = 2.00
            pass_count += 1
        elif marks >= 33:
            grade = "D"
            gpa = 1.00
            pass_count += 1
        else:
            grade = "F"
            gpa = 0.00
            fail_count += 1

        total_marks += marks

        if marks > highest_marks:
            highest_marks = marks
            highest_student = name

        if marks < lowest_marks:
            lowest_marks = marks
            lowest_student = name

        records.append((name, marks, grade, gpa))

    # Table-like output using f-string alignment
    print("\n--- Result Sheet ---")
    print(f"{'Name':<12} {'Marks':<8} {'Grade':<7} {'GPA':<6}")
    print("-" * 35)
    for name, marks, grade, gpa in records:
        print(f"{name:<12} {marks:<8.2f} {grade:<7} {gpa:<6.2f}")

    average_marks = total_marks / num_students

    print("\n--- Class Summary ---")
    print(f"Average marks: {average_marks:.2f}")
    print(f"Highest marks: {highest_student} ({highest_marks})")
    print(f"Lowest marks: {lowest_student} ({lowest_marks})")
    print(f"Pass: {pass_count} jon, Fail: {fail_count} jon")
    print(f"A+ peyeche: {a_plus_count} jon")