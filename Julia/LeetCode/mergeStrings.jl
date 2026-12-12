#=
You are given two strings word1 and word2. Merge the strings by adding letters in alternating order, starting with word1. If a string is longer than the other, append the additional letters onto the end of the merged string.

Return the merged string.

Example 1:
Input: word1 = "abc", word2 = "pqr"
Output: "apbqcr"
Explanation: The merged string will be merged as so:
word1:  abc
word2:  pqr
merged: apbqcr

Example 2:
Input: word1 = "ab", word2 = "pqrs"
Output: "apbqrs"
Explanation: Notice that as word2 is longer, "rs" is appended to the end.
word1:  ab 
word2:  pqrs
merged: apbqrs

Example 3:
Input: word1 = "abcd", word2 = "pq"
Output: "apbqcd"
Explanation: Notice that as word1 is longer, "cd" is appended to the end.
word1:  abcd
word2:  pq 
merged: apbqcd


Constraints:
1 <= word1.length, word2.length <= 100
word1 and word2 consist of lowercase English letters.
=#
"""
mergeAlternately(word1::String, word2::String)::String

Merges `word1` and `word2` by alternating characters, appending any remaining
letters from the longer string onto the end.
"""
function mergeAlternately(word1::String, word2::String)::String
    m = min(length(word1), length(word2))
    interleaved = join(string(a, b) for (a, b) in zip(word1, word2))
    return interleaved * word1[m+1:end] * word2[m+1:end]
end



println(mergeAlternately("abc", "pqr"))
println(mergeAlternately("ab", "pqrs"))
println(mergeAlternately("abcd", "pq"))

