def generate_permutations(items):
    if len(items) == 0:
        return None
    if len(items) == 1:
        return [items]
    all_permutations = []
    for index in range(len(items)):
        element = items[index]
        rest = items[:index] + items[index+1:]
        print(f"Element: {element}, Rest: {rest}")
        for perm in generate_permutations(rest):
            all_permutations.append([element] + perm)
    return all_permutations

if __name__ == "__main__":
    user_input = input("Enter elements separated by space: ").split()
    result_permutations = generate_permutations(user_input)
    print("All permutations:")
    for perm in result_permutations:
        print(perm)