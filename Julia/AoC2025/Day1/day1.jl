# Dial is 0 to 99
# Dial starts at 50
# Input is a series of values telling you how many times you are
# moving the dial in the left or right direction.

# Count the number of times the dial stops at 0
function main()
  dial = [x for x in range(0,99)]
  dial_loc = 51
  count1 = 0
  count2 = 0
  println("Running!")
  open("input.txt") do file
    for line in eachline(file)
      steps = parse(Int, line[2:end])
      count2 += fld(steps, length(dial))
      steps = steps % length(dial)

      if line[1] == 'R'
        if steps + dial_loc > length(dial)
          if dial[dial_loc] + steps > 100 && dial_loc != 1
            println("pass 0")
            count2 += 1
          end
          dial_loc = steps + dial_loc - length(dial)
        else
          dial_loc += steps
        end
      else
        if dial_loc - steps < 1
          if dial[dial_loc] - steps < 0 && dial_loc != 1
            println("pass 0")
            count2 += 1
          end
          dial_loc = length(dial) - (steps-dial_loc)
        else
          dial_loc -= steps
        end
      end
      if dial_loc == 1
        count1 += 1
        count2 += 1
      end
      println("$line: $(dial[dial_loc])")
    end
  end
  println("Final password1: $count1")
  println("Final Password2: $count2")
end

main()
