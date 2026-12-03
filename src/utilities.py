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
        for row in csv.DictReader(f):  # goes through the rows in the csv file
            for column, value in row.items():  # goes through the columns And rows, takes the values
                school_sample_data_creds.setdefault(column, []).append(value)
                # ".setdefault" method returns the value of the item with the specified key
                # inside is keyname, then value
    return school_sample_data_creds

    # if you want to find a specific key in the dictionary, this is an example:
    # print(school_sample_data["Email"][0])
    # prints out david.williams@example.edu
    # print(school_sample_data["First_Name"][0])
    # prints out David


# THIS IS FOR DATA 100 STUDENTS
def school_sample_100():
    school_sample_data_100 = {}

    with open(students_file_path, newline="") as f:
        for row in csv.DictReader(f):  # goes through the rows in the csv file
            for column, value in row.items():  # goes through the columns And rows, takes the values
                school_sample_data_100.setdefault(column, []).append(value)
    return school_sample_100()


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
    print(username)
    print(password)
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
    pass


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
