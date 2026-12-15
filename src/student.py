# ======================
#      * Student *
# ======================
import utilities

def show_student_menu(username, user_data):
    # you will need the name and then a list of access points
    student_data = utilities.school_sample_100()
    data_master_key = student_data.get(username, {})
    student_name = user_data.get("First_Name","Student")
    grade_level = data_master_key.get("Grade_Level")


    while True:
        print('''
==============================================================================
                     ACADEMIC COMMAND CENTER - STUDENT                      
==============================================================================''')
        print(f'''
Welcome, {student_name} | Grade Level: {grade_level}
        
1. View My Profile
2. View My Course Averages
3. View My Seven Subject Scores
4. View My Academic Goals
5. Generate Study Plan
6. View Performance Summary
7. Change My Password
8. Logout''')

        student_choice = input('Select an option (1-8):').strip()
        if student_choice == "8":
            print('logging out...')
            break
        else:
            print(f'option {student_choice} is not hooked up yet')
            return



def show_student_profile(profile):


    # this will need all the students profiles (honestly just grab the function from above and connect it to this function)
    # make it specific student not all of them


    print("""
    ==============================================================================
                                     MY PROFILE                                 
    ==============================================================================
    Name:        David Williams
    Email:       david.williams@example.edu
    Grade Level: 9
    Advisor:     Isabel Alvarez
    Advisor ID:  isabel.alvarez@example.edu
    
    
    Return to Student Menu: press Enter
    """)


    # this will need all the students profiles (honestly just grab the function from above and connect it to this function)
    # make it specific student not all of them


def show_student_course_averages(student_row):
    # students EMAIL and then all of their courses, then average the courses out

    print(f"""
   ==============================================================================
                             MY COURSE AVERAGES                             
==============================================================================
Student: David Williams


Subject              |   Average | Letter
---------------------+-----------+--------
Math                 |      {calculate_course_averages('Math', student_data)} | get_letter_grade(Math)    
Science              |      {calculate_course_averages('Science', student_data)} | get_letter_grade(Science)     
Foreign Language     |      {calculate_course_averages('Foreign_Language', student_data)} | get_letter_grade(Foreign_Language)     
History              |      {calculate_course_averages('History', student_data)} | get_letter_grade(History)    
English              |      {calculate_course_averages('English', student_data)} |get_letter_grade(English)     
Art                  |      {calculate_course_averages('Art', student_data)} | get_letter_grade(Art)    
P.E.                 |      {calculate_course_averages('P.E.', student_data)} | get_letter_grade(P.E.)   


Overall Average: 75.8 (C)
Course Average = Mean of S1 through S7.
Return to Student Menu: press Enter
""")


def get_letter_grade(average):
    if average >= 90:
        return"A"
    elif average>=80:
        return"B"
    elif 70 <= average:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

def calculate_course_averages(subject, student_data):

    subjects = ['Math','Science','Foreign_Language','History','English','Art','P.E.']

    subject_scores = student_data[subject].split(';')
    scores = [int(score) for score in subject_scores]
    return sum(scores) / len(scores)

def calculate_student_overall_average(student_row):

    subjects = ['Math','Science','Foreign_Language','History','English','Art','P.E.']

    averages = [calculate_course_averages(subject,student_row) for subject in subjects]
    return sum(averages) / len(averages)

def show_student_subject_scores(student_name, subject, scores):
    print(f'''
    Welcome, {student_name} | {subject} , score ''')
    print(f"""==============================================================================
                                 MY SUBJECT SCORES                              
    ==============================================================================
    Choose a subject: Math
    Student: David Williams
    
    
    Assessment   |   Score
    -------------+--------
    S1           |      80
    S2           |      70
    S3           |      73
    S4           |      81
    S5           |      78
    S6           |      71
    S7           |      71
    
    
    Math Average: 74.9
    Invalid subject? Show a friendly error; do not crash.
    Return to Student Menu: press Enter""")


