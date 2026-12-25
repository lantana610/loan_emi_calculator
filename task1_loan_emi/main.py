from task1_loan_emi import calculate_emi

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

            emi = calculate_emi(principal, annual_rate, months)

            total_payment = emi * months
            total_interest = total_payment - principal

            print("\n--- Emi Result ---")
            print(f"Principal amount : {principal:,.2f}")
            print(f"Annual Rate      : {annual_rate:.2f}%")
            print(f"tenure           : {months} months")
            print(f"monthly EMI      : {emi:,.2f}")
            print(f"Total Payment    : {total_payment:,.2f}")
            print(f"Total payment    : {total_payment:,.2f}")
            print(f"total interest   :{total_interest:,.2f}")
            break
        except ValueError as error:
            print(f"Invalid input {error}")
            print("Please try again. \n")

if __name__ == "__main__":
    main()


