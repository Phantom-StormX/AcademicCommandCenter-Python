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

def show_advisor_menu(admin_menu_choice):
    print("""==============================================================================
                       ACADEMIC COMMAND CENTER - ADMIN                        
==============================================================================""")
    credientials = school_sample_cred()
    login, password = show_login_screen()
    print("Email: " + login)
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
    print(""" ==============================================================================
                              MY ADVISEE ROSTER                               
==============================================================================
Advisor: Amara Okafor | Students: 8

Student                  |   Grade | Overall Avg
-------------------------+---------+------------
Adrian Edwards           |       9 |        88.0
Evelyn Evans             |      11 |        90.3
William Gutierrez        |      10 |        89.4
Wyatt Kim                |       9 |        82.1
James Morales            |      11 |        74.3
Ruby Sanders             |       9 |        70.7
Hudson Torres            |      11 |        81.6
Michael Wilson           |       9 |        92.8

Records filtered by Advisor Email.
Return to Advisor Menu: press Enter""")


def show_advisor_student_averages(advisor_name, student_report):
    print("""==============================================================================
                          ADVISEE - COURSE AVERAGES                           
==============================================================================
Advisor: Amara Okafor
Student: Adrian Edwards | Grade 9

Subject             |   Average |    Target |    Gap
--------------------+-----------+-----------+-------
Math                |      92.4 |     100.0 |    7.6
Science             |      83.9 |      93.9 |   10.0
Foreign Language    |      92.6 |     100.0 |    7.4
History             |      79.9 |      89.9 |   10.0
English             |      82.7 |      92.7 |   10.0
Art                 |      89.9 |      99.9 |   10.0
P.E.                |      95.0 |     100.0 |    5.0

Overall Average: 88.0
Return to Advisor Menu: press Enter""")


def show_advisor_group_summary(advisor_name, summary):
    print("""==============================================================================
                        MY ADVISORY GROUP PERFORMANCE                         
==============================================================================
Advisor: Amara Okafor
Assigned Students: 8
Group Overall Mean: 83.7

Grade Level  |  Students
-------------+----------
9            |         4
10           |         1
11           |         3
12           |         0

Advisees with any course average below 70:
1
Return to Advisor Menu: press Enter
""")


def show_advisor_support_list(advisor_name, threshold, flagged_advisees):
    print("""==============================================================================
                      ADVISEES - COURSE AVERAGE BELOW 75                      
==============================================================================
Advisor: Amara Okafor | Threshold: 75

Student                 | Subject           |  Average
------------------------+-------------------+---------
Ruby Sanders            | Math              |     62.3
Ruby Sanders            | History           |     63.7
Ruby Sanders            | English           |     68.0
Ruby Sanders            | Science           |     70.4
James Morales           | History           |     70.6
James Morales           | Foreign Language  |     72.3
Ruby Sanders            | P.E.              |     73.1
James Morales           | Art               |     73.7
James Morales           | Science           |     74.9

Low-Subject Records: 9
Distinct Advisees Flagged: 2
Return to Advisor Menu: press Enter""")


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
