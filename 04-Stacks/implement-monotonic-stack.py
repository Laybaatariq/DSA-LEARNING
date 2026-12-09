
def next_greater_element(arr):

    # Stack will store indexes of elements
    stack = []

    # Result array initially contains -1
    # -1 means no greater element was found
    result = [-1] * len(arr)

    # Traverse the array from left to right
    for i in range(len(arr)):

        # Check if current element is greater
        # than the element at the top of stack
        while stack and arr[i] > arr[stack[-1]]:

            # Remove the index of smaller element
            index = stack.pop()

            # Current element is its next greater element
            result[index] = arr[i]

        # Push current index into stack
        stack.append(i)

    # Return the next greater elements
    return result


# ---------------- TESTING ----------------

arr = [4, 5, 2, 10, 8]

print("Original Array:", arr)

print("Next Greater Elements:",
      next_greater_element(arr))

