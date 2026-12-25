# loan_emi_calculator

# Task 1: Loan EMI Calculator

## Objective
Calculate the monthly installment (EMI) for a loan using the standard
EMI formula and display a formatted result.

## Formula
EMI = P × R × (1+R)^N / ((1+R)^N − 1)

- P = principal amount
- R = monthly interest rate = annual_rate / 12 / 100
- N = loan tenure in months


## How to run
    python task1_loan_emi.py

## Features
- Interactive input for principal, annual rate, and tenure
- Annual rate converted to monthly rate
- Handles 0% interest edge case
- Input validation with retry on invalid input
- Formatted output with total payment and total interest
- Built-in self-tests

## Sample output
    Principal amount : 100,000.00
    Annual rate      : 10.00%
    Tenure           : 12 months
    Monthly EMI      : 8,791.59
    Total payment    : 105,499.04
    Total interest   : 5,499.04


## Test cases
| Principal | Rate | Months | Result |
|---|---|---|---|
| 100000 | 10 | 12 | 8,791.59 |
| 12000 | 0 | 12 | 1,000.00 |
| -500 | 10 | 12 | Invalid input error |

