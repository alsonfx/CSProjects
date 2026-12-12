using Base: EachLine
filename = "test.txt"

function hw_solver(hw)
  total = 0
  for row in eachrow(hw)
    if contains(row[end], "*")
      total += prod(parse.(Int, row[1:end-1]))
    else
      total += sum(parse.(Int, row[1:end-1]))
    end
  end
  return total
end

function hw_solver2(hw)
  total = 0
  for row in eachrow(hw)
    temp = stack(row[1:end-1])
    nums = []
    for num in eachrow(temp)
      push!(nums, parse(Int, strip(join(num))))
    end
    if contains(row[end], "*")
      total += prod(nums)
    else
      total += sum(nums)
    end
  end
  return total
end


function main()
  hw = []
  open(filename) do file
    for line in eachline(file)
      #push!(hw, [x for x in split(line, r"\s+") if x != ""])
      push!(hw, [x.match for x in collect(eachmatch(r"\s*\d*", line))])
    end
  end
  hw = stack(hw)
  println(hw_solver(hw))
  #println(hw_solver2(hw))
end


main()
