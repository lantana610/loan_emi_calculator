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