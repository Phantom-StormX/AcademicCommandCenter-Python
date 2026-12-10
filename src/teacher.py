# ======================
#  * Teacher Functions *
# ======================
import utilities

def show_teacher_menu(username, user_data):
    teacher_email = user_data.get("Email",username)
    teacher_role = user_data.get("Access_Levels","Teacher")
    subject = user_data.get("Assigned_Subject")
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

    pass


def show_teacher_subject_roster(teacher_credentials, roster_rows):


    print(f"""==============================================================================
                       {teacher_credentials['Assigned_Subject']} - SCHOOLWIDE STUDENT ROSTER                       
==============================================================================
Subject Owner: {teacher_credentials['First_Name']} {teacher_credentials['Last_Name']}
Assigned Subject: {teacher_credentials['Assigned_Subject']} | Students: {len(roster_rows)}
Page 1 of 10

Student                  |  Grade Level |  Math Avg
-------------------------+--------------+----------""")
for student in roster_rows:
    print(f"{student['First_Name']} {student['Last_Name']} {student['Grade_Level']} {student['Average']}")
print("Next (N) | Previous (P) | Back (B): _")


def show_teacher_gradebook(teacher_credentials, subject, grade_rows):
    print(f"""==============================================================================
                       {subject}- SEVEN ASSESSMENT GRADEBOOK                       
==============================================================================
Teacher: {teacher_credentials['First_Name']} {teacher_credentials['Last_Name']}| Students: {grade_rows} | Page 1 of 17

Student              |  S1 |  S2 |  S3 |  S4 |  S5 |  S6 |  S7 |    Avg
---------------------+-----+-----+-----+-----+-----+-----+-----+-------""")
    for row in grade_rows:
        print(f"{row['First_Name']} {row['Last_Name']} {row['S1']} {row['S2']} {row['S3']} {row['S4']} {row['S5']} {row['S6']} {row['S7']} {row['Average']}")
print("""Only {subject} assessment scores are visible.
Next (N) | Back (B): _
""")



def show_teacher_student_subject_detail(teacher_credentials, subject, student_detail):
    print(f"""==============================================================================
                         {subject} - STUDENT SCORE DETAIL                          
==============================================================================
Teacher: {teacher_credentials ['First_Name']} {teacher_credentials['Last_Name']} 
Student Email: {student_detail ['Email']}
Student: {student_detail ['First_Name']} {student_detail ['Last_Name']} | Grade Level: {student_detail['Grade_Level']}

Assessment   | {subject}
-------------+-------
S1           |     {student_detail}
S2           |     {student_detail}
S3           |     {student_detail}
S4           |     {student_detail}
S5           |     {student_detail}
S6           |     {student_detail}
S7           |     {student_detail}

{subject} Average: {student_detail ['Average']}
No Science, English, History, or other subject values shown.
Return to Menu: press Enter
""")


def show_teacher_subject_performance(subject, summary):
    print(f"""==============================================================================
                     {subject} - SCHOOLWIDE PERFORMANCE                     
==============================================================================
Students Enrolled: {summary ['enrolled']}
Subject Mean: {summary ['mean']}
Highest Student Average: {summary ['highest']}
Lowest Student Average: {summary['lowest']}

Letter     |  Students
-----------+----------""")
    for letter in letters:
     print(f"{letter['A', 'B', 'C','D','F']} {summary[letter]}")
     print(""" Students Below 70 in {subject}: {summary ['below 70']}
     Only {subject} performance contributes to this report.
     Return to Menu: press Enter""")


def show_teacher_students_below_threshold(subject, threshold, flagged_students):
    print(f"""==============================================================================
                      {subject}  - STUDENTS NEEDING SUPPORT                        
==============================================================================
Enter threshold (0-100): {threshold}
Include {subject} average below {threshold}:

Student                |    Grade | {subject} Avg
-----------------------+----------+----------""")

for student in flagged_students:
    print(f"{student['First_Name']} {student ['Last_Name']} {student['Grade_Level']} {student['Average']}")

print(f""""
Matching Students: {len(flagged_students)} Back to Menu: press Enter""")



# ======================
#     *  Advisor  *
# ======================

def show_advisor_menu(admin_menu_choice):
    print("""==============================================================================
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
    print(f""" ==============================================================================
                              MY ADVISEE ROSTER                               
==============================================================================
Advisor: {advisor_name} | Students: {len(advisees)}

Student                  |   Grade | Overall Avg
-------------------------+---------+------------""")
    for student in advisees:
        print(f"{student['First_Name']} {student['Last_Name']} {student ['grade_Level']} {student['Overall_Avg']}")
    print("""Records filtered by Advisor Email.
Return to Advisor Menu: press Enter""")


def show_advisor_student_averages(advisor_name, student_report):
    print(f"""==============================================================================
                          ADVISEE - COURSE AVERAGES                           
==============================================================================
Advisor: {advisor_name}
Student: {student_report['First_Name']} {student ['Last_Name']} | Grade {student_report['Grade_Level']}

Subject             |   Average |    Target |    Gap
--------------------+-----------+-----------+-------""")

for course in student_report['course']:
        print(f" {student['Subject']} {course['Average']} {course['Target']} {student['Gap']}")

print("""Overall Average: 88.0
Return to Advisor Menu: press Enter""")


def show_advisor_group_summary(advisor_name, summary):
    print(f"""==============================================================================
                        MY ADVISORY GROUP PERFORMANCE                         
==============================================================================
Advisor: {advisor_name}
Assigned Students: {summary}
Group Overall Mean: {summary}

Grade Level  |  Students
-------------+----------""")
    for grande in levels:
        print(f"{grade} {summary['grade']}")
    print("""Advisees with any course average below 70: {summary}
Return to Advisor Menu: press Enter
""")


def show_advisor_support_list(advisor_name, threshold, flagged_advisees):
    print(f"""==============================================================================
                      ADVISEES - COURSE AVERAGE BELOW 75                      
==============================================================================
Advisor: {advisor_name} | Threshold: {threshold}

Student                 | Subject           |  Average
------------------------+-------------------+---------""")
    for record in flagged_advisees:
        print(f"{record['First_Name']} {record['Last_Name']} {record['Subject']} {record['Average']}")
        if name not in flagged_advisees:
            print("They are not flagged")




#Low-Subject Records: 9
#Distinct Advisees Flagged: 2
#Return to Advisor Menu: press Enter""")

if __name__ == "__main__":

    user_credentials = utilities.school_sample_cred()

    teacher_email = user_credentials.get("lucia.rivera.foreignlanguage@example.edu", "NOT FOUND")
    teacher_role = user_credentials.get("Access_Levels", "Teacher")
    subject = user_credentials.get("Assigned_Subject")

    data= utilities.school_sample_100()

    show_teacher_subject_roster(teacher_email,data)
