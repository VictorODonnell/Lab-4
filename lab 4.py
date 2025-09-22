patients = {}
record_num = 1

def insert(record_num):
    firstName = input("Enter first name: ")
    lastName = input("Enter last name: ")
    month = int(input("Enter birth month (as number): "))

    patients[record_num] = {
        "First Name": firstName,
        "Last Name": lastName,
        "Birth Month": month
    }

while True:
    insert(record_num)
    print("Current patient data:", patients)
    record_num += 1
    cont = input("Add another? (y/n): ")
    if cont.lower() == "n":
        break
