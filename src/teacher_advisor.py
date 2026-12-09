# ==========================
#   *  Teacher/Advisor  *
# ==========================
import utilities

def show_role_selection_menu(username, user_data):
    # this will need to go to EMAIL, then to what ROLE that certain user has
    teach_adv_data = utilities.school_sample_cred()
    cred_master_key = teach_adv_data.get(username,{})
    teach_adv_email = user_data.get("Email", username)
    teach_adv_role = user_data.get("First_Name", "Teacher; Advisor")
    subject = user_data.get("Assigned_Subjects")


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
    pass
