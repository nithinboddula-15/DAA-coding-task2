def karatsuba_multiply(a, b):
    a_str = str(a)
    b_str = str(b)

    if len(a_str) == 1 or len(b_str) == 1:
        return a * b

    max_length = max(len(a_str), len(b_str))
    half_length = max_length // 2

    a_high = int(a_str[:-half_length]) if len(a_str) > half_length else 0
    a_low = int(a_str[-half_length:])
    b_high = int(b_str[:-half_length]) if len(b_str) > half_length else 0
    b_low = int(b_str[-half_length:])

    part1 = karatsuba_multiply(a_low, b_low)  # low * low
    part2 = karatsuba_multiply((a_low + a_high), (b_low + b_high))  # (low + high) * (low + high)
    part3 = karatsuba_multiply(a_high, b_high)  # high * high

    return (part3 * 10**(2 * half_length)) + ((part2 - part3 - part1) * 10**half_length) + part1

if __name__ == "__main__":
    first_num = int(input("Enter the first long integer: "))
    second_num = int(input("Enter the second long integer: "))
    product = karatsuba_multiply(first_num, second_num)
    print(f"The product of {first_num} and {second_num} is: {product}")