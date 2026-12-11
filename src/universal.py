# ===========================
#   * Universal functions *
# ===========================
import utilities
from admin import show_admin_menu
from student import show_student_menu
from teacher import show_teacher_menu, show_advisor_menu
from teacher_advisor import show_role_selection_menu
from advisor import show_advisor_menu


def show_login_screen():
    print(r'''
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~               ACADEMIC COMMAND CENTER - LOGIN                   ~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
''')
    credentials = utilities.school_sample_cred()

    while True:
        username = input('Email: ').strip()  # removes ALL whitespace
        password = input('Password: ').strip()

        cred_master_key = credentials.get(username)
        # basically simplifies grabbing the location of the value,
        # instead of having to go to the dict, then to the email, then to whatever else you need, you start at email

        if cred_master_key is None or cred_master_key["Password"] != password:
            # The None keyword is used to define a null value, or no value at all, it is NOT the same as 0, False, or an empty string
            print('invalid email or password please try again.')
            continue

        print(f"""Login Successful.
Welcome, {cred_master_key["First_Name"]}!
Access levels: {cred_master_key["Access_Levels"]}
Assigned subject: {cred_master_key["Assigned_Subject"]}""")

        access_level = cred_master_key["Access_Levels"].strip().lower()
        access_level_menu = {
            "student": show_student_menu,
            "teacher": show_teacher_menu,
            "teacher; advisor": show_role_selection_menu,
            "advisor": show_advisor_menu,
            "admin": show_admin_menu
        }
        menu = access_level_menu.get(access_level)

        if menu:
            menu(username, cred_master_key)  # will show the ENTIRE dictionary woohoo
            break
        else:
            print('no menu used for access level')
        break


def show_change_password_screen(account_email, role_label):
    # you will need the account email, and what roles they have
    pass


def show_invalid_selection(message):
    # if whatever they put in isn't in the dict, its invalid
    pass


def show_logout_message(account_name):
    # you will need the account name
    pass
