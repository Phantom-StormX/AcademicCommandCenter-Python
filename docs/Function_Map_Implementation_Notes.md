# View Functions: Clean Signatures and Modular Design

**Authoritative list:** `docs/00_View_Function_Map.csv` (40 view-function references to 36 unique screen examples, including a shared login).

## Use three layers

1. **Authentication and authorization:** identify who logged in and confirm what records they may access.
2. **Data helpers:** prepare only the authorized records, validate the seven scores per subject, calculate averages, targets and summaries.
3. **View functions:** display prepared data using a descriptive `show_...` name. Each view should typically receive one to three parameters that it actually uses.

For instance:

```python
def show_teacher_gradebook(teacher_name, subject, grade_rows):
    # Displays only already-authorized rows; does not choose subject.
    print(subject, '- GRADEBOOK')
    print('Teacher:', teacher_name)
    for row in grade_rows:
        print(row['student_name'], row['average'])
```

This is a **small illustration of display-only logic**, not an application solution. The student must build the authentication flow and a separate helper that verifies teacher access, selects the teacher's assigned subject and prepares `grade_rows` before calling this function.

A dual-role user must choose between separately authorized workspaces; `show_role_selection_menu(account_name, available_roles)` only displays the options.

For passwords, `show_change_password_screen(account_email, role_label)` is a shared view. Use distinct helper functions to verify the current password, update only the signed-in record, save the CSV and report success only after the write works.

## Rules

- No user-supplied arbitrary target email for another student's records.
- No teacher-chosen subject; always use the signed-in teacher's `Assigned_Subject`.
- No advisor-chosen unfiltered roster; always filter by `Advisor_Email`.
- No admin report before checking the signed-in account has `admin` access.
- Avoid duplicating calculation code between role screens; reuse helpers.
- Shared UI components such as logout, access-denied and password-change messages can use one function across roles.
- Exact field names: `First_Name`, `Last_Name`, `Grade_Level`, `Advisor_Email`, `Foreign_Language`, `Assigned_Subject`.

The PDF console references are appearance examples; their decorative spacing is not a grading requirement. Function names printed on the updated reference PDFs match the authoritative map.
