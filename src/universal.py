# ===========================
#   * Universal functions *
# ===========================
import utilities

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



def show_change_password_screen(account_email, role_label):
    # you will need the account email, and what roles they have
    pass


def show_invalid_selection(message):
    # if whatever they put in isn't in the dict, its invalid
    pass


def show_logout_message(account_name):
    # you will need the account name
    pass
