students = [
    {
        "admission_no": "SIF0001",
        "name": "Manushi Rathnayake",
        "birthday": "25/12/2007",
        "lectures": ["Python Programming", "Mathematics", "Computer Systems"],
        "attendance": []
    },
    {
        "admission_no": "SIF0002",
        "name": "Kasun Silva",
        "birthday": "14/03/2007",
        "lectures": ["Python Programming", "Mathematics"],
        "attendance": []
    },
    {
        "admission_no": "SIF0003",
        "name": "Kavindi Perera",
        "birthday": "02/08/2007",
        "lectures": ["Python Programming", "Computer Systems"],
        "attendance": []
    },
    {
        "admission_no": "SIF0004",
        "name": "Nimal Fernando",
        "birthday": "18/05/2007",
        "lectures": ["Mathematics", "Database Systems"],
        "attendance": []
    },
    {
        "admission_no": "SIF0005",
        "name": "Nethmi Jayasinghe",
        "birthday": "09/10/2007",
        "lectures": ["Python Programming", "Database Systems"],
        "attendance": []
    },
    {
        "admission_no": "SIF0006",
        "name": "Dulanjana Perera",
        "birthday": "30/01/2007",
        "lectures": ["Computer Systems", "Database Systems"],
        "attendance": []
    },
    {
        "admission_no": "SIF0007",
        "name": "Shenal Wickramasinghe",
        "birthday": "21/07/2007",
        "lectures": ["Python Programming", "Mathematics", "Database Systems"],
        "attendance": []
    },
    {
        "admission_no": "SIF0008",
        "name": "Tharushi Abeykoon",
        "birthday": "11/11/2007",
        "lectures": ["Mathematics", "Computer Systems"],
        "attendance": []
    }
]
lectures = ["Mathematics", "English", "Computer Science", "Futher Mathematics"]


def calculate_percentage(present, total):
    if total == 0:
        return 0
    return (present / total) * 100


def get_status(percentage):
    if percentage >= 80:
        return "Excellent"
    elif percentage >= 60:
        return "Good"
    elif percentage >= 40:
        return "Needs Attention"
    else:
        return "Critical / At Risk"


def get_valid_date(message):
    while True:
        date_text = input(message)

        if len(date_text) == 10 and date_text[2] == "/" and date_text[5] == "/":
            day = date_text[0:2]
            month = date_text[3:5]
            year = date_text[6:10]

            if day.isdigit() and month.isdigit() and year.isdigit():
                day = int(day)
                month = int(month)
                year = int(year)

                if day >= 1 and day <= 31 and month >= 1 and month <= 12 and year >= 2000:
                    return date_text
                else:
                    print("Invalid date values.")
            else:
                print("Date must contain numbers only.")
        else:
            print("Invalid date format. Please use DD/MM/YYYY.")


def create_admission_number():
    while True:
        number = input("Enter Admission Number digits only: ")

        if number.isdigit() and len(number) == 4:
            return "SIF" + number
        else:
            print("Please enter exactly 4 digits. Example: 0001")


def select_lecture():
    while True:
        print("\nSelect Lecture")

        number = 1
        for lecture in lectures:
            print(str(number) + ". " + lecture)
            number = number + 1

        choice = input("Enter lecture number: ")

        if choice.isdigit():
            choice = int(choice)

            if choice >= 1 and choice <= len(lectures):
                return lectures[choice - 1]
            else:
                print("Invalid lecture number.")
        else:
            print("Please enter a number.")


def find_student_by_admission(admission_no):
    for student in students:
        if student["admission_no"].lower() == admission_no.lower():
            return student

    return None


def get_attendance_input():
    while True:
        status = input("Present(1) / Absent(0): ")

        if status == "1":
            return 1
        elif status == "0":
            return 0
        else:
            print("Enter 1 for Present or 0 for Absent.")


def add_new_student():
    print("\nAdd New Student")

    admission_no = create_admission_number()

    existing_student = find_student_by_admission(admission_no)

    if existing_student is not None:
        print("This admission number already exists.")
        return

    name = input("Enter Student Name: ").title()
    birthday = get_valid_date("Enter Birthday (DD/MM/YYYY): ")

    selected_lectures = []

    print("\nSelect lectures for this student:")

    for lecture in lectures:
        while True:
            choice = input("Does this student study " + lecture + "? (yes/no): ").lower()

            if choice == "yes":
                selected_lectures.append(lecture)
                break
            elif choice == "no":
                break
            else:
                print("Please enter yes or no.")

    if len(selected_lectures) == 0:
        print("Student must study at least one lecture.")
        return

    student = {
        "admission_no": admission_no,
        "name": name,
        "birthday": birthday,
        "lectures": selected_lectures,
        "attendance": []
    }

    students.append(student)

    print("Student added successfully.")
    print("Admission Number:", admission_no)


