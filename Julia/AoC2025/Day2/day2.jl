# Input: a single line with ranges of numbers separated by commas.
# Output: sum of invalid IDs (numbers within ranges) that repeat
#         the same numbers (AKA: first half match second half)

filename = "input.txt"

# Helper function that returns 0 if the value does not repeat
# and returns the number if the first half of the number repeats
# in the second half AKA: 123123 or 1010
function test_repeat1(num)
  idx = string(num)
  if length(idx) % 2 == 0
    midp = Int(length(idx) / 2)
    if parse(Int, idx[1:midp]) == parse(Int, idx[midp+1:end])
      return num
    end
  end
  return 0
end

function test_repeat2(num)
  # Convert number to string
  idx = string(num)
  # Search strings that are at most half the size
  # of the input number. Anything more will never
  # meet the requirements.
  midp = fld(length(idx), 2)
  for x in collect(1:midp)
    # Create substring of number
    subnum = idx[1:x]
    # convert substring of number and duplicate to the length of
    # the number. If the duplicated substring matches the
    # number, return number.
    test_idx = repeat(subnum, fld(length(idx), length(subnum)))
    if parse(Int, test_idx) == num
      return num
    end
  end
  return 0
end

function main()
  invalids= []
  invalid_sum1 = 0
  invalid_sum2 = 0
  open(filename) do file
    ranges = split(readline(file), ",")
    for range in ranges
      n_start, n_end = (parse(Int, x) for x in split(range, "-"))
      for x in collect(n_start:n_end)
        invalid_sum1 += test_repeat1(x)
        t_value = test_repeat2(x)
        if t_value != 0 push!(invalids, t_value) end
        invalid_sum2 += t_value
      end
    end
  end
  println("Part 1 sum: $invalid_sum1")
  println("Part 2 sum: $invalid_sum2")
end

main()
