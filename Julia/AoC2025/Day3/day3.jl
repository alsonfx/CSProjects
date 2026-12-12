using Base: EachLine
filename = "input.txt"

# Read each line in file and convert into an array of integers
function create_banks(filename)
  open(filename) do f
    banks = Vector()

    while ! eof(f)
      bank = readline(f)
      push!(banks, bank)
    end

    return map(x -> parse.(Int, x), split.(banks, ""))
  end
end


function max_jolts1(banks)
  first, second = 0, 0
  
  for bank in banks
    max_i = argmax(bank[1:end-1])
    first = bank[max_i]
    second = maximum(getindex(bank, max_i+1:lastindex(bank)))
  end

  return parse(Int, string(first, second))
end

max_jolts1(create_banks(filename))