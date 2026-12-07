"""Academic Command Center — Python final project starter.

This is intentionally NOT a finished application. Write your own functions,
menus, authentication, calculations, and input/output here.

Start with these project resources:
- docs/Project_Requirements.md
- docs/00_View_Function_Map.csv
- docs/Data_Dictionary_and_Architecture.md

READ and WRITE only your copies inside working_data/.
"""
import utilities



def main():
    # TODO: Load the working CSVs. DONE BY IZZY
    # TODO: Authenticate users and route to their authorized workspace.
    # TODO: Write view functions with names/signatures from the function map.
    # TODO: Implement calculations, exception handling, and password persistence.
    credientials = utilities.school_sample_cred()
    login,password = utilities.show_login_screen()
    user = None
    if login in credientials and password == credientials[login]['Password']:
        user = credientials[login]
    else:
        print("Wrong password or email.")

if __name__ == "__main__":
    main()


utilities.show_teacher_menu