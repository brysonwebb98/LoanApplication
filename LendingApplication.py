from urllib.parse import quote_plus
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv
import os
import certifi

load_dotenv("password.env")
password = quote_plus(os.getenv("DB_PASSWORD"))

uri = f"mongodb+srv://brysonwebb98:{password}@lendingapplication.6dvows6.mongodb.net/?retryWrites=true&w=majority&appName=LendingApplication"
client = MongoClient(uri)

db = client["LendingApplication"]
collection = db["Applications"]

def clear():
    os.system("cls" if os.name == "nt" else "clear")
    
personalInfo = {}
loanRequest = {}

clear()
while True:
    clear()
    login_user = input("\nThank you for Choosing the Bryson Bank. Are you an underwriter or a borrower? Type 1 for Underwriter and 2 for Borrower.\n")
    
    if login_user == "1":
        
        def print_application(app):
            personal = app.get("personal info", {})
            job = app.get("jobInfo", {})
            loan = app.get("loanRequest", {})
            obligations = app.get("obligations", {})
            decision = app.get("decision_status", {})

            print(f"Applicant: {personal.get('First Name', 'N/A')} {personal.get('Last Name', 'N/A')}")
            print(f"Email: {personal.get('Email', 'N/A')}")
            print(f"Phone: {personal.get('Phone Number', 'N/A')}")
            print(f"Occupation: {job.get('Occupation', 'N/A')}")
            print(f"Loan Amount: ${loan.get('amount', 'N/A')}")
            print(f"Debt-to-Income: {app.get('Debt to Income', 'N/A')}%")
            print(f"Decision Status: {app.get('decision_status', 'N/A')}")
            print("-" * 40)
        
        while True:
            clear()
            cm_decision = input(
                "WELCOME CREDIT MANAGER. PLEASE CHOOSE FROM THE MENU BELOW: \n"
                "1. See all applications.\n"
                "2. See approved applications.\n"
                "3. See all denied applications.\n"
                "4. See pending applications.\n"
                "5. Delete an application. \n"
                "6. Search applications by filters.\n"
                "7. Approve or Deny an application.\n"
                "8. Return to Menu.\n"
                "ENTER A NUMBER TO PROCEED\n\n"
                )
            
            # VIEWING ALL APPLICATIONS:
            if cm_decision == "1":
                clear()
                print("ALL APPLICATIONS:\n\n")
                for app in collection.find():
                    print_application(app)
                input("\nPress Enter to return to menu.")
                
            # VIEWING ALL APPROVED APPLICATIONS:
            elif cm_decision == "2":
                clear()
                print("APPROVED APPLICATIONS\n\n")
                for app in collection.find({"decision_status" : "approved"}):
                    print_application(app)
                input("\nPress Enter to return to menu.")
                
           # VIEWING ALL DENIED APPLICATIONS:
            elif cm_decision == "3":
                clear()
                print("DENIED APPLICATIONS\n\n")
                for app in collection.find({"decision_status" : "denied"}):
                    print_application(app)
                input("\nPress Enter to return to menu.")
                    
            # VIEWING ALL PENDING APPLICATIONS:
            elif cm_decision == "4":
                clear()
                print("PENDING APPLICATIONS\n\n")
                for app in collection.find({"decision_status" : "pending"}):
                    print_application(app)
                input("\nPress Enter to return to menu.")
            
            # DELETING APPLICATIONS BASED ON NAME
            elif cm_decision == "5":
                print("DELETE AN APPLICATION BASED ON (LAST NAME)\n\n")
                deleted_name = input("What name would you like to delete?").upper()
                result = collection.delete_one({"personal info.Last Name" : deleted_name})
                if result.deleted_count:
                    print(f"Application(s) for {deleted_name} deleted successfully.")
                else:
                    print("No matching application found.")
                input("\nPress Enter to return to menu.")
                
            # SEARCHING APPLICATIONS BY FILTERS
            elif cm_decision == "6":
                clear()
                search_criteria = input("Review applications by: \n"
                                        "1. First Name\n"
                                        "2. Last Name\n"
                                        "3. Email.\n"
                                        "(ENTER NUMBER)\n\n")
                
                # REVIEWING APPLICATIONS BY FIRST NAME
                if search_criteria == "1":
                    name = input("What first name would you like to look up?\n").upper()
                    result = collection.find({"personal info.First Name" : name})
                # REVIEWING APPLICATIONS BY LAST NAME
                elif search_criteria == "2":
                    name = input("What name would you like to look up?\n").upper()
                    result = collection.find({"personal info.Last Name" : name})
                elif search_criteria == "3":
                    email = input("What email would you like to look up?\n").upper()
                    result = collection.find({"personal info.Email" : email})
                else:
                    print("Invalid choice.")
                    result = []
                found = False
                for app in result:
                    print_application(app)
                    found = True
                if not found:
                    print("No results found.")
                input("\nPress Enter to return to menu.")
            
            # LOAN DECISION
            elif cm_decision == "7":
                clear()
                name = input("What loan name would you like to approve/deny?").upper()
                app = collection.find_one({"personal info.First Name" : name})
                if not app:
                    input("No matching applications found. Press Enter to return.")
                else:
                    print_application(app)
                    new_status = input("Enter new status (approved/denied/pending): \n").lower()
                    if new_status in ["approved", "denied", "pending"]:
                        collection.update_one(
                            {"_id" : app["_id"]},
                            {"$set" : {"decision_status" : new_status}}
                        )
                        input(f"Application updated to '{new_status}. Press Enter to continue.")
                    else:
                        input("Invalid status. Press Enter to return.")
            
            # RETURNING TO MENU
            elif cm_decision == "8":
                clear()
                print("Returning to main menu.")
                input("Press enter to return to menu.")
                break
            
            else:
                input("Invalid choice. Press Enter to try again.")
            
    # LOAN APPLICANT SECTION
    elif login_user == "2":  
        # Personal Information
        clear()
        input("Lets gather your personal information to start. Press enter to start Your application process.")

        application_done = False
        while not application_done:
            # First Name
            clear()
            fname = input("First Name: ").upper()
            personalInfo["First Name"] = fname

            # Last Name
            clear()
            lname = input("Last Name: ").upper()
            personalInfo["Last Name"] = lname

            # Email
            clear()
            while True:
                email = input("Email: ").strip().upper()
                if "@" not in email or "." not in email.split("@")[-1]:
                    input("Please enter a valid email address. Press any button to continue.\n")
                else:
                    personalInfo["Email"] = email
                    break
            
            # Phone
            while True:
                clear()
                phone = input("Phone Number (10 digits): ").strip()
                if len(phone) == 10 and phone.isdigit():
                    personalInfo["Phone Number"] = phone
                    break
                else:
                    input("Please enter a valid 10-digit phone number. Press enter to continue.\n")
                    
            # Date of birth
            while True:
                clear()
                dob = input("Date of Birth: (MMDDYYYY)").strip()
                try:
                    dob = datetime.strptime(dob, "%m%d%Y")
                    today = datetime.today()
                    age = today.year - dob.year
                    if (today.month, today.day) < (dob.month, dob.day):
                        age -= 1
                    personalInfo["Date of Birth"] = dob
                    personalInfo["Age"] = age
                    break
                except ValueError:
                    clear()
                    input("Invalid format. Please enter as MMDDYYYY. Press Enter to continue.\n")  
                    
            # Social Security 
            while True:
                clear()
                ssn = input("Social Security (9 digits): ").strip()
                if len(ssn) == 9 and ssn.isdigit():
                    personalInfo["Social Security"] = ssn
                    break
                else:
                    clear()
                    input("Please enter a valid 9-digit SSN. Press Enter to continue.\n")
            
            # APPLICANT SUMMARY
            while True:
                clear()
                print("PERSONAL LOAN APPLICANT INFO")
                for key, value in personalInfo.items():
                    print(f"{(key + ':').ljust(30)}{value}")
                    
                applicationCorrect = input(f"\nDoes the above information look correct? If yes put 'Y' if no put 'N':  ").upper()
                if applicationCorrect == "Y":
                    application_done = True
                    break
                elif applicationCorrect == "N":
                    input("Please fill out the application again. Press Enter to continue.\n")
                    personalInfo.clear()
                    break
                else:
                    input("Please put a valid response of Y or N. Press Enter to continue.\n")

        # OCCUPATION
        clear()
        income_section_done = False
        GMI = None
        
        while not income_section_done:
            jobInfo = {}
            
            # JOB TITLE
            clear()
            occupation = input("What is your job title? ")
            jobInfo["Occupation"] = occupation if occupation else "(not provided)"
            
            # JOB LENGTH
            clear()
            while True:
                try:
                    clear()
                    jobMonths = int(input("How long have you worked for this company in months? "))
                    if jobMonths < 0:
                        raise ValueError
                    jobYears = round(jobMonths / 12, 2)
                    jobInfo["Length of Employment (years)"] = jobYears
                    break
                except ValueError:
                    input("Please enter a non-negative whole number of months. Press Enter to try again.\n")
                
            # JOB INCOME
            while True: 
                clear()
                hourly_or_salary = input("Are you paid hourly or salary? ").upper()
                
                if hourly_or_salary == "SALARY":
                    try:
                        clear()
                        AGI = int(input("What is your annual salary? (Numbers only)\n"))
                        if AGI <= 0:
                            raise ValueError
                        GMI = AGI / 12.0
                        jobInfo["Annual Income"] = AGI
                        jobInfo["Monthly Income"] = round(GMI, 2)
                        break
                    except ValueError:
                        input("Please enter a positive whole number. Press Enter to try again.\n")
                        
                elif hourly_or_salary == "HOURLY":
                    try:
                        clear()
                        hourly = round(float(input("What is your hourly rate? (Numbers only)\n")), 2)
                        if hourly <= 0:
                            raise ValueError
                        AGI = hourly * 52 * 40
                        GMI = AGI / 12.0
                        jobInfo["Annual Income"] = round(AGI, 2)
                        jobInfo["Monthly Income"] = round(GMI, 2)
                        break
                    except ValueError:
                        input("Please enter a positive whole number. Press Enter to try again.\n")
                    
            # OCCUPATION SUMMARY
            while True:
                clear()
                print("OCCUPATIONAL SUMMARY")
                for key, value in jobInfo.items():
                    print(f"{(key + ':').ljust(20)}{value}")
                    
                jobInfoCorrect = input(f"\nDoes the above information look correct? (Y/N):  ").upper()
                if jobInfoCorrect == "Y":
                    income_section_done = True
                    break
                elif jobInfoCorrect == "N":
                    input("Please fill out the application again. Press Enter to continue.\n")   
                    break
                else:
                    input("Please put a valid response of Y or N. Press Enter to continue.\n")
        if GMI is None:
            raise RuntimeError("Monthly income was not set.")
            
        # LOAN REQUEST
        request_done = False
        while request_done != True:
            try:
                clear()
                amount = int(input("What amount do you need? Enter in numbers only:  \n"))
                loanRequest["amount"] = amount
                break
            except ValueError:
                clear()
                input("That wasn't a number. Please enter digits only. Press Enter to continue.\n")
                
        while True:
            try:
                term = int(input("Enter your term from 1-5 years: \n"))
                if term in range(1,6):  
                    loanRequest["term"] = term
                    break
                else:
                    clear()
                    print("Please enter a number between 1 and 5")
            except ValueError:
                clear()
                print("Please put an actual number.")
                
        # OBLIGATIONS
        obligations = {}
        while True:
            try:
                clear()
                rent_payment = int(input("How much is your rent or mortgage payment monthly? Enter Numbers Only:\n"))
                obligations["rent"] = rent_payment
                break
            except ValueError:
                clear()
                print("Please try again.")
                
        while True:
            try:
                clear()
                auto_payment = int(input("How much is your auto loan payment? Enter Numbers Only:\n"))
                obligations["auto"] = auto_payment
                break
            except ValueError:
                clear()
                print("Please try again.")
        
        while True:
            try:
                clear()
                other_payments = int(input("How much are your other combined payments? Credit Cards, Educational Loans and Signature Loans. Enter Numbers Only:\n"))
                obligations["otherPayment"] = other_payments
                break
            except ValueError:
                clear()
                print("Please try again.")       
                
        # RATIO SECTION
        total_payments = (obligations["rent"] + obligations["auto"] + obligations["otherPayment"])
        dti = round(100 * (total_payments / GMI), 2)
        input(f"Your debt to income is {dti:.2f}%. Press enter to submit your application.\n")
                           
        # MAIN DICTIONARY
        applicant = {
            "personal info" : personalInfo,
            "jobInfo" : jobInfo,
            "loanRequest" : loanRequest,
            "obligations" : obligations,
            "Debt to Income" : float(dti),
            "decision_status" : "pending"
        }
        
        try:
            result = collection.insert_one(applicant)
            input(f"Application submitted successfully!\n"
                  f"Document ID:{result.inserted_id}\n"
                  "Press Enter to return to the main menu.")
        except Exception as e:
            input(f"Application not submitted.\n"
                  f"Error details: {e}\n"
                  "Press Enter to continue.")

    else:
        input("Input not valid. Please try again. Press Enter to continue.\n")
        

