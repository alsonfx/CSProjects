"""
Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.
"""


def productExceptSelf(nums):
    tot = len(nums)
    answer = [1] * tot

    pre = 1
    post = 1
    for i in range(tot):
        answer[i] *= pre
        pre *= nums[i]
        answer[tot - i - 1] *= post
        post *= nums[tot - i - 1]

    return answer


print(productExceptSelf([1, 2, 3, 4]))
