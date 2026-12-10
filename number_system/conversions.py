"""Base conversion and binary arithmetic."""
def convert(value, source_base, target_base):
    if not 2 <= source_base <= 36 or not 2 <= target_base <= 36: raise ValueError("Bases must be between 2 and 36.")
    number = int(str(value).strip(), source_base)
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if number == 0: return "0"
    sign = "-" if number < 0 else ""; number = abs(number); output = ""
    while number:
        number, remainder = divmod(number, target_base); output = digits[remainder] + output
    return sign + output
def binary_arithmetic(a,b,operation):
    x,y = int(str(a),2),int(str(b),2)
    ops = {"+":x+y,"-":x-y,"*":x*y}
    if operation == "/" and y: return bin(x//y)[2:]
    if operation not in ops: raise ValueError("Supported binary operations: +, -, *, /.")
    return bin(ops[operation])[2:] if ops[operation] >= 0 else "-" + bin(-ops[operation])[2:]
