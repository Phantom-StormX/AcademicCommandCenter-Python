import select

import student
import utilities

# ======================
#     *  Advisor  *
# ======================

def show_advisor_menu(advis_username, advis_user_data, student_directory):
    advisor_email = advis_user_data.get("Email", advis_username)
    advisor_role = advis_user_data.get("Access_Levels", "Advisor")
    while True:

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
        select = input("Select an option (1-6): ").strip()
        if select == "1":
            show_advisor_roster(advis_user_data, student_directory)
        elif select == "2":
            show_advisor_student_averages(advis_user_data, student_directory)
        elif select == "3":
            show_advisor_group_summary(advis_user_data, student_directory)
        elif select == "4":
            show_advisor_support_list(advis_user_data, student_directory, flagged_advisees)
        elif select == "5":
            print("Password change selected.")
        elif select == "6":
            print("Logging out..")
            break
        else:
            print("invalid option. Enter a number from 1-6")



def show_advisor_roster(advisor_cred, student_directory):
    advisees = [
    row for row in student_directory.values()
        if row.get("Advisor_Email") == advisor_cred.get("Email")
    ]
    print(f"""==============================================================================
                                  MY ADVISEE ROSTER                               
==============================================================================
Advisor: {advisor_cred['First_Name']} {advisor_cred["Last_Name"]} | Students: {len(advisees)}""")
    print(f"""Student |   Grade | Overall Avg
----------------------+---------+------------""")
    for student_row in advisees:
        first = student_row['First_Name']
        last = student_row['Last_Name']
        grade = student_row['Grade_Level']
        overall = student.calculate_student_overall_average(student_row)
        print(f"{first} {last}  |{grade}  |{overall}  |")
    print(f"""
    Records filtered by Advisor Email.
    {input}("Return to Advisor Menu: type Enter""")
    press = input()
    if press == "Enter":
        return

def show_advisor_student_averages(advisor_cred, student_directory):
    advisees = [
        row for row in student_directory.values()
        if row.get("Advisor_Email") == advisor_cred.get("Email")
    ]
    target_email = input("Enter advisee email: ")
    student_row = student_directory.get(target_email)

    if not student_row or student_row.get("Advisor_Email") != advisor_cred.get("Email"):
        print("advisee not found for this advisor")
        input("return to advisor menu: press Enter")
        return
    subjects = ["Math", "Science", "Foreign Language", "History", "English", "Art", "P.E."]
    print(f"""==============================================================================
                              ADVISEE - COURSE AVERAGES                           
==============================================================================
Advisor: {advisor_cred['First_Name']} {advisor_cred["Last_Name"]} | Students: {len(advisees)}
Student: {student_row["First_Name"]} | Grade: {student_row["Grade_Level"]}
    
Subject             |   Average |    Target |    Gap
--------------------+-----------+-----------+-------""")
    for subj in subjects:
        avg = float(student_row.get(subj, 0))
        target = float(student_row.get(f"{subj}_Target", 100.0))
        gap = round(target - avg, 1)
        print(f"{subj}:<16 | {avg:<7.1f} | {target:<6.1f} | {gap:.1f}")
    overall = student.calculate_student_overall_average(student_row)
    print(f"Overall Average: {overall}")
    input("Return to advisor menu: press Enter")
    return

def show_advisor_group_summary(advisor_cred, student_directory):
    advisees = [
        row for row in student_directory.values()
        if row.get("Advisor_Email") == advisor_cred.get("Email")
    ]

    grade_counts = {"9": 0, "10": 0, "11": 0, "12": 0}
    below_70_count = 0
    subjects = ["Math", "Science", "Foreign Language", "History", "English", "Art", "P.E."]
    for row in advisees:
        var = str(row("Grade_Level", ""))
        if var in grade_counts:
            grade_counts[var] += 1
    # advisors name, then summary of all students
    print(f"""==============================================================================
                            MY ADVISORY GROUP PERFORMANCE                         
==============================================================================
Advisor: {advisor_cred['First_Name']} {advisor_cred["Last_Name"]} | Students: {len(advisees)}
Assigned Students: {len(advisees)}
Group Overall Mean: group_mean
    
Grade Level  |  Students
-------------+----------
9            | {grade_counts['9']}
10           | {grade_counts['10']}
11           | {grade_counts['11']}
12           | {grade_counts['12']}
    
Advisees with any course average below 70:
{below_70_count}""")
    input("Return to Advisor Menu: type Enter")
    return


def show_advisor_support_list(advisor_name, threshold, flagged_advisees):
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

#if __name__ == "__main__":