import calculate_emi(principal)

def main():
    print("Welcome to the EMI Calculator")
    print("=" * 40)
    print("Loan Emi Calculatgor")
    print("=" * 40)

    while True:
        try:
            principal = float(input("Enter principla amount: "))
            annual_rate = float(input("Enter annual interest rate (%): "))
            months = int(input("Enter loan tenure in months: "))

            emi = calcualte_emi(principal, annual_rate, months)

            total_payment = emi * months
            total_interest = total_payment - principal

            

