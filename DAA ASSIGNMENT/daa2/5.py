def brute_force_knapsack(wt, val, cap):
    n = len(wt)
    best_value = 0
    chosen_items = []

    for combo in range(1 << n): 
        total_wt = 0
        total_val = 0
        items = []
        for bit in range(n):
            if combo & (1 << bit):  
                total_wt += wt[bit]
                total_val += val[bit]
                items.append(bit)
        if total_wt <= cap and total_val > best_value:
            best_value = total_val
            chosen_items = items

    return best_value, chosen_items

if __name__ == "__main__":
    wt = list(map(int, input("Enter weights of 6 items separated by space: ").split()))
    val = list(map(int, input("Enter values of 6 items separated by space: ").split()))
    cap = int(input("Enter the maximum capacity of the knapsack: "))

    if len(wt) != 6 or len(val) != 6:
        print("Please enter exactly 6 weights and 6 values.")
    else:
        result_value, result_items = brute_force_knapsack(wt, val, cap)
        print(f"Maximum value in Knapsack = {result_value}")
        print(f"Items included (0-indexed): {result_items}")