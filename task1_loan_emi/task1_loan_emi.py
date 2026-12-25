def calculate_emi(principal, annual_interest_rate, mouths):
    """
    calculate the mouthly EMI.


    princcipal: laon amount (float)
    annual_interest_rate: annual rate in percent, e.g. 10 for 10%
    mouths: loan tenure in mouth (int)

    """
    # --- Input Validation ---
    if principal <= 0:
        raise ValueError("principal must be greater than 0.")

    if annual_interest_rate < 0:
        raise ValueError("annual rate interest must be greater than 0.")

    if mouths <= 0:
        raise ValueError("loan tenure must be a positive integer.")

    # --- Convert annual % rate to mouthly decimal rate ---

    mouthly_rate = annual_interest_rate / 12 / 100

    # --- Handle 0% interest separately (avoid divide by zeros) ---

    if mouthly_rate == 0:
        return principal / months

    

