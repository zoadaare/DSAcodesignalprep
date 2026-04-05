from queue import Queue
from typing import List


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while (True):
            if new_node.value == temp.value:
                return False
            if new_node.value < temp.value:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def contains(self, value):
        if self.root is None:
            return False
        temp = self.root
        while (temp):
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False

    def BFS(self):
        queue = Queue()
        result = []
        current = self.root

        queue.put(current)

        while not queue.empty():
            current = queue.get()
            result.append(current.value)
            if current.left:
                queue.put(current.left)
            if current.right:
                queue.put(current.right)
        return result

    def DFSpreorder(self):
        result = []
        current = self.root

        def traverse(current):
            result.append(current.value)
            if current.left:
                traverse(current.left)
            if current.right:
                traverse(current.right)
        traverse(current)
        return result

    def DFSpostorder(self):
        result = []
        current = self.root

        def traverse(current):
            if current.left:
                traverse(current.left)
            if current.right:
                traverse(current.right)
            result.append(current.value)

        traverse(current)
        return result

    def DFSinorder(self):
        result = []
        current = self.root

        def traverse(current):
            if current.left:
                traverse(current.left)
            result.append(current.value)
            if current.right:
                traverse(current.right)

        traverse(current)
        return result

    def maxDepth(self):
        """
        Returns the maximum depth of the binary tree (height).
        The depth is the number of nodes along the longest path from root to leaf.
        """
        def traverse(current):
            # Base case: empty node
            if current is None:
                return 0
            # Recursively find the depth of left and right subtrees
            left_depth = traverse(current.left)
            right_depth = traverse(current.right)
            # Return the maximum depth + 1 for current node
            return 1 + max(left_depth, right_depth)

        return traverse(self.root)


if __name__ == "__main__":
    my_tree = BinarySearchTree()
    my_tree.insert(47)
    my_tree.insert(21)
    my_tree.insert(76)
    my_tree.insert(18)
    my_tree.insert(27)
    my_tree.insert(52)
    my_tree.insert(82)
    #print('*'*40)

    print(my_tree.BFS())
    print(my_tree.DFSpreorder())
    print(my_tree.DFSpostorder())
    print(my_tree.DFSinorder())
    print(my_tree.maxDepth())

"""
    EXPECTED OUTPUT:
    ----------------
    [47, 21, 76, 18, 27, 52, 82]

 """

"""
def DFS(node):
    mark node as visited
    for each neighbor of node:
        if neighbor is not visited:
    DFS (neighbor)

    return


def BFS(start_node):
    mark start node as visited
    create a queue and enqueue start_node

    while queue is not empty:
        current node = dequeue from queue
        for each neighbor of current node:
            if neighbor is not visited:
                mark neighbor as visited
        enqueue neighbor
        

def bfs(start_node):
    queue = Queue()
    result = []

    queue.put(start_node)

    while queue:
        result.append(queue.get().value)
        if start_node.left:
            queue.put(start_node.left)
        if start_node.right:
            queue.put(start_node.right)
    return result



Choices: All numbers in nums
Constraint: Can't reuse the same number more than once in our path
Base Case: When the path length equals len(nums)
Backtrack Step: Pop the last number added

def backtrack(params):
	if base_case_condition:
		results.append(copy_of_solution)
		return

	for choice in choices:
		if violates_constraints:
			continue

		make_choice
		backtrack(updated_params)
		undo_choice # backtracking step


class Solution(object):
    def subsets(self, nums):
        result = []

        def backtrack(index, path):
            # Base case
            if index == len(nums):
                result.append(path[:])
                return

            # Decision 1: include nums[index]
            path.append(nums[index])
            backtrack(index + 1, path)
            path.pop()

            # Decision 2: skip nums[index]
            backtrack(index + 1, path)

        backtrack(0, [])
        return result



class Solution:

    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []

        ans, sol = [""], []
        lettermap = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}

        n = len(digits)
        def backtrack(i=0):
            if i == n:
                ans.append("".join(sol))
                return
            for c in lettermap[digits[i]]:
                sol.append(lettermap[c])
                backtrack(i+1)
                sol.pop()
        backtrack(0)
        return ans
"""
