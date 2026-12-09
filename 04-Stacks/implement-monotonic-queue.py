
from collections import deque


def sliding_window_maximum(arr, k):

    # Deque stores indexes, not actual values
    dq = deque()

    # Stores maximum element of each window
    result = []

    # Traverse the array
    for i in range(len(arr)):

        # STEP 1:
        # Remove indexes that are outside the current window
        while dq and dq[0] <= i - k:
            dq.popleft()

        # STEP 2:
        # Remove smaller elements from the back
        # They cannot become maximum while current
        # larger element is inside the window
        while dq and arr[dq[-1]] <= arr[i]:
            dq.pop()

        # STEP 3:
        # Add current element's index
        dq.append(i)

        # STEP 4:
        # Start recording maximum after first
        # complete window has been formed
        if i >= k - 1:

            # Front of deque contains maximum index
            result.append(arr[dq[0]])

    return result


# ---------------- TESTING ----------------

arr = [1, 3, -1, -3, 5, 3, 6, 7]

k = 3

print("Original Array:", arr)
print("Window Size:", k)

print("Sliding Window Maximum:",
      sliding_window_maximum(arr, k))

