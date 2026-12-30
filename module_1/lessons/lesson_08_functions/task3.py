# AI log: none

def make_operation(operator, *operands):
    if len(operands) == 0:
        print('At least one operand is required')
        return 0

    result = operands[0]

    match operator:
        case '+':
            for operand in operands[1:]:
                result += operand
        case '-':
            for operand in operands[1:]:
                result -= operand
        case '*':
            for operand in operands[1:]:
                result *= operand

    return result

print(make_operation('-', 10)) # prediction: 10
print(make_operation('*', 2, 0.5, 3)) # prediction: 3