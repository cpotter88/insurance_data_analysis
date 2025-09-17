import csv

fields = ['age', 'sex', 'bmi', 'children', 'smoker', 'region', 'charges']
ages = []
sexes = []
bmis = []
children = []
smokers = []
regions = []
charges = []
patients = []

#import data from csv file into list
with open('insurance.csv') as insurance_csv:
    reader = csv.DictReader(insurance_csv, fieldnames=fields)
    for row in reader:
        patients.append(row)

#create dictionary of patient dictionaries
number_patients = [x for x in range(0, len(patients))]
zipped_list = zip(number_patients, patients)
patients_dict = {key:value for key, value in zipped_list}   

#import individual values from patient dictionaries into lists
for patient in patients_dict:
    ages.append(patients_dict[patient]['age'])
    sexes.append(patients_dict[patient]['sex'])
    bmis.append(patients_dict[patient]['bmi'])
    children.append(patients_dict[patient]['children'])
    smokers.append(patients_dict[patient]['smoker'])
    regions.append(patients_dict[patient]['region'])
    charges.append(patients_dict[patient]['charges'])


print(charges)
