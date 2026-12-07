import csv

students_file_path = "../working_data/School_Sample_Data_100_Students.csv"
credentials_file_path = "../working_data/School_Sample_Data_Credentials.csv"


# / is the root of the current drive
# ./ is the current directory
# ../ is the parent of the current directory
# EX: current directory is source, parent would be academic command center

# THIS IS FOR THE DATA CREDENTIALS
def school_sample_cred():
    school_sample_data_creds = {}  # empty dictionary

    with open(credentials_file_path, newline="") as f:
        for row in csv.DictReader(f): # goes through the rows in the csv file
            email = row["Email"] # assigns dictionary key to emails
            school_sample_data_creds[email] = row # assigns the value as the rest of the information and shouldddd nest it(makes it into its own separate dictionary)
            # email is the key, row is the value
    return school_sample_data_creds


# THIS IS FOR DATA 100 STUDENTS
def school_sample_100():
    school_sample_data_100 = {}

    with open(students_file_path, newline="") as f:
        for row in csv.DictReader(f):
            email = row["Email"]
            school_sample_data_100[email] = row

    return school_sample_data_100


# ===========================
#   * Universal functions *
# ===========================

def show_login_screen():
    print(r'''
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~               ACADEMIC COMMAND CENTER - LOGIN                   ~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
''')
    username = input('Email:')
    password = input('Password: ')
    return username, password


def show_change_password_screen(account_email, role_label):
    pass


def show_invalid_selection(message):
    pass


def show_logout_message(account_name):
    pass


def show_access_denied(reason):
    pass


# ==========================
#   *  Teacher/Advisor  *
# ==========================

def show_role_selection_menu(account_name, available_roles):
    pass


# ======================
#      * Student *
# ======================

def show_student_menu(student_name):
    pass


def show_student_profile(profile):
    pass


def show_student_course_averages(student_name, course_averages):
    pass


def show_student_subject_scores(student_name, subject, scores):
    pass


def show_student_academic_goals(student_name, goals):
    pass


def show_student_study_plan(student_name, study_plan):
    pass


def show_student_performance_summary(student_name, summary):
    pass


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
    pass


def show_teacher_gradebook(teacher_name, subject, grade_rows):
    pass


def show_teacher_student_subject_detail(teacher_name, subject, student_detail):
    pass


def show_teacher_subject_performance(subject, summary):
    pass


def show_teacher_students_below_threshold(subject, threshold, flagged_students):
    pass


# ======================
#     *  Advisor  *
# ======================

def show_advisor_menu(advisor_name):
    print("""==============================================================================
                       ACADEMIC COMMAND CENTER - ADMIN                        
==============================================================================""")
    print("Email: " + "username")
    print("Access level: Admin")  # will print account roles
    print("""1. View All Students
2. View One Student's Complete Record
3. Grade-Level Overview
4. Schoolwide Subject Performance
5. Advisor Group Performance
6. Students With Course Average Below 70
7. Compare Subjects and Assigned Teachers
8. View Schoolwide Subject Owners
9. Change My Password
10. Logout""")
    admin_menu_choice = input("Select an option(1 - 10): ")


def show_advisor_roster(advisor_name, advisees):
    pass


def show_advisor_student_averages(advisor_name, student_report):
    pass


def show_advisor_group_summary(advisor_name, summary):
    pass


def show_advisor_support_list(advisor_name, threshold, flagged_advisees):
    pass


# ======================
#     *  Admin  *
# ======================
def show_admin_menu(admin_name):
    pass


def show_admin_all_students(student_directory):
    pass


def show_admin_student_record(student_record):
    pass


def show_admin_grade_level_overview(grade_level_summary):
    pass


def show_admin_schoolwide_subject_performance(subject_summaries):
    pass


def show_admin_advisor_group_performance(advisor_summaries):
    pass


def show_admin_students_below_70(flagged_students):
    pass


def show_admin_compare_subjects(subject_comparisons):
    pass


def show_admin_subject_owners(subject_owners):
    pass
