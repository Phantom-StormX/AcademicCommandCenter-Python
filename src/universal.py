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
    username = input('Email: ')
    password = input('Password: ')
    credentials = utilities.school_sample_cred()
    if username or password != credentials[password][username]:
        return "not a valid email or password try again"
    elif username and password == credentials["Email"]:
        return "ur in the dictionary"
    else:
        return 'invalid in general'


def show_change_password_screen(account_email, role_label):
    # you will need the account email, and what roles they have
    pass


def show_invalid_selection(message):
    # if whatever they put in isn't in the dict, its invalid
    pass


def show_logout_message(account_name):
    # you will need the account name
    pass


def show_access_denied(reason):
    # if password is wrong then that's the reason
    pass
