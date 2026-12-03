
def evaluate_postfix(expression):

    stack = []

    # Split expression into tokens
    tokens = expression.split()

    for token in tokens:

        # If token is a number, push it
        if token.lstrip("-").isdigit():
            stack.append(int(token))

        else:
            # First operand is popped second
            b = stack.pop()
            a = stack.pop()

            # Perform operation
            if token == "+":
                stack.append(a + b)

            elif token == "-":
                stack.append(a - b)

            elif token == "*":
                stack.append(a * b)

            elif token == "/":
                stack.append(int(a / b))

    return stack.pop()


expression = "2 3 * 5 +"

print("Postfix Expression:", expression)
print("Result:", evaluate_postfix(expression))

