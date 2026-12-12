"""
Approach:
1. set the shortest word in the list as the longest prefix
2. scan each word to see if it matches the longest prefix
3. reduce longest prefix by 1 and repeat until longest
prefix is found
4. return "" if no prefix is found
"""

function longestCommonPrefix(strs)
  lpref = strs[argmin(length.(strs))]
  for i in length(lpref):-1:1
    lpref = lpref[1:i]
    in_words = [lpref == s[1:i] for s in strs]
    if sum(in_words) == length(strs)
      return lpref
    end
  end
  return ""
end

test_strings1 = ["flower", "flow", "flight"]
test_strings2 = ["reflower","flow","flight"]
println(longestCommonPrefix(test_strings1))
println(longestCommonPrefix(test_strings2))
