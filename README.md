# Corporate Payroll Tax Estimator


## Objective
Use arithmetic operators and conditional statements to apply progressive tax brackets to an employee's gross salary.

**Expected outcome:** An automated calculator that helps HR departments estimate tax deductions and net pay under the specified tax schedule.

## Features
- Employee name and annual gross salary input.
- Progressive tax calculation, marginal tax bracket and effective tax rate.
- Annual and monthly gross salary, tax deduction and net salary.
- Input validation, exception handling and accurate `Decimal` rounding.

## Tax Brackets

| Annual salary portion (Rs.) | Marginal rate |
|---|---:|
| Up to 2,50,000 | 0% |
| Above 2,50,000 to 5,00,000 | 5% |
| Above 5,00,000 to 10,00,000 | 10% |
| Above 10,00,000 | 20% |

Each rate applies only to income within its bracket.

## How to Run
Requires Python 3.10 or later. No external libraries are needed.

```bash
python payroll_tax_estimator.py
```

Enter the employee name and annual gross salary (without commas).

## Sample Output

For an annual gross salary of Rs. 7,50,000:

| Salary details | Annual (Rs.) | Monthly (Rs.) |
|---|---:|---:|
| Gross salary | 7,50,000.00 | 62,500.00 |
| Tax deduction | 37,500.00 | 3,125.00 |
| Net salary | 7,12,500.00 | 59,375.00 |

**Marginal rate:** 10% | **Effective tax rate:** 5.00%

## Output Screenshots

[Zero tax](screenshots/zero_tax_salary.png) · [Moderate salary](screenshots/moderate_salary.png) · [High salary](screenshots/high_salary.png) · [Invalid input](screenshots/invalid_input.png) · [Negative salary](screenshots/negative_salary.png)

## Testing
18 functional verification scenarios passed, covering valid salaries, tax boundaries, monetary rounding and invalid inputs. Five actual output screenshots are included. No separate testing script is required to run the project.

## Directory Structure

```text
Corporate-Payroll-Tax-Estimator/
├── payroll_tax_estimator.py
├── screenshots/
└── README.md
```

## Scope
The tax brackets are illustrative, not statutory. PF, professional tax and other payroll deductions are outside the current scope.

**Author:** Tiyasha Sardar
