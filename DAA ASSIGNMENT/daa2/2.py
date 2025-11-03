def generate_combinations(items, k):
    def helper(start, current):
        if len(current) == k:
            all_combinations.append(current)
            return
        for j in range(start, len(items)):
            helper(j + 1, current + [items[j]])

    all_combinations = []
    helper(0, [])
    return all_combinations

if __name__ == "__main__":
    user_input = input("Enter elements separated by space: ").split()
    k = int(input("Enter combination length (k): "))
    result_combinations = generate_combinations(user_input, k)
    print("All combinations:")
    for combo in result_combinations:
        print(combo)