from task1_loan_emi import calculate_emi


def write_result(f, label, principal, rate, months):
    """Run one case and write it to the file. Handles errors too."""
    f.write(f"=== {label} ===\n")
    try:
        emi = calculate_emi(principal, rate, months)
        total_payment = emi * months
        total_interest = total_payment - principal


        f.write(f"Principal amount : {principal:,.2f}\n")
        f.write(f"Annual Rate      : {rate:.2f}%\n")
        f.write(f"Tenure           : {months} months\n")
        f.write(f"Monthly EMI      : {emi:,.2f}\n")
        f.write(f"Total Payment    : {total_payment:,.2f}\n")
        f.write(f"Total Interest   : {total_interest:,.2f}\n\n")

    except ValueError as error:
        f.write(f"Invalid input: {error}\n\n")