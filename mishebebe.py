nssf = 80
shif = 200
service_charge = 100

overtime_hours = int(input("Enter hours worked overtime: "))
basic_salary = int(input("Enter employee's basic salary: "))

if overtime_hours <= 50 and overtime_hours > 0:
    overtime = overtime_hours * 300

elif overtime_hours > 50:
    overtime = (300 * 50) + (350 * (overtime_hours - 50))

else:
    print("Invalid")

gross_pay = basic_salary + overtime

if gross_pay >= 50000:
    paye = 0.14 * gross_pay

elif gross_pay >= 40000 and gross_pay <= 49999:
    paye = 0.12 * gross_pay

elif gross_pay >= 35000 and gross_pay <= 39999:
    paye = 0.11 * gross_pay

elif gross_pay >= 25000 and gross_pay <= 34999:
    paye = 0.08 * gross_pay

elif gross_pay >= 16000 and gross_pay <= 24999:
    paye = 0.05 * gross_pay

elif gross_pay >= 9500 and gross_pay <= 15999:
    paye = 0.03 * gross_pay

elif gross_pay < 9500 and gross_pay > 0:
    paye = 0

else:
    print("Invalid")

net_pay = gross_pay - (paye + nssf + shif + service_charge)

print(f"Gross Pay: kshs {gross_pay} \nPAYE: kshs {paye} \nNet Pay: kshs {net_pay}")