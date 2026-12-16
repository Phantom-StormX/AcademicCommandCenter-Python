# ==========================
#   *  Teacher/Advisor  *
# ==========================
import utilities
import universal
import teacher
import advisor


def show_role_selection_menu(username, user_data):
    # this will need to go to EMAIL, then to what ROLE that certain user has
    teach_adv_data = utilities.school_sample_cred()
    cred_master_key = teach_adv_data.get(username, {})
    teach_adv_email = user_data.get("Email", username)
    teach_adv_role = user_data.get("First_Name", "Teacher; Advisor")
    subject = user_data.get("Assigned_Subjects")
    while True:
        print(f"""
    ==============================================================================
                            ACCOUNT WITH TWO ACCESS LEVELS                        
    ==============================================================================
    Account: {teach_adv_email}
    Role(s): {teach_adv_role}
    Assigned Subject: {subject}
    Own Advisees: 9
    
    Choose authorized workspace:
    1. Teacher - Science (100 students, Science scores only)
    2. Advisor - My assigned students (all subjects)
    3. Change My Password
    4. Logout
    
    Choice: _
        """)
        teach_adv_choice = input('Select an option (1-8):').strip()

        if teach_adv_choice == "4":
            print('logging out...')
            break
        elif teach_adv_choice == "3":
            print(universal.show_change_password_screen())
        elif teach_adv_choice == "2":
            print(teacher.show_teacher_menu())
        elif teach_adv_choice == "1":
            print(advisor.show_advisor_menu())
        else:
            print(f'option {teach_adv_choice} is not hooked up yet or invalid, try again')
            return