def mark_daily_attendance():
    print("\nMark Daily Student Attendance")

    if len(students) == 0:
        print("No students found. Please add students first.")
        return

    date = get_valid_date("Enter Date (DD/MM/YYYY): ")
    lecture = select_lecture()

    found_students = False

    for student in students:
        if lecture in student["lectures"]:
            found_students = True

            print("\n" + student["admission_no"] + " - " + student["name"])

            status = get_attendance_input()

            existing_record = None

            for record in student["attendance"]:
                if record["date"] == date and record["lecture"] == lecture:
                    existing_record = record

            if existing_record is not None:
                existing_record["status"] = status
            else:
                new_record = {
                    "date": date,
                    "lecture": lecture,
                    "status": status
                }

                student["attendance"].append(new_record)

    if found_students == True:
        print("\nAttendance saved successfully.")
    else:
        print("No students are registered for this lecture.")


def view_overall_attendance_records():
    print("\nOverall Attendance Records and Lecture Analysis")

    has_records = False

    for lecture in lectures:
        print("\nLecture:", lecture)

        lecture_has_records = False

        dates_checked = []

        for student in students:
            for record in student["attendance"]:
                if record["lecture"] == lecture:
                    if record["date"] not in dates_checked:
                        dates_checked.append(record["date"])

        total_percentage = 0
        date_count = 0

        highest_date = ""
        highest_percentage = -1

        lowest_date = ""
        lowest_percentage = 101

        for date in dates_checked:
            present = 0
            total = 0
            present_students = []
            absent_students = []

            for student in students:
                for record in student["attendance"]:
                    if record["lecture"] == lecture and record["date"] == date:
                        total = total + 1

                        if record["status"] == 1:
                            present = present + 1
                            present_students.append(student)
                        else:
                            absent_students.append(student)

            if total > 0:
                has_records = True
                lecture_has_records = True

                percentage = calculate_percentage(present, total)

                total_percentage = total_percentage + percentage
                date_count = date_count + 1

                if percentage > highest_percentage:
                    highest_percentage = percentage
                    highest_date = date

                if percentage < lowest_percentage:
                    lowest_percentage = percentage
                    lowest_date = date

                print("\nDate:", date)
                print("Present Students:", str(present) + " / " + str(total))
                print("Daily Attendance Rate:", str(round(percentage, 2)) + "%")
                print("Status:", get_status(percentage))

                print("\nPresent Students:")
                if len(present_students) == 0:
                    print("No present students.")
                else:
                    for student in present_students:
                        print("-", student["admission_no"], "-", student["name"])

                print("\nAbsent Students:")
                if len(absent_students) == 0:
                    print("No absent students.")
                else:
                    for student in absent_students:
                        print("-", student["admission_no"], "-", student["name"])

        if lecture_has_records == True:
            average = total_percentage / date_count

            print("\nOverall", lecture, "Analysis")
            print("Average Attendance Rate:", str(round(average, 2)) + "%")
            print("Highest Daily Attendance:", str(round(highest_percentage, 2)) + "% on " + highest_date)
            print("Lowest Daily Attendance:", str(round(lowest_percentage, 2)) + "% on " + lowest_date)
            print("Lecture Status:", get_status(average))
        else:
            print("No attendance records for this lecture.")

    if has_records == False:
        print("\nNo attendance records available yet.")


def search_student():
    print("\nSearch Student")

    if len(students) == 0:
        print("No students found.")
        return

    keyword = input("Enter admission number or part of student name: ").lower()

    found = False

    for student in students:
        admission = student["admission_no"].lower()
        name = student["name"].lower()

        if keyword in admission or keyword in name:
            found = True

            print("\nStudent Found")
            print("Admission No:", student["admission_no"])
            print("Name:", student["name"])
            print("Birthday:", student["birthday"])
            print("Lectures:", ", ".join(student["lectures"]))

    if found == False:
        print("No matching student found.")


