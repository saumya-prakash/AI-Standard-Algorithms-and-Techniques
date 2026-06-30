# Parse the input expression and create a parse tree
# Try to derive FALSE (0). If 0 is derived, then the input expression is NOT A THEOREM. Otherwise,
# it is a THEOREM.


from scan import scan_brackets, scan_variables, remove_whitespaces
from tree import parse, test, preorder

# Input the expression
expr = input("Enter the expression: ")

# Remove the whitespaces
expr = remove_whitespaces(expr)

# Scan the 'expr' to get locations of the brackets
bracket = scan_brackets(expr)

# Collect all the varibles
variable = scan_variables(expr)

print()

print('[+] Input scanned successfully')

# Parse the expression and create a parse tree
head = parse(expr, 0, len(expr)-1, bracket, variable)

print('[+] Parse tree built successfully')

print('[-] Trying to derive False...')

print()

# Generate and test
m = len(variable)
for i in range(2**m):

    # convert i into binary
    arr = []
    for j in range(m):
        arr.append(i%2)
        i //= 2 

    # Check if False is derived
    res = test(head, arr)

    # if False derived, not a theorem
    if res == False:
        print('It is NOT a theorem')
        exit(0)


print('It is a theorem.')
exit(0)

