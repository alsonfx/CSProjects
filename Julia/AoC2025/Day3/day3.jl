filename = joinpath(@__DIR__, "input.txt")

# Read each non-empty line in file and convert into a vector of integers
function create_banks(filename)
  return [parse.(Int, collect(strip(line))) for line in eachline(filename) if !isempty(strip(line))]
end

# input: array of arrays of integers, number of digits k
# output: sum of all maximum k-digit numbers that can be formed
#         from left to right of each array
function max_jolts(banks, k)
  total = Int64(0)

  for bank in banks
    val = Int64(0)
    max_i = 0
    for n in (k - 1):-1:0
      max_i += argmax(@view bank[max_i+1:end-n])
      val = 10 * val + bank[max_i]
    end
    total += val
  end

  return total
end

banks = create_banks(filename)
println(max_jolts(banks, 2))
println(max_jolts(banks, 12))
