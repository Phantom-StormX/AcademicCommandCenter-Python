# Data Dictionary and Architecture

The Academic Command Center uses **two fictional school CSV files**, joined by unique email addresses. Students should learn the relationships; no relational database is required.

## 1. Academic data CSV: 100 students

File: `starter_data/School_Sample_Data_100_Students.csv` (copy to `working_data/` before reading it in the application)

| Exact header | Meaning |
|---|---|
| `First_Name`, `Last_Name` | Student's first and last name |
| `Email` | Student's unique identity; matches a `student` account |
| `Grade_Level` | 9, 10, 11 or 12; not academic percentage |
| `Math`, `Science`, `Foreign_Language`, `History`, `English`, `Art`, `P.E.` | Seven numeric assessment scores in each cell, delimited by semicolons |
| `Advisor_Email` | Email of the assigned advisor account in the credentials CSV |

Every score is 0–100. All seven scores are equally weighted for a subject mean; all seven subject means are equally weighted for the overall academic mean. The student file is read-only. **No password or teacher assignment appears in this file.**

## 2. Credentials CSV: 118 accounts

File: `starter_data/School_Sample_Data_Credentials.csv` (copy to `working_data/` and update only that working copy)

| Exact header | Meaning |
|---|---|
| `First_Name`, `Last_Name` | Account holder's name |
| `Email` | Unique login identifier and join key |
| `Access_Levels` | `student`, `teacher`, `advisor`, `admin`; multiple roles use `;` e.g. `teacher; advisor` |
| `Password` | Fictional demonstration plaintext password; may change for signed-in user |
| `Assigned_Subject` | Exactly one owned subject for each teacher-enabled account; otherwise blank |

| Account combination | Count |
|---|---:|
| Student | 100 |
| Teacher only | 4 |
| Advisor only | 9 |
| Teacher and Advisor | 3 |
| Administrator | 2 |
| **Total** | **118** |

## 3. Record relationships

```text
Student.Email ----------------> Credentials.Email (student account)
Student.Advisor_Email --------> Credentials.Email (advisor-enabled account)
Credentials.Assigned_Subject --> one subject column in Student CSV
```

**Teacher:** identify the logged-in account's subject, then compute only that column for 100 students.

**Advisor:** identify the logged-in account's email, then filter students by `Advisor_Email` and compute those students' subjects.

**Student:** look up the signed-in email; never let the student choose a different email to access.

**Admin:** check admin role before retrieving schoolwide data.

**Dual role:** select one authorized scope for each operation. Teacher access does not grant unrestricted advisory access and vice versa.

## 4. Subject names vs. CSV keys

The credentials file's **display subject** is `Foreign Language` (space). The academic file's **column key** is `Foreign_Language` (underscore). These are the seven valid mappings:

| Assigned_Subject value | Academic CSV field |
|---|---|
| `Math` | `Math` |
| `Science` | `Science` |
| `Foreign Language` | `Foreign_Language` |
| `History` | `History` |
| `English` | `English` |
| `Art` | `Art` |
| `P.E.` | `P.E.` |

Do not rename or reformat these actual CSV headers in your program. Use a mapping dictionary to convert display names to column keys.

## 5. Seven unique schoolwide subject owners

| Subject | Assigned teacher email | Teacher name |
|---|---|---|
| Math | `theo.bennett@example.edu` | Theo Bennett |
| Science | `mei.chen@example.edu` | Mei Chen |
| Foreign Language | `lucia.rivera.foreignlanguage@example.edu` | Lucia Rivera |
| History | `henry.brooks.history@example.edu` | Henry Brooks |
| English | `elena.davis@example.edu` | Elena Davis |
| Art | `avery.stone.art@example.edu` | Avery Stone |
| P.E. | `jordan.price.pe@example.edu` | Jordan Price |

## 6. Program architecture

**Step A: Authenticate and authorize** (verify email/password, check current role and access scope).

**Step B: Prepare information** (find authorized rows, parse assessment scores, calculate averages/targets/summaries).

**Step C: Show it** (call one appropriately named `show_...` function with the prepared data).

**Step D: Save only passwords** (write to working credentials CSV after verifying the signed-in account).

Avoid asking the user to type an arbitrary email or subject that would bypass their permissions. A display function receiving a filtered list is not itself proof of authorization; the calling helper must enforce the rule.

## 7. Dataset integrity conditions

- 100 unique student emails; 118 unique credentials emails.
- 100 `student`, 7 teacher-enabled, 12 advisor-enabled, 2 `admin`; 3 dual-role accounts.
- Seven unique teacher subject owners; no non-teacher has an assigned subject.
- Every student email has one student credential; every `Advisor_Email` is an advisor-enabled account.
- Every advisor has at least one assigned student.
- Every academic subject cell has seven integers in 0–100.
- No password in academic CSV; update of a working password preserves all credential fields and rows.

## 8. Security boundary

This is an **instructional simulation** using fictional student records and demonstration passwords. CSV plaintext passwords are intentionally simplified to teach I/O and access checks; real school systems would hash and salt passwords, protect sensitive records server-side, implement audit logs and use secure database storage. Never replace these files with actual students or passwords.
