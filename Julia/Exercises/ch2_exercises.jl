# Exercise 1
time_greeting(name, time_of_day) = println("Good $time_of_day, $name")

time_greeting("Alice", "morning")


# Exercise 2
colors = ["red", "green", "blue", "yellow"]

for color in colors
  println(color)
end

# Exercise 3
function simple_calculator(num1, num2, operator)
  if operator == "+"
    return num1 + num2
  elseif operator == "-"
    return num1 - num2
  elseif operator == "/"
    return num1 / num2
  elseif operator == "*"
    return num1 * num2
  end
  return nothing
end

println(simple_calculator(5, 3, "+"))

# Exercise 4
is_leap_year(n) = return n % 4 == 0

println(is_leap_year(2000))
println(is_leap_year(1900))

# Exercise 5
get_square(n) = n^2

println(get_square(6))

# Exercise 6
function recursive_factorial(n)
  if n == 1
    return 1
  end

  return n * recursive_factorial(n-1)
end

println(recursive_factorial(4))


# Exercise 7
function countdown_gen(n)
  Channel{Int}(
    function (channel)
      for i in n:-1:1
        put!(channel, i)
      end
    end
  )
end

for i in countdown_gen(3)
  println(i)
end
