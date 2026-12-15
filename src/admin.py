# ======================
#     *  Admin  *
# ======================
import utilities
import universal


def show_admin_menu(admin_username, admin_user_data):
    admin_email = admin_user_data.get("Email", admin_username)
    admin_role = admin_user_data.get("Access_Levels", "Admin")
    while True:
        print(f"""
    ==============================================================================
                           ACADEMIC COMMAND CENTER - ADMIN                        
    ==============================================================================
    Email: {admin_email}
    Access Level: {admin_role}
    
    1. View All Students
    2. View One Student's Complete Record
    3. Grade-Level Overview
    4. Schoolwide Subject Performance
    5. Advisor Group Performance
    6. Students With Course Average Below 70
    7. Compare Subjects and Assigned Teachers
    8. View Schoolwide Subject Owners
    9. Change My Password
    10. Logout
    """)
        admin_menu_choice = input("Select an option (1-10): ")
        if admin_menu_choice == "10":
            print('logging out...')
            break
        elif admin_menu_choice == "9":
            print(universal.show_change_password_screen())
        elif admin_menu_choice == "8":
            print()
        elif admin_menu_choice == "7":
            print()
        elif admin_menu_choice == "6":
            print()
        elif admin_menu_choice == "5":
            print()
        elif admin_menu_choice == "4":
            print()
        elif admin_menu_choice == "3":
            print()
        elif admin_menu_choice == "2":
            print()
        elif admin_menu_choice == "1":
            print()
        else:
            print(f'option {admin_menu_choice} is not hooked up yet or invalid, try again')
            return

    # need admins name, access level, then a list of what they need


def show_admin_all_students(student_directory):

    print(f"""==============================================================================
                           ALL STUDENTS - DIRECTORY                           
==============================================================================
Students: 100



Student               | Grade | Advisor Email                 | Overall
----------------------+-------+-------------------------------+--------
""")
    for student_row in student_directory.values():
        first = student_row['First_Name']
        last = student_row['Last_Name']
        grade = student_row['Grade_Level']
        advisor_email = student_row['Advisor_Email']
        print(f"{first} {last}        |    {grade} | {advisor_email}      |    tbd")



    """
Scarlett Allen        |    10 | elliot.vance@example.edu      |    87.7
Kaitlyn Armstrong     |     9 | simone.patel@example.edu      |    88.8
Isaac Bailey          |    12 | mei.chen@example.edu          |    83.4
Jasmine Baker         |     9 | isabel.alvarez@example.edu    |    67.8
Layla Barnes          |     9 | priya.gupta@example.edu       |    70.5
Addison Bell          |    12 | elena.davis@example.edu       |    87.7
Aaron Brooks          |     9 | isabel.alvarez@example.edu    |    74.1
Ava Brooks            |    11 | mei.chen@example.edu          |    96.2
Daniel Brown          |     9 | caleb.jenkins@example.edu     |    84.8

Next (N) | Previous (P) | Back (B): _
"""
    # shows literally all the students names emails and overall score


def show_admin_student_record(student_record):
    print("""==============================================================================
                           COMPLETE STUDENT RECORD                            
==============================================================================
Name: David Williams | Grade Level: 9
Email: david.williams@example.edu
Advisor: Isabel Alvarez

Subject            |  S1 |  S2 |  S3 |  S4 |  S5 |  S6 |  S7 |    Avg
-------------------+-----+-----+-----+-----+-----+-----+-----+-------
Math               |  80 |  70 |  73 |  81 |  78 |  71 |  71 |   74.9
Science            |  79 |  78 |  81 |  83 |  81 |  70 |  74 |   78.0
Foreign Language   |  68 |  76 |  66 |  73 |  73 |  66 |  68 |   70.0
History            |  74 |  80 |  75 |  74 |  83 |  75 |  89 |   78.6
English            |  74 |  81 |  72 |  70 |  81 |  73 |  81 |   76.0
Art                |  75 |  72 |  72 |  82 |  80 |  82 |  82 |   77.9
P.E.               |  71 |  73 |  71 |  82 |  80 |  73 |  77 |   75.3

Overall Average: 75.8
Academic record contains no password or teacher columns.
Return to Admin Menu: press Enter
""")
    # shows all the grades and average for each subject for a certain student


def show_admin_grade_level_overview(grade_level_summary):
    print("""==============================================================================
                             GRADE-LEVEL OVERVIEW                             
==============================================================================
Grade Level    |  Students | Overall Mean
---------------+-----------+-------------
9              |        25 |         80.2
10             |        25 |         80.9
11             |        25 |         83.9
12             |        25 |         84.2

Total Students: 100
All grade-level counts add up to 100.
Return to Admin Menu: press Enter
""")
    # shows grade levels, amount of students, and the overall scores each grade has


