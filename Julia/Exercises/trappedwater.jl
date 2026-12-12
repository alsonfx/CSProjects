"""
Given n non-negative integers representing an elevation map where the width of
each bar is 1, compute how much water it can trap after raining.

Example 1:
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array
[0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
Example 2:

Input: height = [4,2,0,3,2,5]
Output: 9

Constraints:
n == height.length
1 <= n <= 2 * 104
0 <= height[i] <= 105
"""
function trapped(height)
  """
  We use a two pointer approach by setting a left max and
  right max. After we set the max, we move right or left
  depending on if the left or right max is lower. The lower
  max moves. If you establish a new max, calculated trapped water
  and then set new max. compare and repeat
  """
  lp, rp = 1, length(height)
  lmax, rmax = height[lp], height[rp]
  move_left = true
  result = 0

  for _ in 1:length(height)
    # Move pointer
    if height[lp] <= height[rp] && lp != rp
      lp += 1
      move_left = true
    elseif height[lp] > height[rp]
      rp -= 1
      move_left = false
    end

    # Add trapped water to result
    if move_left
      result += maximum([0, lmax-height[lp]])
      if lmax < height[lp] lmax = height[lp] end
    else
      result += maximum([0, rmax-height[rp]])
      if rmax < height[rp] rmax = height[rp] end
    end
  end

  return result
end

using Test
println(@test trapped([0,1,0,2,1,0,1,3,2,1,2,1]) == 6)
println(@test trapped([4,2,0,3,2,5]) == 9)
