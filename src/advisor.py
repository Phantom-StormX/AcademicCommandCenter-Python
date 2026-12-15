# ===========================
#   * Advisor functions *
# ===========================

# ======================
#     *  Advisor  *
# ======================

def show_advisor_menu(advis_username, advis_user_data):
    advisor_email = advis_user_data.get("Email", advis_username)
    advisor_role = advis_user_data.get("Access_Levels", "Advisor")

    print("""
==============================================================================
                       ACADEMIC COMMAND CENTER - ADMIN                        
==============================================================================""")
    print(f"Email: {advisor_email}")
    print(f"Access level: {advisor_role}")
    print("""
1. View All Students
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

        advisor_menu_choice = input("Select an option (1-10): ")
        if advisor_menu_choice == "6":
            print('logging out...')
            break
        elif advisor_menu_choice == "5":
            print(universal.show_change_password_screen())
        elif advisor_menu_choice == "4":
            print(show_advisor_support_list())
        elif advisor_menu_choice== "3":
            print(show_advisor_group_summary())
        elif advisor_menu_choice == "2":
            print(show_advisor_student_averages())
        elif advisor_menu_choice == "1":
            print(show_advisor_roster())
        else:
            print(f'option {advisor_menu_choice} is not hooked up yet or invalid, try again')
            return

def show_advisor_roster(advisor_name, advisees, student_directory):
    if 1:
        import credentials
        import login
        print(f"""==============================================================================
                                  MY ADVISEE ROSTER                               
    ==============================================================================
    Advisor: {credentials[login]['Access_Level']} | Students: {8}""")
    for student_row in student_directory.values():
        first = student_row['First_Name']
        last = student_row['Last_Name']
        grade = student_row['Grade_Level']
        print(f"{first} {last}        |    {grade} |       |    tbd")
    print(f"""Student                  |   Grade | Overall Avg
    -------------------------+---------+------------
    {credentials['First_Name']['Last_Name']}         |       9 |        88.0
    Evelyn Evans             |      11 |        90.3
    William Gutierrez        |      10 |        89.4
    Wyatt Kim                |       9 |        82.1
    James Morales            |      11 |        74.3
    Ruby Sanders             |       9 |        70.7
    Hudson Torres            |      11 |        81.6
    Michael Wilson           |       9 |        92.8

    Records filtered by Advisor Email.
    Return to Advisor Menu: press Enter
    """)


# advisors name, and the amount of advisors


def show_advisor_student_averages(advisor_name, student_report):
    if 2:
        # advisors name, and the averages of each subject for a certain student
        print(f"""==============================================================================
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
    Return to Advisor Menu: press Enter
    """)


def show_advisor_group_summary(advisor_name, summary):
    if 3:
        # advisors name, then summary of all students
        print(f"""==============================================================================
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
    if 4:
        # shows students grades, and the advisors thresholds
        print(f"""==============================================================================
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
    Return to Advisor Menu: press Enter
    """)