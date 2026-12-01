# Academic Command Center
## Python Final Project — Role-Based School Portal

**High school Python | Individual project | 10 × 45-minute periods | 100 points**

### Your mission

Create a console-based school portal that reads two CSV files and presents a different academic workspace for a signed-in **student**, **teacher**, **advisor**, or **administrator**. The application must demonstrate the Python skills covered this semester: variables, input/output, conversions, strings, arithmetic, comparisons, Boolean logic, `if`/`elif`/`else`, `while` and `for` loops, `break` and `continue`, functions, dictionaries, and exception handling.

This is a command-line program, not a website. You will use **fictional data** and Python's standard library; no GUI, database, external packages or account-registration feature is required.

### Supplied files

**Academic data — `School_Sample_Data_100_Students.csv`:** 100 students, with headers:

`First_Name, Last_Name, Email, Grade_Level, Math, Science, Foreign_Language, History, English, Art, P.E., Advisor_Email`

- Each subject field contains **seven semicolon-separated assessment scores** from 0 to 100, all equally weighted.
- `Grade_Level` is a number from 9–12; it is **not** an academic score.
- `Advisor_Email` points to an advisor account in the credentials file.
- The academic data is **read-only** in the required application. No password appears in this file.

**Credentials — `School_Sample_Data_Credentials.csv`:** 118 accounts, with headers:

`First_Name, Last_Name, Email, Access_Levels, Password, Assigned_Subject`

- Account types: 100 student-only, 4 teacher-only, 9 advisor-only, 3 `teacher; advisor`, 2 admin.
- Exactly seven people have teacher access, one owner per schoolwide subject. Twelve people have advisor access, including the three dual-role teachers.
- `Email` is the login and record-link key. `Access_Levels` uses semicolon-separated role names.
- `Assigned_Subject` is set for teachers only. For example, `Foreign Language` maps to the academic CSV column `Foreign_Language`; `P.E.` maps to `P.E.`.
- Classroom passwords are for testing only. There is no requirement to hash or encrypt them in this introductory simulation. In real systems, plaintext passwords must not be used.

**Work only with copies:** run `scripts/prepare_data.py` once; read/write the copies under `working_data/`. The supplied `starter_data/` CSVs must remain unchanged. `working_data/` is ignored by Git.

### Schoolwide teacher ownership

| Subject | Assigned teacher | Access level |
|---|---|---|
| Math | Theo Bennett | teacher; advisor |
| Science | Mei Chen | teacher; advisor |
| Foreign Language | Lucia Rivera | teacher |
| History | Henry Brooks | teacher |
| English | Elena Davis | teacher; advisor |
| Art | Avery Stone | teacher |
| P.E. | Jordan Price | teacher |

All 100 students take all seven broad subjects for this fictional school. A teacher can see **only their assigned subject**, but they can see that subject for **all 100 students**. A teacher cannot choose a different subject from a menu.

### Permissions and required view groups

| Role | May see | Must not see |
|---|---|---|
| **Student** | Own profile, seven subject scores, averages, goals, study plan and progress summary | Other students' records |
| **Teacher** | All 100 students' scores and reports for **one assigned subject** | Other subjects, unless separately authorized as own advisor |
| **Advisor** | List of own advisees and **their** course averages, performance and support reports | Students assigned to another advisor |
| **Admin** | School directory, grades, schoolwide summaries, grade levels, advisor groups, subject ownership and support lists | No additional cross-role restrictions for schoolwide academic reports |

A person with `teacher; advisor` may select either workspace, but permissions remain separate. Do not combine both roles into unrestricted access. Always check permissions **before** retrieving or preparing restricted records. Hiding a menu item alone is insufficient.

### Required console views and modular functions

The exact view list and signatures are in **`docs/00_View_Function_Map.csv`**; numbered text/PDF examples live in `docs/role_views/`. Each displayed view must have a **descriptive named function matching that view**. Shared screens, such as the password prompt or logout message, should reuse the same function.

**Core function examples:**

