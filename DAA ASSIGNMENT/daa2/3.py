def convert_to_binary(num):
    if num == 0:
        return "0"
    bits = []
    while num > 0:
        bits.append(str(num % 2))
        num //= 2
    return ''.join(reversed(bits))

def verify_bit_position(num, pos):
    binary_str = convert_to_binary(num)
    if pos < 0 or pos >= len(binary_str):
        return False
    return binary_str[pos] == '1'

if __name__ == "__main__":
    value = int(input("Enter an integer: "))
    index = int(input("Enter the bit position to check (0-indexed from left): "))
    output = verify_bit_position(value, index)
    print(f"Bit at position {index} is 1: {output}")