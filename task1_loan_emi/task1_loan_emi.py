def calculate_emi(principal, annual_interest_rate, months):
    """
    calculate the monthly EMI.


    principal: loan amount (float)
    annual_interest_rate: annual rate in percent, e.g. 10 for 10%
    months: loan tenure in months (int)

    """
    # --- Input Validation ---
    if principal <= 0:
        raise ValueError("principal must be greater than 0.")

    if annual_interest_rate < 0:
        raise ValueError("annual interest rate must be greater than 0.")

    if months <= 0:
        raise ValueError("loan tenure must be a positive integer.")

    # --- Convert annual % rate to monthly decimal rate ---

    monthly_rate = annual_interest_rate / 12 / 100

    # --- Handle 0% interest separately (avoid divide by zeros) ---

    if monthly_rate == 0:
        return principal / months

    # --- apply the emi formula ---
    factor = (1 + monthly_rate) ** months
    emi = principal * monthly_rate * factor / (factor - 1)
    return emi

    

