def read_matrix(size, label):
    print(f"Enter the elements of matrix {label} row-wise (space separated):")
    mat = []
    for r in range(size):
        while True:
            try:
                line = input(f"Row {r+1}: ").strip()
                numbers = line.split()
                row_vals = list(map(int, numbers))
            except ValueError:
                print("Invalid input. Please enter integers separated by spaces.")
                continue

            if len(row_vals) != size:
                print(f"Row must contain exactly {size} integers. You entered {len(row_vals)}. Please try again.")
                continue

            mat.append(row_vals)
            break
    return mat

def display_matrix(mat, label="Result"):
    print(f"\n{label} matrix:")
    for row in mat:
        print(' '.join(map(str, row)))

def matrix_product(mat1, mat2, size):
    return [
        [sum(mat1[i][k] * mat2[k][j] for k in range(size)) for j in range(size)]
        for i in range(size)
    ]

def main():
    try:
        size = int(input("Enter the size of the square matrices: "))
        if size <= 0:
            print("Size must be a positive integer.")
            return
    except ValueError:
        print("Invalid size. Please enter a positive integer.")
        return

    mat1 = read_matrix(size, "A")
    mat2 = read_matrix(size, "B")

    if any(len(r) != size for r in mat1) or any(len(r) != size for r in mat2):
        print("Internal error: matrix sizes mismatch.")
        return

    result_mat = matrix_product(mat1, mat2, size)
    display_matrix(result_mat)

if __name__ == "__main__":
    main()