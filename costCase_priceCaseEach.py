import math

def round_up_to_custom_endings(price):
    """
    Rounds UP to the nearest allowed psychological price ending.
    Uses:
      - .19 .29 .39 .49 .59 .69 .79 .89 .99 for prices < $5
      - .49 or .99 for prices >= $5
    """
    if price < 5:
        endings = [0.19, 0.29, 0.39, 0.49, 0.59, 0.69, 0.79, 0.89, 0.99]
    else:
        endings = [0.49, 0.99]

    dollar_part = math.floor(price)
    candidates = []

    for ending in endings:
        candidate = dollar_part + ending
        if candidate < price:
            candidate = dollar_part + 1 + ending
        candidates.append(candidate)

    return min(candidates)


def calculate_price_per_each(cost_per_case, units_per_case, margin_each):
    """
    Computes price per unit, then rounds up to appropriate psychological ending.
    """
    cost_per_unit = cost_per_case / units_per_case
    raw_price = cost_per_unit / (1 - margin_each)
    return round_up_to_custom_endings(raw_price)


def calculate_price_per_case(cost_per_case, margin_case):
    """
    Computes price per case, then rounds up to appropriate psychological ending.
    """
    raw_price = cost_per_case / (1 - margin_case)
    return round_up_to_custom_endings(raw_price)


# -------------------------
# Example usage:
cost_per_case  = 31.37
units_per_case = 50

margin_each = 0.65
margin_case = 0.50
# margin_each = 0.70
# margin_case = 0.55

price_each = calculate_price_per_each(cost_per_case, units_per_case, margin_each)
price_case = calculate_price_per_case(cost_per_case, margin_case)

print("Price per each:", price_each, "margin_each::", margin_each)
print("Price per case:", price_case, "margin_case::", margin_case)
