using Base: EachLine
filename = "input.txt"

function fresh_count(ranges, ids)
  fresh = 0
  for id in ids
    for r in ranges
      if id >= r[1] && id <= r[2]
        fresh += 1
        break
      end
    end
  end
return fresh
end
  
function fresh_ids(ranges)
  new_ranges = []
  while !isempty(ranges)
    tr = popfirst!(ranges)
    # println("checking $tr")
    changes = false
    for i in eachindex(ranges)
      # println("compare with $(ranges[i])")
      if tr[1] >= ranges[i][1] && tr[2] <= ranges[i][2]
        # println("1 - changing $tr to $(ranges[i])")
        tr = ranges[i]
        changes = true
      end
      if tr[1] <= ranges[i][1] && tr[2] >= ranges[i][2]
        changes = true
        # println("2 - changing $(ranges[i]) to $tr")
        ranges[i] = tr
      end
      if ranges[i][1] <= tr[2] <= ranges[i][2]
        # println("3 - changing $(ranges[i]) to $([tr[1], ranges[i][2]])")
        ranges[i][1] = tr[1] 
        changes = true
      elseif ranges[i][1] <= tr[1] <= ranges[i][2]
        # println("4 - changing $(ranges[i]) to $([ranges[i][1], tr[2]])")
        ranges[i][2] = tr[2]
        changes = true
      end
    end
    if !changes
      # println("no changes - adding $tr")
      push!(new_ranges, tr)
    end
  end
  # println(new_ranges)
  t_fresh = sum([x2-x1 + 1 for (x1, x2) in new_ranges])
  return t_fresh
end

function main()
  ranges = []
  ids = []
  open(filename) do file
    for line in eachline(file)
      if contains(line, "-")
        push!(ranges, [parse(Int, x) for x in split(line, "-")])
      elseif line != ""
        push!(ids, parse(Int, line))
      end
    end
  end
  println(fresh_count(ranges, ids))
  println(fresh_ids(ranges))
end

main()
