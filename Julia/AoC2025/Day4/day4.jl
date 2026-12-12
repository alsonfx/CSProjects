using Base: EachLine
filename = "input.txt"

function forklift_access(map)
  rmax, cmax = size(map)
  t_adjacent = 0
  for idx in CartesianIndices(map)
    rb = maximum([1, idx[1] - 1])
    rt = minimum([rmax, idx[1] + 1])
    cb = maximum([1, idx[2] - 1])
    ct = minimum([cmax, idx[2] + 1])
    if map[idx[1], idx[2]] == 1
     if sum(map[rb:rt, cb:ct]) - 1 < 4
      t_adjacent += 1
     end
    end
  end
  return t_adjacent
end

function remove_rolls(map)
  rmax, cmax = size(map)
  t_adjacent = 0
  remove = true
  while remove
    adjacent = 0
    for idx in CartesianIndices(map)
      rb = maximum([1, idx[1] - 1])
      rt = minimum([rmax, idx[1] + 1])
      cb = maximum([1, idx[2] - 1])
      ct = minimum([cmax, idx[2] + 1])
      if map[idx[1], idx[2]] == 1
        if sum(map[rb:rt, cb:ct]) - 1 < 4
          adjacent += 1
          map[idx[1], idx[2]] = 0
        end
      end
    end
    adjacent == 0 ? remove = false : t_adjacent += adjacent
  end
  return t_adjacent
end
  

function main()
  map = []
  open(filename) do file
    for line in eachline(file)
      push!(map, [x == "@" ? 1 : 0 for x in split(line, "")])
    end
  end
  map = stack(map)
  println(forklift_access(map))
  println(remove_rolls(map))
end

main()
