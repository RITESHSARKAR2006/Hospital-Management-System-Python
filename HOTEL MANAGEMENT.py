import pickle

# ============ PATIENT ============

def add_patient():
    pid = int(input("Enter Patient ID: "))
    name = input("Enter Patient Name: ")
    age = int(input("Enter Age: "))
    disease = input("Enter Disease: ")
    doctor = input("Enter Doctor Name: ")

    rec = {"Patient ID": pid,"Name": name,"Age": age,"Disease": disease,"Doctor": doctor}

    f = open("Patient.dat", "ab")
    pickle.dump(rec, f)
    f.close()
    print("Patient added successfully\n")


def view_patient():
    try:
        f = open("Patient.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                print("Patient ID:", rec["Patient ID"])
                print("Name:", rec["Name"])
                print("Age:", rec["Age"])
                print("Disease:", rec["Disease"])
                print("Doctor:", rec["Doctor"])
                print("--------------------")
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("No patient records found\n")


def search_patient():
    pid = int(input("Enter Patient ID to search: "))
    found = False s

    try:
        f = open("Patient.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                if rec["Patient ID"] == pid:
                    print("Patient Found:", rec)
                    found = True

                    break
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("File not found")

    if not found:
        print("Patient not found\n")


# ============ DOCTOR ============

def add_doctor():
    did = int(input("Enter Doctor ID: "))
    name = input("Enter Doctor Name: ")
    dept = input("Enter Department: ")
    fee = int(input("Enter Fee: "))

    rec = {"Doctor ID": did,"Name": name,"Department": dept,"Fee": fee}

    f = open("Doctors.dat", "ab")
    pickle.dump(rec, f)
    f.close()
    print("Doctor added successfully\n")


def view_doctors():
    try:
        f = open("Doctors.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                print("Doctor ID:", rec["Doctor ID"])
                print("Name:", rec["Name"])
                print("Department:", rec["Department"])
                print("Fee:", rec["Fee"])
                print("--------------------")
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("No doctor records found\n")


def search_doctor():
    did = int(input("Enter Doctor ID to search: "))
    found = False

    try:
        f = open("Doctors.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                if rec["Doctor ID"] == did:
                    print("Doctor Found:", rec)
                    found = True
                    break
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("File not found")

    if not found:
        print("Doctor not found\n")

#===========NURSE=============#

def add_nurse():
    nid = int(input("Enter Nurse ID: "))
    name = input("Enter Nurse Name: ")
    ward = input("Enter Ward: ")

    rec = {"Nurse ID": nid, "Name": name, "Ward": ward}

    f = open("Nurse.dat", "ab")
    pickle.dump(rec, f)
    f.close()
    print("Nurse added successfully\n")


def view_nurse():
    try:
        f = open("Nurse.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                print(rec)
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("No nurse records found\n")


def search_nurse():
    nid = int(input("Enter Nurse ID to search: "))
    found = False

    try:
        f = open("Nurse.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                if rec["Nurse ID"] == nid:
                    print("Nurse Found:", rec)
                    found = True
                    break
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("File not found")

    if not found:
        print("Nurse not found\n")


# ============ WARDBOY ============

def add_wardboy():
    wid = int(input("Enter Wardboy ID: "))
    name = input("Enter Wardboy Name: ")
    duty = input("Enter Duty Area: ")

    rec = {"Wardboy ID": wid, "Name": name, "Duty": duty}

    f = open("Wardboy.dat", "ab")
    pickle.dump(rec, f)
    f.close()
    print("Wardboy added successfully\n")


def view_wardboy():
    try:
        f = open("Wardboy.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                print(rec)
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("No wardboy records found\n")


def search_wardboy():
    wid = int(input("Enter Wardboy ID to search: "))
    found = False

    try:
        f = open("Wardboy.dat", "rb")
        while True:
            try:
                rec = pickle.load(f)
                if rec["Wardboy ID"] == wid:
                    print("Wardboy Found:", rec)
                    found = True
                    break
            except EOFError:
                break
        f.close()
    except FileNotFoundError:
        print("File not found")

    if not found:
        print("Wardboy not found\n")


# ============ MAIN MENU ============

while True:
    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Add Doctor")
    print("5. View Doctors")
    print("6. Search Doctor")
    print("7. Add Nurse")
    print("8. View Nurses")
    print("9. Search Nurse")
    print("10. Add Wardboy")
    print("11. View Wardboys")
    print("12. Search Wardboy")
    print("13. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_patient()
    elif choice == 2:
        view_patient()
    elif choice == 3:
        search_patient()
    elif choice == 4:
        add_doctor()
    elif choice == 5:
        view_doctors()
    elif choice == 6:
        search_doctor()
    elif choice == 7:
        add_nurse()
    elif choice == 8:
        view_nurse()
    elif choice == 9:
        search_nurse()
    elif choice == 10:
        add_wardboy()
    elif choice == 11:
        view_wardboy()
    elif choice == 12:
        search_wardboy()
    elif choice == 13:
        print("Thank you for using Hospital Management System")
        break
    else:
        print("Invalid choice\n")