```python
def show_student_profile(profile):
    ...

def show_student_course_averages(student_name, course_averages):
    ...

def show_teacher_gradebook(teacher_name, subject, grade_rows):
    ...

def show_advisor_roster(advisor_name, advisees):
    ...

def show_admin_schoolwide_subject_performance(subject_summaries):
    ...

def show_change_password_screen(account_email, role_label):
    ...
```

These functions **display already authorized, prepared information**. Separate helpers must handle logging in, permissions, finding records, parsing scores, calculations and saving data. A report function should not accept arbitrary user-typed emails or subjects to bypass access controls.

#### Student views

- Profile: account name, email, grade level, advisor name.
- Course averages: calculate and display each of seven subject means and their overall mean.
- Subject scores: S1 through S7 for each subject, plus subject average.
- Academic goals: initial target per subject is `min(100, original subject average + 10)`; grade gap is `max(0, target - current average)`. Calculate initial targets once, and do not move them when later averages change.
- Weekly study plan: accept **0–20 whole hours**, allocate exactly all hours with an explainable priority rule based on grade gaps; handle ties and zero-gap cases.
- Performance summary, password change, validation and logout.

#### Teacher views

- Show a single assigned subject automatically (from credentials), schoolwide student roster, seven-score gradebook, selected student's scores for **that subject**, subject average and below-threshold report.
- Reuse the same gradebook and report functions for all seven teachers, rather than hardcoding one function per subject.

#### Advisor views

- Assigned advisee roster, one advisee's course averages, group summary and support list. Filter students using `Advisor_Email == signed_in_advisor_email` **before** preparing reports.

#### Admin views

- All-student directory, a chosen student's complete academic record, grade-level summary, subject means, advisor-group comparison, at-risk student report and a subject-owner listing.

### Change-password requirement

Every account type must have a **Change Password** option.

1. The program identifies the signed-in account; users cannot choose somebody else's account to update.
2. Ask for the current password, new password and confirmation. Reject an incorrect current password, empty new password or mismatched confirmation.
3. Update **only** the current user's `Password` field in **`working_data/School_Sample_Data_Credentials.csv`**, without losing other accounts or any of the six header columns.
4. Report success only after the write succeeds; handle file access or write errors without a false success message.
5. Log out, restart, and verify the new password works and the old one does not.

When a user changes their password, the new password does not need to follow the initial demonstration-password generation pattern.

### Error handling

Use appropriate `try`/`except` for numeric conversions, file access and malformed input. Validate menus, email lookups, permissions, grade data and hours. Avoid blanket exception handlers that hide the cause of errors.

### Documentation, testing and demonstration

**Submit:** original Python application code; a short design explanation; and a testing table containing **at least six tests** (at least three targeting authorization/password behavior) with expected result, actual result and any corrections. Use `tests/TEST_PLAN_TEMPLATE.md`.

**Demonstrate:** a student account, assigned-subject teacher, advisor, dual-role switch, administrator report, failed unauthorized access, and a successful password change followed by restart/re-login. Explain a view function, a helper function and your study-hour rule.

### Suggested 10-day sequence

| Day | Focus |
|---|---|
| 1 | Plan menus and data relationships; inspect both CSVs |
| 2 | Load CSVs, look up accounts, build helpers |
| 3 | Login and authorization; role menus |
| 4 | Student views and grade calculations |
| 5 | Teacher gradebook and subject summaries |
| 6 | Advisor filters and administrator summaries |
| 7 | Study planner and remaining views |
| 8 | Password changes and CSV persistence |
| 9 | Edge cases, testing and documentation |
| 10 | Demonstration and submission |

**Practical scope:** All console samples are reference targets; some share the same helper/view function. Prioritize correct permissions, calculations, persistence and modularity over cosmetic console formatting. This is a demanding final project for beginners.

### Grading (100 points)

| Section | Points |
|---|---:|
| Part A — Working Program | **65** |
| Part B — Documentation & Testing | **20** |
| Part C — Live Demonstration | **15** |
| **Total** | **100** |

A separate four-level grading rubric (`Excellent`, `Good`, `Fair`, `Needs Improvement`) gives specific point ranges for every scored category.
