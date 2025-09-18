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
patients_dict.pop(0)
#import individual values from patient dictionaries into lists
for patient in patients_dict:
    ages.append(float(patients_dict[patient]['age']))
    sexes.append(patients_dict[patient]['sex'])
    bmis.append(float(patients_dict[patient]['bmi']))
    children.append(patients_dict[patient]['children'])
    smokers.append(patients_dict[patient]['smoker'])
    regions.append(patients_dict[patient]['region'])
    charges.append(float(patients_dict[patient]['charges']))


#add up totals for different age groups
def ageTotal(ages):
    age_totals = {'young_adult': 0, 'thirties': 0, 'fourties': 0, 'fifties': 0, 'sixties': 0}
    for age in ages:
        if age < 30:
            age_totals['young_adult'] += 1
        elif age < 40:
            age_totals['thirties'] += 1
        elif age < 50:
            age_totals['fourties'] += 1
        elif age < 60:
            age_totals['fifties'] += 1
        else:
            age_totals['sixties'] += 1
    return age_totals
            
#add up totals for both sexes            
def sexTotal(sexes):
    sex_total = {'male': 0, 'female': 0}

    for sex in sexes:
        if sex == 'male':
            sex_total['male'] += 1
        else:
            sex_total['female'] += 1
    return sex_total
    
#determine average bmi
def average(group):
    total = 0
    for num in group:
        total += num
    average = total / len(group)
    return average

#totals for each region
def regionTotal(regions):
    region_total = {'northwest': 0, 'northeast': 0, 'southwest': 0, 'southeast': 0}
    for region in regions:
        if region == 'northwest':
            region_total['northwest'] += 1
        elif region == 'northeast':
            region_total['northeast'] += 1
        elif region == 'southwest':
            region_total['southwest'] += 1
        else:
            region_total['southeast'] += 1
    return region_total

#calculate average bmi 
bmi_avg = average(bmis)
#average charges
charges_avg = average(charges)

region_total = regionTotal(regions)
age_total = ageTotal(ages)
sex_total = sexTotal(sexes)

def displayResults(age_total, sex_total, region_total, bmi_avg, charges_avg):
    print("The totals for each age group:")
    print("    Late Teens/Twenties: " + str(age_total['young_adult']))
    print("    Thirties: " + str(age_total['thirties']))
    print("    Fourties: " + str(age_total['fourties']))
    print("    Fifties: " + str(age_total['fifties']))
    print("    Sixties: " + str(age_total['sixties']))
    
    print("The totals for each sex:")
    print("    Male: " + str(sex_total['male']))
    print("    Female: " + str(sex_total['female']))
    
    print("The average BMI is: " + str(bmi_avg))
    print("The average cost is: " + str(charges_avg))
    
    print("The total for each region is:")
    print("    Northwest: " + str(region_total['northwest']))
    print("    Northeast: " + str(region_total['northeast']))
    print("    Southwest: " + str(region_total['southwest']))
    print("    Southeast: " + str(region_total['southeast']))

    
displayResults(age_total, sex_total, region_total, bmi_avg, charges_avg)