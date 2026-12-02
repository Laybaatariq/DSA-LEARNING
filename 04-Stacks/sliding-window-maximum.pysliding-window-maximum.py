
from collections import deque

def sliding_window_maximum(arr, k):

    dq = deque()
    result = []

    for i in range(len(arr)):

        # 1. Remove indexes outside the current window
        while dq and dq[0] <= i - k:
            dq.popleft()

        # 2. Remove smaller elements from the back
        while dq and arr[dq[-1]] <= arr[i]:
            dq.pop()

        # 3. Add current index
        dq.append(i)

        # 4. Window is complete: record its maximum
        if i >= k - 1:
            result.append(arr[dq[0]])

    return result


arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

print("Original Array:", arr)
print("Window Size:", k)
print("Maximum:", sliding_window_maximum(arr, k))