def view_individual_student_analysis():
    print("\nIndividual Student Attendance Analysis")

    admission_no = input("Enter full Admission Number, example SIF0001: ")

    student = find_student_by_admission(admission_no)

    if student is None:
        print("Student not found.")
        return

    print("\nAdmission No:", student["admission_no"])
    print("Name:", student["name"])
    print("Birthday:", student["birthday"])

    total_present_all = 0
    total_classes_all = 0

    for lecture in student["lectures"]:
        present = 0
        total = 0

        for record in student["attendance"]:
            if record["lecture"] == lecture:
                total = total + 1

                if record["status"] == 1:
                    present = present + 1

        percentage = calculate_percentage(present, total)

        print("\nLecture:", lecture)
        print("Present Days:", present)
        print("Absent Days:", total - present)
        print("Percentage:", str(round(percentage, 2)) + "%")
        print("Status:", get_status(percentage))

        total_present_all = total_present_all + present
        total_classes_all = total_classes_all + total

    overall_percentage = calculate_percentage(total_present_all, total_classes_all)

    print("\nOverall Attendance Percentage:", str(round(overall_percentage, 2)) + "%")
    print("Overall Status:", get_status(overall_percentage))


def calculate_attendance_percentage():
    print("\nCalculate Attendance Percentage")

    if len(students) == 0:
        print("No students found.")
        return

    for student in students:
        print("\n" + student["admission_no"] + " - " + student["name"])

        for lecture in student["lectures"]:
            present = 0
            total = 0

            for record in student["attendance"]:
                if record["lecture"] == lecture:
                    total = total + 1

                    if record["status"] == 1:
                        present = present + 1

            percentage = calculate_percentage(present, total)

            print(lecture + ":", str(round(percentage, 2)) + "%")


def show_highest_attendance_by_lecture():
    print("\nHighest Attendance By Lecture")

    for lecture in lectures:
        highest_student = None
        highest_percentage = -1

        for student in students:
            if lecture in student["lectures"]:
                present = 0
                total = 0

                for record in student["attendance"]:
                    if record["lecture"] == lecture:
                        total = total + 1

                        if record["status"] == 1:
                            present = present + 1

                percentage = calculate_percentage(present, total)

                if total > 0:
                    if percentage > highest_percentage:
                        highest_percentage = percentage
                        highest_student = student

        if highest_student is not None:
            print("\nLecture:", lecture)
            print("Highest Student:", highest_student["admission_no"], "-", highest_student["name"])
            print("Percentage:", str(round(highest_percentage, 2)) + "%")
        else:
            print("\n" + lecture + ": No attendance records available.")


def show_lowest_attendance_by_lecture():
    print("\nLowest Attendance By Lecture")

    for lecture in lectures:
        lowest_student = None
        lowest_percentage = 101

        for student in students:
            if lecture in student["lectures"]:
                present = 0
                total = 0

                for record in student["attendance"]:
                    if record["lecture"] == lecture:
                        total = total + 1

                        if record["status"] == 1:
                            present = present + 1

                percentage = calculate_percentage(present, total)

                if total > 0:
                    if percentage < lowest_percentage:
                        lowest_percentage = percentage
                        lowest_student = student

        if lowest_student is not None:
            print("\nLecture:", lecture)
            print("Lowest Student:", lowest_student["admission_no"], "-", lowest_student["name"])
            print("Percentage:", str(round(lowest_percentage, 2)) + "%")
            print("Status:", get_status(lowest_percentage))
        else:
            print("\n" + lecture + ": No attendance records available.")


def update_attendance_record():
    print("\nUpdate / Correct Attendance Record")

    admission_no = input("Enter full Admission Number, example SIF0001: ")

    student = find_student_by_admission(admission_no)

    if student is None:
        print("Student not found.")
        return

    date = get_valid_date("Enter Date (DD/MM/YYYY): ")
    lecture = select_lecture()

    for record in student["attendance"]:
        if record["date"] == date and record["lecture"] == lecture:
            print("Current Status:", record["status"])

            record["status"] = get_attendance_input()

            print("Attendance record updated successfully.")
            return

    print("Attendance record not found.")


def display_menu():
    print("\nSmart Student Attendance System")
    print("1. Mark Daily Student Attendance")
    print("2. View Overall Attendance Records and Lecture Analysis")
    print("3. Search Student")
    print("4. View Individual Student Attendance Analysis")
    print("5. Calculate Attendance Percentage")
    print("6. Show Highest Attendance by Lecture")
    print("7. Show Lowest Attendance by Lecture")
    print("8. Add New Student")
    print("9. Update / Correct Attendance Record")
    print("10. Exit")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            mark_daily_attendance()
        elif choice == "2":
            view_overall_attendance_records()
        elif choice == "3":
            search_student()
        elif choice == "4":
            view_individual_student_analysis()
        elif choice == "5":
            calculate_attendance_percentage()
        elif choice == "6":
            show_highest_attendance_by_lecture()
        elif choice == "7":
            show_lowest_attendance_by_lecture()
        elif choice == "8":
            add_new_student()
        elif choice == "9":
            update_attendance_record()
        elif choice == "10":
            print("\nThank you for using the Smart Student Attendance System.")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")


main()