import universal
import utilities
# ======================
#     *  Advisor  *
# ======================
def show_advisor_menu(admin_menu_choice, username, user_data):
    advisor_email = user_data.get("Email", username)
    advisor_role = user_data.get("Access_Levels", "Advisor")
    print(f"""==============================================================================
                       ACADEMIC COMMAND CENTER - ADMIN                        
==============================================================================
    credentials = utilities.school_sample_cred()
    login, password = universal.show_login_screen()
    Email: {advisor_email}
    Access Level: {advisor_role}
    # will print account roles
    1. View All Students
2. View One Student's Complete Record
3. Grade-Level Overview
4. Schoolwide Subject Performance
5. Advisor Group Performance
6. Students With Course Average Below 70
7. Compare Subjects and Assigned Teachers
8. View Schoolwide Subject Owners
9. Change My Password
10. Logout """)
    admin_menu_choice = input("Select an option(1 - 10):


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