def show_admin_schoolwide_subject_performance(subject_summaries):
    print("""==============================================================================
                        SCHOOLWIDE SUBJECT PERFORMANCE                        
==============================================================================
Students: 100

Subject              |     Mean |  Below 70
---------------------+----------+----------
Math                 |     82.6 |        16
Science              |     81.7 |        15
Foreign Language     |     82.1 |        11
History              |     82.3 |        11
English              |     83.0 |         7
Art                  |     82.7 |         9
P.E.                 |     81.8 |        12

Schoolwide Overall Mean: 82.3
Return to Admin Menu: press Enter
""")
    # shows all subjects and the grade summaries for each subject



def show_admin_advisor_group_performance(advisor_summaries):
    print("""==============================================================================
                          ADVISORY GROUP PERFORMANCE                          
==============================================================================
Advisor Accounts: 12 | Students: 100

Advisor                  | Students | Group Mean
-------------------------+----------+-----------
Isabel Alvarez           |        8 |       79.7
Theo Bennett             |        8 |       83.5
Mei Chen                 |        9 |       85.8
Elena Davis              |        8 |       80.1
Noah Foster              |        8 |       75.9
Priya Gupta              |        8 |       83.2
Caleb Jenkins            |        9 |       84.5
Katarzyna Kowalski       |        8 |       81.4
Amara Okafor             |        8 |       83.7
Simone Patel             |        9 |       81.1
Rafael Silva             |        8 |       81.6
Elliot Vance             |        9 |       86.2

Each student belongs to exactly one advisor.
Return to Admin Menu: press Enter
""")
    # shows all advisors and their students and the students overall grade average


def show_admin_students_below_70(flagged_students):
    print("""==============================================================================
                         ACADEMIC SUPPORT - BELOW 70                          
==============================================================================
Course Average < 70

Student                | Subject              |  Average
-----------------------+----------------------+---------
Levi Perry             | Art                  |     58.1
Josiah Henderson       | English              |     59.4
Levi Perry             | Foreign Language     |     59.4
Levi Perry             | Science              |     59.7
Anthony Coleman        | P.E.                 |     60.1
Josiah Henderson       | Art                  |     60.3
Ethan Murphy           | P.E.                 |     60.7
Anthony Coleman        | Science              |     61.0
Sarah Griffin          | Art                  |     61.0
Jasmine Baker          | History              |     61.3

Distinct Students Flagged: 30
Low-Subject Records: 81
Return to Admin Menu: press Enter
""")
    # Shows the students who have lowest grades, which subject that's in, and what the grade is


def show_admin_compare_subjects(subject_comparisons):
    print("""==============================================================================
                     SUBJECT AVERAGES - ASSIGNED TEACHERS                     
==============================================================================
Rank | Subject           |    Mean | Teacher Email                       
-----+-------------------+---------+-------------------------------------
   1 | English           |    83.0 | elena.davis@example.edu             
   2 | Art               |    82.7 | avery.stone.art@example.edu         
   3 | Math              |    82.6 | theo.bennett@example.edu            
   4 | History           |    82.3 | henry.brooks.history@example.edu    
   5 | Foreign Language  |    82.1 | lucia.rivera.foreignlanguage@exampl~
   6 | P.E.              |    81.8 | jordan.price.pe@example.edu         
   7 | Science           |    81.7 | mei.chen@example.edu                

Each subject’s owner comes from Assigned_Subject.
Return to Admin Menu: press Enter
""")
    # Shows the subject, the average for subject, then the teachers email


def show_admin_subject_owners(subject_owners):
    print("""==============================================================================
                         SUBJECT OWNERS - SCHOOLWIDE                          
==============================================================================
Subject              | Teacher Name         | Access_Levels     
---------------------+----------------------+-------------------
Math                 | Theo Bennett         | teacher; advisor  
Science              | Mei Chen             | teacher; advisor  
Foreign Language     | Lucia Rivera         | teacher           
History              | Henry Brooks         | teacher           
English              | Elena Davis          | teacher; advisor  
Art                  | Avery Stone          | teacher           
P.E.                 | Jordan Price         | teacher           

Subjects: 7 | Subject Teachers: 7
No two teacher-enabled accounts own the same subject.
Only an authorized admin may review this table.
Return to Admin Menu: press Enter
""")
    # shows the subject, teacher name, and their access levels

if __name__ == "__main__":

    student_data = utilities.school_sample_100()
    show_admin_all_students(student_data)