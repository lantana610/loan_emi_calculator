from task1_loan_emi import calculate_emi


def write_result(f, label, principal, rate, months):
    """Run one case and write it to the file. Handles errors too."""
    f.write(f"=== {label} ===\n")
    try:
        emi = calculate_emi(principal, rate, months)
        total_payment = emi * months
        total_interest = total_payment - principal
