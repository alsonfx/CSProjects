def missingNumber(nums):
  act = [x for x in range(1,len(nums))]
  for a, b in zip(nums, act):
    if a != b:
      return [a, b]
  return 0


print(missingNumber([1, 2, 3, 4, 5, 6, 8, 8, 9, 10]))