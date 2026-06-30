from collections import deque

def remove_whitespaces(expr):
    '''This function removes the whitespaces from in between the expression'''
    res = str()

    for c in expr:
        # Do not include any whitespace
        if c not in [' ', '\t', '\n', '\r']:
            res += c

    return res


def scan_brackets(expr):
    '''This function creates pairs of opening brackets and corresponding closing brackets'''
    n = len(expr)

    stack = deque()
    bracket = dict()    # a hashmap to store mapping from opening bracket to closing bracket

    for i in range(n):  # Scan all the characters one by one
        c = expr[i]
        
        if c == '(':    # if an opening bracket, push onto the stack
            stack.append(i)

        elif c == ')':  # if a closing bracket, form the pair with the opening bracket at the top of the stack
            
            if len(stack) == 0:
                print("Invalid expression")
                exit(1)

            st = stack.pop()
            bracket[st] = i

    if len(stack) != 0:
        print("Invalid expression")
        exit(1)

    # return the mapping of brackets
    return bracket


def scan_variables(expr):
    '''This function collects all the variables from the input expression and assigns them unique IDs'''
    n = len(expr)
    
    var_id = 0
    variable = dict()   # a hashmap to store variable -> variable_ID mapping

    for i in range(n):
        c = expr[i]

        if c not in ['~', 'v', '^', '=', '>', '(', ')',]:
            if c not in variable:
                # a new variable encountered
                variable[c] = var_id
                var_id += 1

    # return the variables and their corresponding IDs
    return variable