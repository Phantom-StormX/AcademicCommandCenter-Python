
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


def show_advisor_roster(advisor_name, advisees):
    # advisors name, and the amount of advisors
    pass


def show_advisor_student_averages(advisor_name, student_report):
    # advisors name, and the averages of each subject for a certain student
    pass


def show_advisor_group_summary(advisor_name, summary):
    # advisors name, then summary of all students
    pass


def show_advisor_support_list(advisor_name, threshold, flagged_advisees):
    # shows students grades, and the advisors thresholds
    pass
