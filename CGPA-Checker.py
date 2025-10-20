import os
import json

if os.path.exists("CGPA-Grading.json" ): 
    with open ("CGPA-Grading.json", "r") as f:
        CGPA = json.load(f)
else:
    CGPA = []
print("==== CGPA CHECKER ===")
print()
while True:
    name = input("Input Student Name: ").title()
    matric = input("Input Student Matric Number: ")

    exists = False
    for i in CGPA:
        if i["matric"] == matric:
            print("Matric Number exists already!\n")
            exists = True
            break  
    if exists:
        continue  

    Math101 = int(input("Input Student MTH 101 Score: ")) 
    Chm101 = int(input("Input Student CHM 101 Score: ")) 
    Bio101 = int(input("Input Student BIO 101 Score: "))
    Gns101 = int(input("Input Student GNS 101 Score: ")) 
    GPA = ((Math101 + Chm101 + Bio101 + Gns101 ) / 400 ) * 5

    CGPA.append({
        "name" : name,
        "matric": matric,
        "CGPA": round(GPA, 2)
    })

    print("\n=== CURRENT RECORDS ===")
    for record in CGPA:
        print(f"{record['matric']} - {record['name']}  : {record['CGPA']}")

    choice = input("\nAdd another student? (y/n): ").lower()
    if choice != 'y':
        print("\nThank you!")
        break
with open("CGPA-Grading.json", "w") as file:
    json.dump(CGPA, file, indent=4)
print("Record successfully saved!")
print("Would you like to search for a matric Number")

while True:
    choice2 = input("Input y or n: ").lower()
    if choice2 != 'y':
        print("\nThank you!")  
        break
            
    matric_to_search = input("Enter matric number to search: ")

    found = False
    for record in CGPA:
        if record["matric"] == matric_to_search:
            print(f"\nStudent found:")
            print(f"Name: {record['name']}")
            print(f"Matric: {record['matric']}")
            print(f"CGPA: {record['CGPA']}")
            found = True
            break

    if not found:
        print("No student with that matric number.")


