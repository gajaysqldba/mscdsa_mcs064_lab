def prod_with_addition(m, n):
    if m == 0:
        return 0
    if m < 0:
        return -prod_with_addition(-m, n)
    return prod_with_addition(m - 1, n) + n

print(prod_with_addition(2, 3))    # 6
print(prod_with_addition(-2, 3))   # -6
print(prod_with_addition(2, -3))   # -6
print(prod_with_addition(-2, -3))  # 6