def show_student_academic_goals(student_name, goals):


    # you will need student name, and then the goals they have
    print("""==============================================================================
                                 MY ACADEMIC GOALS                              
                ==============================================================================
    Subject              |    Current | Initial Target |     Gap
    ---------------------+------------+----------------+--------
    Math                 |       74.9 |           84.9 |    10.0
    Science              |       78.0 |           88.0 |    10.0
    Foreign Language     |       70.0 |           80.0 |    10.0
    History              |       78.6 |           88.6 |    10.0
    English              |       76.0 |           86.0 |    10.0
    Art                  |       77.9 |           87.9 |    10.0
    P.E.                 |       75.3 |           85.3 |    10.0
    
    
    Initial Target = min(100, original course average + 10)
    Gap = max(0, initial target - current average)
    Targets remain fixed if scores are updated in future.
    Return to Student Menu: press Enter
    """)

  #course_averages = {}


    #for subject in subjects:
        #scores = student_data[subject].split(';')
        #scores = [int(score) for score in scores]
        #course_averages[subject] = sum(scores) / len(scores)
    #return course_averages




def show_student_study_plan(student_name, study_plan):


    # you will need student name, then their studyplan

    print("""==============================================================================
                                WEEKLY STUDY PLANNER                            
                ==============================================================================
    Student: David Williams
    Available study hours (0-20): 10
    
    
    Subject              |     Gap | Study Hours
    ---------------------+---------+------------
    Foreign Language     |    10.0 |           2
    Math                 |    10.0 |           2
    P.E.                 |    10.0 |           2
    English              |    10.0 |           1
    Art                  |    10.0 |           1
    Science              |    10.0 |           1
    History              |    10.0 |           1
    
    
    Total Assigned: 10 of 10 hours
    Top Priority: Foreign Language
    Tie rule: lower current average first.
    Return to Student Menu: press Enter
    """)


def show_student_performance_summary(student_row):
    subjects = ['Math','Science','Foreign_Language','History','English','Art','P.E.']
    for subject in subjects:
        calculate_course_averages(subject, student_data)
        calculate_course_averages=max[calculate_student_overall_average(subjects)]

    # highest_subject = max(summary,calculate_student_overall_average(subjects))
    #
    # lowest_subject = min(summary,calculate_student_overall_average(student_data))
    #     [course for course, grade in subject if grade < 70]
    # courses_below_70 = len( <= 70)

    # you will need student name, then their performance summary
    print("""==============================================================================
                               MY PERFORMANCE SUMMARY                           
                ==============================================================================
    Student: David Williams
    Overall Average: 75.8 (C)
    Highest Subject: History (78.6)
    Lowest Subject:  Foreign Language (70.0)
    Courses Below 70: 0
    Courses Meeting Target: 0
    
    
    This is a snapshot, not a time-series progress chart.
    Return to Student Menu: press Enter
    """)





if __name__ == "__main__":
    """
    Coach George

    PURPOSE:
        Added two dictionaries for use in testing & developing student functions.
        You can call your functions under these dictionaries.
        Run your functions after the last dictionary.

        USE THIS AS A TEMPLATE FOR THE OTHER VIEW/ USER ROLES.
        You will have to change the dictionaries used for those.

    HOW TO USE THE DICTIONARIES:
        - Pass the student_data dictionary into your different functions
        - Use your resources.
        - Look back at how to use f-strings
        - Look back at how to reference a dictionary

    IMPORTANT NOTE:
        You have to now implement the functionality into the code using 
        the templates alongside the dictionaries.
    """

    # TEST DATA. REMOVE WHEN DONE
    # Use this dictionary to help test change password function
    student_credential = {
        'Access_Levels': 'student',
        'Assigned_Subject': '',
        'Email': 'mateo.salazar@example.edu',
        'First_Name': 'Mateo',
        'Last_Name': 'Salazar',
        'Password': 'msalazar6591'
    }

    # TEST DATA. REMOVE WHEN DONE
    # Use this dictionary to test the student related functions
    student_data = {'Advisor_Email': 'rafael.silva@example.edu',
                    'Art': '75; 75; 73; 70; 78; 64; 84',
                    'Email': 'mateo.salazar@example.edu',
                    'English': '79; 78; 76; 78; 81; 86; 85',
                    'First_Name': 'Mateo',
                    'Foreign_Language': '77; 84; 75; 73; 75; 68; 70',
                    'Grade_Level': '10',
                    'History': '87; 74; 86; 77; 82; 74; 80',
                    'Last_Name': 'Salazar',
                    'Math': '77; 71; 75; 75; 83; 67; 62',
                    'P.E.': '71; 84; 78; 85; 73; 73; 67',
                    'Science': '60; 67; 70; 66; 72; 55; 59'
                    }

    # print(calculate_course_averages('Science', student_data))
    # show_student_course_averages(student_data)
    # print(calculate_student_overall_average(student_data))
    show_student_performance_summary(student_data)