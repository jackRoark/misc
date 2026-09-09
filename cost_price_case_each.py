# https://chatgpt.com/share/69670a5f-e7cc-8002-8f9c-c8c37e453687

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
cost_per_case = 76.13
units_per_case = 4
margin_each = 0.80# 0.65
margin_case = 0.65# 0.50

price_each = calculate_price_per_each(cost_per_case, units_per_case, margin_each)
price_case = calculate_price_per_case(cost_per_case, margin_case)

print("Price per each:", price_each)
print("Price per case:", price_case)
# 57254 1.01/16.78 rounded → 1.19/18.49
# 57221 0.59/29.06 rounded → 0.69/25.99

# 57090 5.02/71.89 rounded → 5.49/68.99
# 77564 3.66/53.55 rounded → 3.69/51.99

# 3196953 3.64/7.09 rounded → 3.69/9.59
# 56321 0.23/11.95 rounded → 0.29/11.49

# 56097 0.41/26.70 rounded → 0.49/24.99
# 2062263 9.40/29.28 rounded → 9.49/27.99
print(6.99*25)