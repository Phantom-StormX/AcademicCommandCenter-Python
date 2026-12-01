# Academic Command Center — Final Project
## Individual Teacher Grading Rubric | 100 Points

**Student name:** ____________________________________  
**Class / Period:** __________________  **Date:** __________________  **Grader:** __________________

> **Grading directions:** For each category, check the performance level that best reflects the work. Enter an **integer score within that level’s point range**. Use the comment space beneath each grid to identify specific evidence, strengths, and next steps. Return this completed document to the student.

---

## PART A — WORKING PROGRAM (65 points)

### A1 — Authentication, Role & Record-Level Permissions (12 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 11–12 pts** — Logs into all four roles and consistently enforces student-only, schoolwide assigned-subject, own-advisee, and admin access; dual roles stay separate. | **☐ 9–10 pts** — Roles and permitted records work in nearly all workflows; only small navigation or validation issues, with no unauthorized records revealed. | **☐ 6–8 pts** — Some role checks work, but at least one record boundary is incomplete or inconsistent; access needs substantial correction. | **☐ 0–5 pts** — Login or authorization is largely missing, broken, or permits access to records outside the user’s allowed scope. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 12

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


### A2 — Functional Role-Specific Console Views (14 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 13–14 pts** — Required Student, Teacher, Advisor, and Admin menus/reports run and show correct data from the current CSV files. | **☐ 10–12 pts** — Most required views work and display appropriate information; one or two views have minor omissions or formatting problems. | **☐ 7–9 pts** — Several views are missing, incomplete, or show incorrect information; only some workflows can be completed. | **☐ 0–6 pts** — Most views are unavailable, fail to run, or do not use the supplied records correctly. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 14

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


### A3 — Grade Calculations & Weekly Study Planner (10 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 9–10 pts** — Correct 7-score subject averages, 7-subject overall average, fixed initial targets, grade gaps, summaries, and exact 0–20-hour allocation. | **☐ 7–8 pts** — Core calculations and planner work; minor rounding, tie-breaking, or edge-case issues do not undermine most results. | **☐ 5–6 pts** — Basic averages work, but targets, gaps, summaries, or hour totals contain recurring errors. | **☐ 0–4 pts** — Calculations or study plan are missing, largely incorrect, or unrelated to the grades. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 10

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


### A4 — Change Password & CSV Persistence (12 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 11–12 pts** — Verifies current password and confirmation; saves only own changed password, preserves 118 accounts and six headers, and passes restart test. | **☐ 9–10 pts** — Password changes persist and protect other records; minor messaging or validation gaps remain. | **☐ 6–8 pts** — Partial password flow works, but saving, validation, or record preservation is unreliable or unverified. | **☐ 0–5 pts** — Cannot reliably change and save own password, or alters other credentials/required columns. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 12

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


### A5 — Modular Named View Functions & Helpers (10 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 9–10 pts** — Every view has a clear matching function; role-email parameters, reusable teacher views, and focused helpers avoid duplicated logic. | **☐ 7–8 pts** — Nearly all views have well-named functions; limited repeated code or a few unclear boundaries. | **☐ 5–6 pts** — Some named functions exist, but several screens remain embedded in large condition blocks or rely on poor parameter use. | **☐ 0–4 pts** — View logic is mostly one long script or functions are missing/nonfunctional. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 10

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


### A6 — Input Validation & Exception Handling (7 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 7 pts** — Uses appropriate checks and try/except for invalid input, missing records/files, malformed scores, and failed credential writes; no false success. | **☐ 5–6 pts** — Handles most expected errors; a few unusual inputs or file conditions are not covered. | **☐ 3–4 pts** — Some error checks exist, but common bad input or data failures still interrupt the program. | **☐ 0–2 pts** — Little meaningful validation; common bad entries cause crashes or corrupt data. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 7

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


**PART A SUBTOTAL:** __________ / 65

---

## PART B — DOCUMENTATION & TESTING (20 points)

### B1 — Documentation & Data Architecture Explanation (10 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 9–10 pts** — Clearly explains the two CSVs, email links, one teacher per subject, advisor filtering, function organization, and study-plan rules. | **☐ 7–8 pts** — Explains most design choices accurately; a few relationships or algorithm details are underdeveloped. | **☐ 5–6 pts** — General description is present, but key permissions, data relationships, or program logic are unclear. | **☐ 0–4 pts** — Documentation is missing, inaccurate, or too limited to explain the program. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 10

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


### B2 — Testing & Debugging Evidence (10 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 9–10 pts** — Documents at least six meaningful tests, including three permission/password tests; records expected/actual results and corrections. | **☐ 7–8 pts** — Six tests are present with mostly useful evidence; minor gaps in expected results, observations, or fixes. | **☐ 5–6 pts** — Too few tests or weak detail; important access boundaries or CSV restart behavior are not convincingly tested. | **☐ 0–4 pts** — Tests are absent, superficial, or do not demonstrate reliable program behavior. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 10

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


**PART B SUBTOTAL:** __________ / 20

---

## PART C — LIVE DEMONSTRATION (15 points)

### C1 — Live Demonstration & Code Understanding (15 points)

| **Excellent** | **Good** | **Fair** | **Needs Improvement** |
|:---|:---|:---|:---|
| **☐ 14–15 pts** — Independently demonstrates four roles, dual-role boundaries, password persistence after restart, and explains a view function and helper. | **☐ 11–13 pts** — Shows nearly all workflows and explains key logic with minimal prompting; small omissions remain. | **☐ 8–10 pts** — Can demonstrate some workflows but struggles with role boundaries, restart test, or explanations even with prompts. | **☐ 0–7 pts** — Cannot meaningfully demonstrate or explain central requirements; program is mostly nonfunctional. |

**Level selected:** ☐ Excellent  ☐ Good  ☐ Fair  ☐ Needs Improvement  |  **Points earned:** ______ / 15

**Teacher comments / evidence / next step:**

________________________________________________________________________________________________

________________________________________________________________________________________________


**PART C SUBTOTAL:** __________ / 15

---

## Final Score Sheet

| **Section** | **Earned** | **Possible** |
|:---|:---:|---:|
| Part A — Working Program | ________ | **65** |
| Part B — Documentation & Testing | ________ | **20** |
| Part C — Demonstration | ________ | **15** |
| **GRAND TOTAL** | **________** | **100** |

**Final letter grade:** ________

| **A** | **B** | **C** | **D** | **F** |
|:---:|:---:|:---:|:---:|:---:|
| 90–100 | 80–89 | 70–79 | 60–69 | 0–59 |

### Strengths — What the student did well

________________________________________________________________________________________________

________________________________________________________________________________________________

### Highest-priority improvement — A specific next step

________________________________________________________________________________________________

________________________________________________________________________________________________

### Additional comments / conferences / follow-up

________________________________________________________________________________________________

________________________________________________________________________________________________
