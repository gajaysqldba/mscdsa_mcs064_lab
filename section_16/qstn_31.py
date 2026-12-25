"""
Session-16 | Question 31
Problem: Add two polynomials using exponent -> coefficient dictionaries.
"""


def add_polynomials(p1, p2):
    """Return a new dict representing p1 + p2."""
    result = dict(p1)  # Copy first polynomial

    for exp, coeff in p2.items():
        result[exp] = result.get(exp, 0) + coeff

        # Remove term if coefficients cancelled out to 0
        if result[exp] == 0:
            del result[exp]

    return result


def format_polynomial(poly):
    """Format polynomial from highest exponent to lowest."""
    if not poly:
        return "0"

    terms = []
    for exp in sorted(poly.keys(), reverse=True):
        coeff = poly[exp]
        if exp == 0:
            terms.append(f"{coeff}")
        elif exp == 1:
            terms.append(f"{coeff}x")
        else:
            terms.append(f"{coeff}x^{exp}")

    return " + ".join(terms)


if __name__ == "__main__":
    p1 = {2: 4, 0: 5}      # 4x^2 + 5
    p2 = {2: -4, 1: 3}     # -4x^2 + 3x

    total = add_polynomials(p1, p2)

    print("P1:     ", format_polynomial(p1))
    print("P2:     ", format_polynomial(p2))
    print("P1 + P2:", format_polynomial(total))