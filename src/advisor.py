import student
import utilities
# ======================
#     *  Advisor  *
# ======================

def show_advisor_menu(advis_username, advis_user_data):
    advisor_email = advis_user_data.get("Email", advis_username)
    advisor_role = advis_user_data.get("Access_Levels", "Advisor")

    print(f"""
==============================================================================
                       ACADEMIC COMMAND CENTER - ADVISOR                        
==============================================================================
    Email: {advisor_email}
    Access level: {advisor_role}
    
1. My Advisee Roster
2. One Advisee's Course Averages
3. Advisory Group Performance
4. Advisees Needing Academic Support
5. Change My Password
6. Logout
""")
    select = input("Select an option (1-6): _")
    print(select)
    if select == 1:
        show_advisor_roster(advisor_cred, student_directory)



def show_advisor_roster(advisor_cred, student_directory):

    print(f"""==============================================================================
                                  MY ADVISEE ROSTER                               
    ==============================================================================
    Advisor: {advisor_cred['First_Name']} | Students: {8}""")
    print(f"""Student |   Grade | Overall Avg
    ----------------------+---------+------------""")
    for student_row in student_directory.values():
        if student_row['Advisor_Email'] == advisor_cred['Email']:
            first = student_row['First_Name']
            last = student_row['Last_Name']
            grade = student_row['Grade_Level']
            overall = student.calculate_student_overall_average(student_row)
            print(f"{first} {last}       | {grade} | {overall}  |")

    print("""Records filtered by Advisor Email.
    Return to Advisor Menu: press Enter""")
    #if input("Enter"):
        #return show_advisor_menu()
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

if __name__ == "__main__":
    student_data = utilities.school_sample_100()
    student_row = student_data.get("david.williams@example.edu")
    credentials = utilities.school_sample_cred()
    advisor_credentials = credentials.get("simone.patel@example.edu")

    show_advisor_roster(advisor_credentials, student_data)