# ======================
#  * Teacher Functions *
# ======================

def show_teacher_menu(teacher_name, subject):
    print("""==============================================================================
                      ACADEMIC COMMAND CENTER - TEACHER                       
==============================================================================""")
    print("Email: " + "username")
    print() # will print account roles
    print() # will print teachers subject
    print("""1. View Math Student Roster (100 students)
2. View Math Schoolwide Gradebook
3. View One Student's Math Assessment Scores
4. View Math Performance Summary
5. Students Below Math Threshold
6. Change My Password
7. Switch to Advisor Dashboard
8. Logout
""")

    teacher_menu_choice = input("Select an option(1 - 8): ")

    pass


def show_teacher_subject_roster(teacher_name, subject, roster_rows):
    # teacher name, what subject they teach, and then the rosters of the students
    pass


def show_teacher_gradebook(teacher_name, subject, grade_rows):
    # teacher name, what subject they teach, then the grades each student has
    pass


def show_teacher_student_subject_detail(teacher_name, subject, student_detail):
    # teacher name, what subject they teach, then the students grade details
    pass


def show_teacher_subject_performance(subject, summary):
    # teachers subject, then a summary (ex: average, who failed, total students, etc)
    pass


def show_teacher_students_below_threshold(subject, threshold, flagged_students):
    # teachers subject, threshold(who's below and who's not), and the students who are below the threshold
    pass
