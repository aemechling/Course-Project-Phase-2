#Ashley Mechling
#CIS261 
#Course Project Phase 2
#08/10/2025

from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timedelta

def get_employee_name():
   return input("Enter employee name or type 'end' to terminate: ")
    
def get_from_date():
    while True:
        try:
            date_from_str = input("Enter your start date (mm/dd/yyyy): ")
            date_from = datetime.strptime(date_from_str, "%m/%d/%Y")
            return date_from
        except ValueError:
            print("Invalid date format. Please try again (mm/dd/yyyy).")

def get_to_date():
    while True:
        try:
            date_to_str = input("Enter your end date (mm/dd/yyyy): ")
            date_to = datetime.strptime(date_to_str, "%m/%d/%Y")
            return date_to
        except ValueError:
            print("Invalid date format. Please try again (mm/dd/yyyy).")

def get_hours_worked():
    while True:
        try:
            hours=Decimal(input("Enter hours worked:"))
            if hours > 0:
                return hours
            else:
                print("Hours worked cannot be negative. Please try again")
        except ValueError:
            print("Please enter a valid number.")

def get_hourly_rate():
    while True:
        try:
            rate=Decimal(input("Please enter your hourly rate:"))
            if rate >= 0:
                return rate
            else:
                print("Rate cannot be negative. Please try again")
        except ValueError:
            print("Please enter a valid number.")

def get_inc_tax_rate():
    while True:
        try:
            tax=Decimal(input("Enter your income tax rate:"))
            if tax >= 0 and tax <= 100:
                return tax
            else:
                print("Income tax rate must be between 0 and 100. Please try again")
        except ValueError:
            print("Please enter a valid number.")

def calculate_gross_pay(hours, rate):
    return hours * rate
def calculate_tax_amount(gross_pay_amount, tax_rate_percentage):
    return gross_pay_amount *(tax_rate_percentage / Decimal("100"))
def calculate_net_pay(gross_pay_amount, tax_amount):
    return gross_pay_amount - tax_amount
    

#Print Employee Info
def display_employee(name, start_date, end_date, hours, rate, tax_percentage, gross, tax_amt, net):
    print("\nEmployee time and pay info:")
    print(f"Employee Name: {name}")
    print(f"Start Date: {start_date.strftime('%m/%d/%Y')} End Date: {end_date.strftime('%m/%d/%Y')}")
    print(f"Hours worked: {hours}")
    print(f"Hourly Rate: ${rate.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}") 
    print(f"Gross Pay: ${gross.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    print(f"Income Tax Rate: {tax_percentage.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}%")
    print(f"Tax Amount: ${tax_amt.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    print(f"Net Pay: ${net.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")


def process_employees(employee_data_list):
    totals = {
        "employees": 0,
        "hours": Decimal("0.00"),
        "gross": Decimal("0.00"),
        "tax": Decimal("0.00"),
        "net": Decimal("0.00")
    }
    for emp in employee_data_list:
        name, start_date, end_date, hours, rate, tax_percentage = emp
        gross = calculate_gross_pay(hours,rate)
        tax_amt = calculate_tax_amount(gross, tax_percentage)
        net = calculate_net_pay(gross, tax_amt)

        display_employee(name, start_date, end_date, hours, rate, tax_percentage, gross, tax_amt, net)

        totals["employees"] += 1
        totals["hours"] += hours
        totals["gross"] += gross
        totals["tax"] += tax_amt
        totals["net"] += net

    return totals 


 #Start the loop
def main():
    print("Welcome to the payroll system.")   
    employee_data_list = []

    while True:
        name = get_employee_name()
        if name.lower() == "end":
            break

        start_date = get_from_date()
        end_date = get_to_date()
        hours = get_hours_worked()
        rate = get_hourly_rate()
        tax_percentage = get_inc_tax_rate()

        employee_data_list.append((name, start_date, end_date, hours, rate, tax_percentage))

    if employee_data_list:
        totals = process_employees(employee_data_list)
               
#Display summary totals
    if totals["employees"] >0:
        print("\nTotal for all employees:")
        print(f"Total employees processed: {totals['employees']}")
        print(f"Total hours worked: {totals['hours']}")
        print(f"Total gross pay: ${totals['gross'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
        print(f"Total tax paid: ${totals['tax'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
        print(f"Total net pay: ${totals['net'].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)}")
    else:
        print("No employee data was entered.")
            
if __name__ == "__main__":
    main()




