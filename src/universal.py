# ===========================
#   * Universal functions *
# ===========================
import utilities
from admin import show_admin_menu
from student import show_student_menu
from teacher import show_teacher_menu, show_advisor_menu
from teacher_advisor import show_role_selection_menu


def show_login_screen():
    print(r'''
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~               ACADEMIC COMMAND CENTER - LOGIN                   ~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
''')
    while True:
        username = input('Email: ').strip()
        password = input('Password: ').strip()
        credentials = utilities.school_sample_cred()
        if username in credentials and credentials[username]["Password"] == password:
            print(f"""Login Successful.
Welcome, {credentials[username]["First_Name"]}!
Access levels: {credentials[username]["Access_Levels"]}
Assigned subject: {credentials[username]["Assigned_Subject"]}
""")
        else:
            print('invalid email or password please try again')

        access_level = credentials[username]["Access_Levels"]

        access_level_menu = {
            "Student" : show_student_menu('student_name'),
            "Teacher" : show_teacher_menu('username', 'user_data'),
            "Advisor/Teacher" : show_role_selection_menu(),
            "Advisor": show_advisor_menu(),
            "Admin" : show_admin_menu()
        }

        menu = access_level_menu.get(access_level)

        if menu:
            menu(credentials[username]["First_Name"])
        else:
            print('no menu used for access level')



def show_change_password_screen(account_email, role_label):
    # you will need the account email, and what roles they have
    pass


def show_invalid_selection(message):
    # if whatever they put in isn't in the dict, its invalid
    pass


def show_logout_message(account_name):
    # you will need the account name
    pass
