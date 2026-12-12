function isPalindrome(s)
  s = lowercase(filter(c -> isletter(c) || isdigit(c), s))
  return s == reverse(s)
end

using Test
t1 = "A man, a plan, a canal: Panama"
println(@test isPalindrome(t1) == true)
