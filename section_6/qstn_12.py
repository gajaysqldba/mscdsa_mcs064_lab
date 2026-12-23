def evaluate_postfix(expression):
    tokens = expression.split()
    stack = []

    for token in tokens:
        if token.lstrip('-').isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
            elif token == '^':
                stack.append(a ** b)

    return stack.pop()

expr = input("Enter postfix expression (space-separated, e.g., 5 3 + 2 *): ")
print("Result:", evaluate_postfix(expr))