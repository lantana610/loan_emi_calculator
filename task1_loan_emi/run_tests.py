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

    with open("sample_output.txt", "w") as f:

        # --- Valid test cases ---
        write_result(f, "Test 1: 100000, 10%, 12 months", 100000, 10, 12)
        write_result(f, "Test 2: 500000, 8.5%, 60 months", 500000, 8.5, 60)
        write_result(f, "Test 3: 12000, 0%, 12 months", 12000, 0, 12)

        # --- Invalid test cases (these should show the error message) ---
        write_result(f, "Test 4: -500, 10%, 12 months (invalid)", -500, 10, 12)
        write_result(f, "Test 5: 100000, 10%, 0 months (invalid)", 100000, 10, 0)
        write_result(f, "Test 6: 100000, -5%, 12 months (invalid)", 100000, -5, 12)

    print("sample_output.txt created successfully.")