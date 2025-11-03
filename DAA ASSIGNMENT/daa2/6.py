def sack_solver(wt_list, val_list, cap):
    n = len(wt_list)
    best_val = 0
    best_set = []

    for mask in range(1 << n):  
        total_wt = 0
        total_val = 0
        selected = []
        for bit in range(n):
            if mask & (1 << bit):
                total_wt += wt_list[bit]
                total_val += val_list[bit]
                selected.append(bit)
        if total_wt <= cap and total_val > best_val:
            best_val = total_val
            best_set = selected

    return best_val, best_set

if __name__ == "__main__":
    wt_list = list(map(int, input("Enter weights of 6 items separated by space: ").split()))
    val_list = list(map(int, input("Enter values of 6 items separated by space: ").split()))
    cap = int(input("Enter the maximum capacity of the knapsack: "))

    if len(wt_list) != 6 or len(val_list) != 6:
        print("Please enter exactly 6 weights and 6 values.")
    else:
        best_val, best_set = sack_solver(wt_list, val_list, cap)
        print(f"Maximum value in Knapsack = {best_val}")
        print(f"Items included (0-indexed): {best_set}")