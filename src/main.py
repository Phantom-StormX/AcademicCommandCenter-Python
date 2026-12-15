import utilities
import universal
"""Academic Command Center — Python final project starter.

This is intentionally NOT a finished application. Write your own functions,
menus, authentication, calculations, and input/output here.

Start with these project resources:
- docs/Project_Requirements.md
- docs/00_View_Function_Map.csv
- docs/Data_Dictionary_and_Architecture.md

READ and WRITE only your copies inside working_data/.
"""


def main(student_directory):
    universal.show_login_screen(student_directory)


if __name__ == "__main__":
    student_directory = utilities.school_sample_100()
    main(student_directory)