println("="^80)
println("Exercise 1")
println("="^80)
primes = [2,3,5,7,11,13,17,19,23,29]
subset_primes = primes[3:8]
println(subset_primes)

println("="^80)
println("Exercise 2")
println("="^80)
vowels = ['a','e','i','o','u']
println('a' in vowels)
println('b' in vowels)

println("="^80)
println("Exercise 3")
println("="^80)
elements = Dict(
  1=>"H",
  2=>"He",
  6=>"C"
)

println(elements[2])

println("="^80)
println("Exercise 4")
println("="^80)
struct Rectangle
  height
  width

  Rectangle(height, width) = new(height, width)
end

area(r::Rectangle) = return r.height * r.width

rect = Rectangle(5, 10)
println(area(rect))

println("="^80)
println("Exercise 5")
println("="^80)
struct Stack
  items

  Stack() = new([])
end

stack_push(s::Stack, item) = push!(s.items, item)
stack_pop(s::Stack) = pop!(s.items)
stack_is_empty(s::Stack) = return length(s.items) == 0

stack = Stack()
stack_push(stack, 5)
stack_push(stack, 10)
println(stack_pop(stack))
println(stack_is_empty(stack))


println("="^80)
println("Exercise 6")
println("="^80)

mutable struct Node
  data
  next::Union{Node, Nothing}

  Node(data) = new(data, nothing)
end

mutable struct LinkedList
  head::Union{Node, Nothing}
  LinkedList() = new(nothing)
end

function node_append(ll::LinkedList, data)
  new_node = Node(data)
  println(ll.head)
  if isnothing(ll.head)
    ll.head = new_node
    return nothing
  end

  last_node = ll.head
  while last_node.next
    last_node = last_node.next
  end
  last_node.next = new_node
end

linklist = LinkedList()
node_append(linklist, 5)
node_append(linklist, 10)
println(linklist.head)
