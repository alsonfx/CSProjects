#=
2095. Delete the Middle Node of a Linked List
Solved
Medium
Topics
premium lock icon
Companies
Hint
You are given the head of a linked list. Delete the middle node, and return the head of the modified linked list.

The middle node of a linked list of size n is the ⌊n / 2⌋th node from the start using 0-based indexing, where ⌊x⌋ denotes the largest integer less than or equal to x.

For n = 1, 2, 3, 4, and 5, the middle nodes are 0, 1, 1, 2, and 2, respectively.


Example 1:


Input: head = [1,3,4,7,1,2,6]
Output: [1,3,4,1,2,6]
Explanation:
The above figure represents the given linked list. The indices of the nodes are written below.
Since n = 7, node 3 with value 7 is the middle node, which is marked in red.
We return the new list after removing this node. 
Example 2:


Input: head = [1,2,3,4]
Output: [1,2,4]
Explanation:
The above figure represents the given linked list.
For n = 4, node 2 with value 3 is the middle node, which is marked in red.
Example 3:


Input: head = [2,1]
Output: [2]
Explanation:
The above figure represents the given linked list.
For n = 2, node 1 with value 1 is the middle node, which is marked in red.
Node 0 with value 2 is the only node remaining after removing node 1.


Constraints:

The number of nodes in the list is in the range [1, 105].
1 <= Node.val <= 105
=#

# ==============================================================================
# UMPIRE METHOD
# ==============================================================================
#
# U - UNDERSTAND:
#   - Input: The head of a singly linked list (`head`).
#   - Output: The head of the modified linked list with the middle node deleted.
#   - Middle Definition: The ⌊n / 2⌋th node (0-indexed).
#       * n = 1: index 0 (the only node -> list becomes empty, return nothing)
#       * n = 2: index 1 (the 2nd node)
#       * n = 3: index 1 (the 2nd node)
#       * n = 4: index 2 (the 3rd node)
#       * n = 7: index 3 (the 4th node)
#   - Constraints:
#       * Length: 1 to 10^5 nodes.
#       * Values: 1 to 10^5.
#   - Edge Cases:
#       * Single node (n = 1): Deleting the node returns `nothing`.
#       * Two nodes (n = 2): Delete the 2nd node, head remains.
#
# M - MATCH:
#   - Pattern: Fast and Slow Pointers (Floyd's Tortoise and Hare).
#   - Auxiliary Pattern: Dummy / Sentinel node before `head`.
#       * Placing `slow` one step behind `fast` (starting `slow` at `dummy` and
#         `fast` at `head`) ensures that when `fast` reaches the end, `slow` is
#         positioned directly before the node to be deleted.
#       * Deletion is then a clean O(1) pointer skip: `slow.next = slow.next.next`.
#
# P - PLAN:
#   1. Check base case: If list is empty (`head === nothing`) or has 1 node
#      (`head.next === nothing`), deleting the middle yields `nothing`.
#   2. Create a dummy node: `dummy = ListNode(0, head)`.
#   3. Initialize `slow = dummy` and `fast = head`.
#   4. While `fast !== nothing && fast.next !== nothing`:
#        - Advance `slow = slow.next` (1 step).
#        - Advance `fast = fast.next.next` (2 steps).
#   5. `slow` is now immediately before the middle node.
#   6. Bypass the middle node: `slow.next = slow.next.next`.
#   7. Return `dummy.next`.
#
# I - IMPLEMENT:
#   (See implementation below)
#
# R - REVIEW:
#   - Dry-run with n = 4: [1, 2, 3, 4]
#       dummy -> 1 -> 2 -> 3 -> 4
#       Start: slow = dummy, fast = 1
#       Step 1: slow = 1, fast = 3
#       Step 2: slow = 2, fast = nothing (loop ends)
#       slow.next was 3. slow.next = slow.next.next (4).
#       List becomes: [1, 2, 4]. Correct!
#
# E - EVALUATE:
#   - Time Complexity: O(N) — single pass where fast moves 2 steps at a time (N/2 iterations).
#   - Space Complexity: O(1) auxiliary space — only two pointer variables and a sentinel node.
# ==============================================================================

# Definition for singly-linked list node in Julia
mutable struct ListNode
  val::Int
  next::Union{ListNode,Nothing}
end

ListNode(val::Int) = ListNode(val, nothing)
ListNode() = ListNode(0, nothing)

"""
deleteMiddle(head::Union{ListNode, Nothing})::Union{ListNode, Nothing}

Deletes the middle node (⌊n / 2⌋th node) of the linked list and returns the head.
"""
function deleteMiddle(head::Union{ListNode,Nothing})::Union{ListNode,Nothing}
  # If the list is empty or has only one node, deleting it leaves an empty list
  if head === nothing || head.next === nothing
    return nothing
  end

  dummy = ListNode(0, head)
  slow = dummy
  fast = head

  # Fast moves 2 steps, slow moves 1 step
  while fast !== nothing && fast.next !== nothing
    slow = slow.next
    fast = fast.next.next
  end

  # slow is pointing to the node preceding the middle node
  slow.next = slow.next.next

  return dummy.next
end

# ------------------------------------------------------------------------------
# Helper Utilities & Verification
# ------------------------------------------------------------------------------

# Helper: Build a linked list from a Julia Vector
function list_from_vector(arr::Vector{Int})::Union{ListNode,Nothing}
  isempty(arr) && return nothing
  head = ListNode(arr[1])
  curr = head
  for val in arr[2:end]
    curr.next = ListNode(val)
    curr = curr.next
  end
  return head
end

# Helper: Convert a linked list back to a Julia Vector
function vector_from_list(head::Union{ListNode,Nothing})::Vector{Int}
  res = Int[]
  curr = head
  while curr !== nothing
    push!(res, curr.val)
    curr = curr.next
  end
  return res
end

l1 = list_from_vector([1, 3, 4, 7, 1, 2, 6])
println("original list: ", vector_from_list(l1))
println("modified list: ", vector_from_list(deleteMiddle(l1)))

# using Test

# @testset "Delete Middle Node Tests" begin
#     # Example 1: Odd length (n = 7)
#     l1 = list_from_vector([1, 3, 4, 7, 1, 2, 6])
#     @test vector_from_list(deleteMiddle(l1)) == [1, 3, 4, 1, 2, 6]

#     # Example 2: Even length (n = 4)
#     l2 = list_from_vector([1, 2, 3, 4])
#     @test vector_from_list(deleteMiddle(l2)) == [1, 2, 4]

#     # Example 3: Two elements (n = 2)
#     l3 = list_from_vector([2, 1])
#     @test vector_from_list(deleteMiddle(l3)) == [2]

#     # Edge Case: Single element (n = 1)
#     l4 = list_from_vector([1])
#     @test deleteMiddle(l4) === nothing

#     # Edge Case: Three elements (n = 3)
#     l5 = list_from_vector([1, 2, 3])
#     @test vector_from_list(deleteMiddle(l5)) == [1, 3]
# end

# println("All test cases passed successfully!")
