def fa_eligibility(
        age,
        lived_in_ca_2yrs,
        worked_in_ca_6mo,
        parents_in_ca_1yr,
        volunteered_w_proof,
        house_income
):
    if age < 18 or age > 24:  # check age requirement
        return "Ineligible"
    if lived_in_ca_2yrs or worked_in_ca_6mo or parents_in_ca_1yr or volunteered_w_proof:  # check residency requirement
        return "Eligible"
    if house_income < 5000:  # check income requirement
        return "See Dean"
    return "Ineligible"  # residency and income requirements not met
