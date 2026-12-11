# ======================
#  * Teacher Functions *
# ======================
import universal


def show_teacher_menu(username, user_data):
    teacher_email = user_data.get("Email", username)
    teacher_role = user_data.get("Access_Levels", "Teacher")
    subject = user_data.get("Assigned_Subject")

    while True:

        print(f""" 
    ==============================================================================
                          ACADEMIC COMMAND CENTER - TEACHER                       
    ==============================================================================
    Email: {teacher_email}
    Account Roles: {teacher_role}
    Assigned Subject: {subject}
    
    1. View Math Student Roster (100 students)
    2. View Math Schoolwide Gradebook
    3. View One Student's Math Assessment Scores
    4. View Math Performance Summary
    5. Students Below Math Threshold
    6. Change My Password
    7. Switch to Advisor Dashboard
    8. Logout
    
    Select an option (1-8): _ """)

        teacher_menu_choice = input("Select an option(1 - 8): ")

        if teacher_menu_choice == "8":
            print('logging out...')
            break
        elif teacher_menu_choice == "7":
            print(show_advisor_menu())
        elif teacher_menu_choice == "6":
            print(universal.show_change_password_screen())
        elif teacher_menu_choice == "5":
            print(show_teacher_students_below_threshold())
        elif teacher_menu_choice == "4":
            print(show_advisor_group_summary())
        elif teacher_menu_choice == "3":
            print(show_teacher_student_subject_detail())
        elif teacher_menu_choice == "2":
            print(show_teacher_subject_performance())
        elif teacher_menu_choice == "1":
            print(show_teacher_subject_roster())
        else:
            print(f'option {teacher_menu_choice} is not hooked up yet or invalid, try again')
            return

    pass


def show_teacher_subject_roster(teacher_name, subject, roster_rows):
    print("""
==============================================================================
                       MATH - SCHOOLWIDE STUDENT ROSTER                       
==============================================================================
Subject Owner: Theo Bennett
Assigned Subject: Math | Students: 100
Page 1 of 10

Student                  |  Grade Level |  Math Avg
-------------------------+--------------+----------
Scarlett Allen           |           10 |      87.0
Kaitlyn Armstrong        |            9 |      89.0
Isaac Bailey             |           12 |      91.7
Jasmine Baker            |            9 |      63.7
Layla Barnes             |            9 |      81.7
Addison Bell             |           12 |      90.3
Aaron Brooks             |            9 |      75.1
Ava Brooks               |           11 |      99.9
Daniel Brown             |            9 |      88.0
Leo Bryant               |           12 |      91.1

Next (N) | Previous (P) | Back (B): _
""")


def show_teacher_gradebook(teacher_name, subject, grade_rows):
    print("""
==============================================================================
                      MATH - SEVEN ASSESSMENT GRADEBOOK                       
==============================================================================
Teacher: Theo Bennett | Students: 100 | Page 1 of 17

Student              |  S1 |  S2 |  S3 |  S4 |  S5 |  S6 |  S7 |    Avg
---------------------+-----+-----+-----+-----+-----+-----+-----+-------
Scarlett Allen       |  86 |  79 |  87 |  91 |  86 |  93 |  87 |   87.0
Kaitlyn Armstrong    |  95 |  97 |  86 |  79 |  79 |  99 |  88 |   89.0
Isaac Bailey         |  88 |  90 |  90 |  99 |  92 |  91 |  92 |   91.7
Jasmine Baker        |  63 |  61 |  70 |  62 |  66 |  68 |  56 |   63.7
Layla Barnes         |  83 |  85 |  84 |  82 |  71 |  88 |  79 |   81.7
Addison Bell         |  89 |  95 |  84 |  93 |  85 |  89 |  97 |   90.3

Only Math assessment scores are visible.
Next (N) | Back (B): _
""")


def show_teacher_student_subject_detail(teacher_name, subject, student_detail):
    print("""
==============================================================================
                         MATH - STUDENT SCORE DETAIL                          
==============================================================================
Teacher: Theo Bennett
Student Email: david.williams@example.edu
Student: David Williams | Grade Level: 9

Assessment   |   Math
-------------+-------
S1           |     80
S2           |     70
S3           |     73
S4           |     81
S5           |     78
S6           |     71
S7           |     71

Math Average: 74.9
No Science, English, History, or other subject values shown.
Return to Menu: press Enter
""")


def show_teacher_subject_performance(subject, summary):
    print("""
==============================================================================
                     MATHEMATICS - SCHOOLWIDE PERFORMANCE                     
==============================================================================
Students Enrolled: 100
Subject Mean: 82.6
Highest Student Average: 99.9
Lowest Student Average: 61.3

Letter     |  Students
-----------+----------
A          |        32
B          |        28
C          |        24
D          |        16
F          |         0

Students Below 70 in Math: 16
Only Math performance contributes to this report.
Return to Menu: press Enter
""")


def show_teacher_students_below_threshold(subject, threshold, flagged_students):
    print("""
==============================================================================
                       MATH - STUDENTS NEEDING SUPPORT                        
==============================================================================
Enter threshold (0-100): 75
Include Math average below 75:

Student                |    Grade |  Math Avg
-----------------------+----------+----------
Ellie Ross             |        9 |      61.3
Gabriel Ramirez        |       11 |      62.3
Ruby Sanders           |        9 |      62.3
Sarah Griffin          |       10 |      63.1
Jasmine Baker          |        9 |      63.7
Anthony Coleman        |       10 |      63.7
Thomas Harrison        |       12 |      64.1
Ethan Murphy           |       11 |      64.4
Julian Richardson      |       10 |      66.0

Matching Students: 22
Back to Menu: press Enter
""")


# ======================
#     *  Advisor  *
# ======================

def show_advisor_menu(admin_menu_choice):
    print("""
==============================================================================
                       ACADEMIC COMMAND CENTER - ADMIN                        
==============================================================================""")
    # credientials = school_sample_cred()
    # login, password = show_login_screen()
    # print("Email: " + login)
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
    print(""" 
==============================================================================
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
    print("""
==============================================================================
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
    print("""
==============================================================================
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
    print("""
==============================================================================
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


teacher_credential = {
    'Access_levels': 'teacher', 'assigned_subject': 'Math',
    'Email': 'rafael.silva@example.edu',
    'First_Name': 'Rafael',
    'Last_Name': 'Silva',
    'Password': 'rsilva6591'
}

student_data = {'Advisor_Email': 'rafael.silva@example.edu',
                'Art': '75; 75; 73; 70; 78; 64; 84',
                'Email': 'mateo.salazar@example.edu',
                'English': '79; 78; 76; 78; 81; 86; 85',
                'First_Name': 'Mateo',
                'Foreign_Language': '77; 84; 75; 73; 75; 68; 70',
                'Grade_Level': '10',
                'History': '87; 74; 86; 77; 82; 74; 80',
                'Last_Name': 'Salazar',
                'Math': '77; 71; 75; 75; 83; 67; 62',
                'P.E.': '71; 84; 78; 85; 73; 73; 67',
                'Science': '60; 67; 70; 66; 72; 55; 59'
                }
