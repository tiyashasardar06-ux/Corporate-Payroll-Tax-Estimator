# Corporate Payroll Tax Estimator
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

print("===================================")
print("   CORPORATE PAYROLL TAX ESTIMATOR")
print("===================================")
print("Based on illustrative progressive tax brackets")

employee_name = input("Enter Employee Name: ")

# Validate gross salary
while True:
    try:
        gross_salary = Decimal(input("Enter Annual Gross Salary (Rs.): "))

        if not gross_salary.is_finite():
            print("Please enter a valid salary.")
        elif gross_salary < 0:
            print("Salary cannot be negative.")
        elif gross_salary > 1000000000:
            print("Salary exceeds the supported limit.")
        elif gross_salary != round(gross_salary, 2):
            print("Enter a salary with at most two decimal places.")
        else:
            break
    except InvalidOperation:
        print("Invalid input! Please enter a numeric salary.")

# Progressive tax calculation and applicable marginal rate
if gross_salary <= 250000:
    tax = Decimal("0")
    tax_bracket = 0
elif gross_salary <= 500000:
    tax = (gross_salary - 250000) * Decimal("0.05")
    tax_bracket = 5
elif gross_salary <= 1000000:
    tax = 12500 + (gross_salary - 500000) * Decimal("0.10")
    tax_bracket = 10
else:
    tax = 62500 + (gross_salary - 1000000) * Decimal("0.20")
    tax_bracket = 20

# Round tax to two decimal places and calculate annual net salary
tax = tax.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
net_salary = gross_salary - tax

# Effective tax rate (avoid division by zero)
if gross_salary > 0:
    effective_tax_rate = (tax / gross_salary) * 100
else:
    effective_tax_rate = Decimal("0")

effective_tax_rate = effective_tax_rate.quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP)

# Monthly salary estimates
monthly_gross = gross_salary / 12
monthly_tax = tax / 12
monthly_net = net_salary / 12

# Round monthly estimates
monthly_gross = monthly_gross.quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP)
monthly_tax = monthly_tax.quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP)
monthly_net = monthly_net.quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP)

# Display payroll report
print("\n========== PAYROLL REPORT ==========")
print("Employee Name:", employee_name)
print("------------------------------------")
print("TAX INFORMATION")
print(f"Applicable Tax Bracket (Marginal Rate): {tax_bracket}%")
print(f"Effective Tax Rate: {effective_tax_rate:.2f}%")
print("------------------------------------")
print("ANNUAL SALARY BREAKDOWN")
print(f"Gross Salary  : Rs. {gross_salary:,.2f}")
print(f"Tax Deduction : Rs. {tax:,.2f}")
print(f"Net Salary    : Rs. {net_salary:,.2f}")
print("------------------------------------")
print("MONTHLY SALARY ESTIMATE")
print(f"Gross Salary  : Rs. {monthly_gross:,.2f}")
print(f"Tax Deduction : Rs. {monthly_tax:,.2f}")
print(f"Net Salary    : Rs. {monthly_net:,.2f}")
print("====================================")
