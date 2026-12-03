
def infix_to_postfix(expression):

    stack = []
    result = []

    # Operator precedence
    precedence = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
        "^": 3
    }

    for char in expression:

        # Ignore spaces
        if char == " ":
            continue

        # If operand, add directly to result
        if char.isalnum():
            result.append(char)

        # Opening bracket
        elif char == "(":
            stack.append(char)

        # Closing bracket
        elif char == ")":

            while stack and stack[-1] != "(":
                result.append(stack.pop())

            if not stack:
                raise ValueError("Invalid expression")

            stack.pop()  # Remove opening bracket

        # If operator
        else:

            while (
                stack
                and stack[-1] != "("
                and (
                    precedence[stack[-1]] > precedence[char]
                    or (
                        precedence[stack[-1]] == precedence[char]
                        and char != "^"
                    )
                )
            ):
                result.append(stack.pop())

            stack.append(char)

    # Pop remaining operators
    while stack:

        if stack[-1] == "(":
            raise ValueError("Invalid expression")

        result.append(stack.pop())

    return " ".join(result)


expression = "A + B * C"

print("Infix:", expression)
print("Postfix:", infix_to_postfix(expression))

