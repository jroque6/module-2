# Josue
# GPADean.py
# You put your last name and then your gpa and you get told whether you're in dean's list or honor roll or cooked
# variable "gpa": just your gpa amount
# variable "last_name_input": input last name

def gpa_checker():
    while True:
        last_name_input = input("Enter your last name or type ZZZ to quit: ")

        if last_name_input == "ZZZ":
            print("Quit successfully")
            break

        try:
            gpa = float(input(f"Enter your GPA, {last_name_input}: "))

            if gpa >= 3.5:
                print(f"{last_name_input}, you made it to the Dean's list")
            elif gpa >= 3.25:
                print(f"{last_name_input}, you made it to the Honor Roll list")
            else:
                print(f"{last_name_input}, RIP")
        except ValueError:
            print("Enter a valid number for GPA.")

gpa_checker()
