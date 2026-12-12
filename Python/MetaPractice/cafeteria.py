from typing import List


def getMaxAdditionalDinersCount(N: int, K: int, M: int, S: List[int]) -> int:
    """
    Approach:
      1. Sort our list of diners
      2. create a bin to store new diners
      3. start at the first seat of the table -> cur
      4. find seats that are obstructed using
         first diner in S to determine left and right constraints
      5. if there is a gap, fill in gap with diners separating them
         by K + 1 seats.
      6. repeat process

    """

    S.sort()
    result = 0
    cur = 1

    for s in S:
        left = cur
        right = s - K - 1
        if left <= right:
            result += (right - left) // (K + 1) + 1
        cur = s + K + 1

    if cur <= N:
        result += (N - cur) // (K + 1) + 1

    return result


print(f"Test 1: {getMaxAdditionalDinersCount(10, 1, 2, [2, 6])}")
print(f"Test 2: {getMaxAdditionalDinersCount(15, 2, 3, [11, 6, 14])}")
