filename = joinpath(@__DIR__, "input.txt")

function apply_op(op::Char, vals)
  if op == '+'
    return sum(vals)
  elseif op == '*'
    return prod(vals)
  else
    error("Unexpected operator: $(repr(op))")
  end
end

function parseinput1(filename)
  raw_lines = filter(l -> !isempty(strip(l)), readlines(filename))
  rows = [parse.(Int, split(l)) for l in raw_lines[1:end-1]]
  nums = stack(rows; dims=1)

  operations = Char[]
  for op in split(raw_lines[end])
    if op == "+" || op == "*"
      push!(operations, only(op))
    else
      error("Unexpected operator: $(repr(op))")
    end
  end

  length(operations) == size(nums, 2) ||
    error("Column count ($(size(nums, 2))) does not match operator count ($(length(operations)))")

  return nums, operations
end

function part1(nums, operations)
  return sum(apply_op(op, col) for (op, col) in zip(operations, eachcol(nums)))
end

function parseinput2(filename)
  raw_lines = filter(l -> !isempty(strip(l)), readlines(filename))
  width = maximum(length, raw_lines)
  return stack(collect(rpad(l, width)) for l in raw_lines)
end

function part2(grid)
  opr::Union{Nothing, Char} = nothing
  total = Int64(0)
  temp_nums = Int[]

  for row in eachrow(grid)
    op_char = last(row)
    if op_char == '+' || op_char == '*'
      opr = op_char
    end

    digits_str = strip(join(@view row[1:end-1]))
    if isempty(digits_str)
      if !isempty(temp_nums)
        isnothing(opr) && error("Missing operator for column group")
        total += apply_op(opr, temp_nums)
        empty!(temp_nums)
      end
    else
      num = tryparse(Int, digits_str)
      isnothing(num) && error("Invalid integer in column: $(repr(digits_str))")
      push!(temp_nums, num)
    end
  end

  if !isempty(temp_nums)
    isnothing(opr) && error("Missing operator for final column group")
    total += apply_op(opr, temp_nums)
  end

  return total
end

println(part1(parseinput1(filename)...))
println(part2(parseinput2(filename)))
