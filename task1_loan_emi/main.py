import sys
from datetime import datetime
from task1_loan_emi import calculate_emi

class Tee:
    """Send output to both the terminal and a file."""
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)

    def flush(self):
        for s in self.streams:
            s.flush()

def main():

    log_file = open("sample_output.txt", "a")
    original_stdout = sys.stdout
    sys.stdout = Tee(sys.stdout, log_file)

    try:

        print(f"\n=== Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
        print("Welcome to the EMI Calculator")
        print("=" * 40)
        print("Loan Emi Calculator")
        print("=" * 40)

        while True:
            try:
                principal = float(input("Enter principal amount: "))
                annual_rate = float(input("Enter annual interest rate (%): "))
                months = int(input("Enter loan tenure in months: "))

                emi = calculate_emi(principal, annual_rate, months)

                total_payment = emi * months
                total_interest = total_payment - principal

                print("\n--- EMI Result ---")
                print(f"Principal amount : {principal:,.2f}")
                print(f"Annual Rate      : {annual_rate:.2f}%")
                print(f"Tenure           : {months} months")
                print(f"monthly EMI      : {emi:,.2f}")
                print(f"Total Payment    : {total_payment:,.2f}")
                print(f"Total interest   : {total_interest:,.2f}")

                
            except ValueError as error:
                print(f"Invalid input {error}")
                print("Please try again. \n")

                continue
             # --- ask whether to continue ---
            choice = input(
                "\nPress Enter to calculate another, or type 'exit' to quit: "
            ).strip().lower()

            if choice in ("exit", "quit", "q", "no", "n"):
                print("Goodbye!")
                break

    except KeyboardInterrupt:
        print("\n\nInterrupted. Goodbye!")

    finally:
        # always restore stdout and close the file, even if something crashes
        sys.stdout = original_stdout
        log_file.close()

if __name__ == "__main__":
    main()


