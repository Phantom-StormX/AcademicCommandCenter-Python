# / is the root of the current drive
# ./ is the current directory
# ../ is the parent of the current directory
# EX: current directory is source, parent would be academic command center
import csv

school_sample_data_creds = {}  # empty dictionary
school_sample_data_100 = {}
# THIS IS FOR THE DATA CREDENTIALS
with open("../working_data/School_Sample_Data_Credentials.csv", newline="") as f:
    for row in csv.DictReader(f):  # goes through the rows in the csv file
        for column, value in row.items():  # goes through the columns And rows, takes the values
            school_sample_data_creds.setdefault(column, []).append(value)
            # ".setdefault" method returns the value of the item with the specified key
            # inside is keyname, then value

# if you want to find a specific key in the dictionary, this is an example:
# print(school_sample_data["Email"][0])
# prints out david.williams@example.edu
# print(school_sample_data["First_Name"][0])
# prints out David

# THIS IS FOR DATA 100 STUDENTS
with open("../working_data/School_Sample_Data_100_Students.csv", newline="") as f:
    for row in csv.DictReader(f):  # goes through the rows in the csv file
        for column, value in row.items():  # goes through the columns And rows, takes the values
            school_sample_data_100.setdefault(column, []).append(value)
