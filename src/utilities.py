import csv

students_file_path = "../working_data/School_Sample_Data_100_Students.csv"
credentials_file_path = "../working_data/School_Sample_Data_Credentials.csv"


# / is the root of the current drive
# ./ is the current directory
# ../ is the parent of the current directory
# EX: current directory is source, parent would be academic command center

# THIS IS FOR THE DATA CREDENTIALS
def school_sample_cred():
    school_sample_data_creds = {}  # empty dictionary

    with open(credentials_file_path, newline="") as f:
        for row in csv.DictReader(f):  # goes through the rows in the csv file
            email = row["Email"]  # assigns dictionary key to emails
            school_sample_data_creds[
                email] = row  # assigns the value as the rest of the information and shouldddd nest it(makes it into its own separate dictionary)
            # email is the key, row is the value
    return school_sample_data_creds


# THIS IS FOR DATA 100 STUDENTS
def school_sample_100():
    school_sample_data_100 = {}

    with open(students_file_path, newline="") as f:
        for row in csv.DictReader(f):
            email = row["Email"]
            school_sample_data_100[email] = row

    return school_sample_data_100
