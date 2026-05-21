def sort_with_stack(stack):
    temp_stack = []

    while stack:
        current = stack.pop()
        while temp_stack and temp_stack[-1] > current:
            stack.append(temp_stack.pop())

        temp_stack.append(current)

    while temp_stack:
        stack.append(temp_stack.pop())

    return stack


assert sort_with_stack([5, 1, 4, 2, 3]) == [5, 4, 3, 2, 1]
assert sort_with_stack([]) == []
assert sort_with_stack([1, 2, 3]) == [3, 2, 1]