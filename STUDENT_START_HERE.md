# Student Quick Start — Academic Command Center

## Build your own repository

1. Open your teacher's GitHub template link. Select **Use this template** and create a **private** repository if your school permits it.
2. Read `docs/Project_Requirements.md` and `docs/Teacher_Grading_Rubric_100_Points.md`.
3. Read `docs/Data_Dictionary_and_Architecture.md` before touching the two CSV files.
4. Run `scripts/prepare_data.py` (Run button or `python scripts/prepare_data.py`). This makes writable CSV copies in `working_data/` and will **not overwrite** them if run again.
5. Develop your original application in `src/main.py`, using the function names/signatures in `docs/00_View_Function_Map.csv`. Use separate processing and authorization helpers.
6. Run the program frequently and commit your **source code, documentation, and test evidence**; do not commit modified passwords from `working_data/`.
7. Submit your repository link in Google Classroom and demonstrate all required roles, permission boundaries, password persistence and calculations.

## Key rules

- **Student:** only own seven subjects, goals and study plan.
- **Teacher:** only the account's assigned subject across all 100 students.
- **Advisor:** only own advisees; may view their seven subjects.
- **Admin:** schoolwide records and aggregates.
- **Dual role:** the teacher and advisor workspaces remain separate.
- **Function names:** each console view gets a descriptive `show_...` function receiving the display data it needs, not indiscriminate email arguments.
- **Password change:** validate old password and confirmation; save only the signed-in account's password to **working** credentials CSV; show success only after writing succeeds.
- **No file saving for academic data is required.** Academic scores remain read-only.

## CSV detail that matters

Academic data headers include `First_Name`, `Grade_Level`, `Foreign_Language` and `Advisor_Email`. However, `Assigned_Subject` in credentials uses the display name `Foreign Language` (with a space). Map it to the `Foreign_Language` CSV column. `P.E.` retains punctuation.

## Final submission checklist

- [ ] Login works for Student / Teacher / Advisor / Admin (and dual-role choice)
- [ ] Teacher cannot select or access a different subject
- [ ] Advisor cannot view another advisor's students
- [ ] Student cannot see another student's grades
- [ ] Each displayed view is a function as required in the view map
- [ ] Grade averages, fixed targets/gaps and study plan are accurate
- [ ] Wrong menu inputs and file errors are handled sensibly
- [ ] Password change persists after logout, restart and re-login
- [ ] At least six meaningful tests documented, including three permissions/password cases
- [ ] Documentation explains your data, functions and study algorithm
- [ ] `working_data/` is not committed
- [ ] Repository link submitted in Google Classroom
