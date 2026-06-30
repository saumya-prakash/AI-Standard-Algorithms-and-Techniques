# class for representing a Node of the tree
class Node:
    def __init__(self, id=-1):
        '''Constructor function'''
        self.operator = True    # if the node corresponds to an operator
        self.op_type = -1       # type of the operator

        self.var_id = id        # if node corresponds to a variable, then store its variable ID

        if id != -1:
            self.operator = False

        # for left and right children
        self.left = None
        self.right = None


# opcodes of the operators
opcode = {'~': 0, '^': 1, 'v': 2, '=>': 3}


def parse(expr, i, j, bracket, variable):
    '''A function that takes an input expression and builds a parse tree recursively'''
    
    if i > j:
        return None

    if i == j:  # a variable
        a = variable[expr[i]]

        tmp = Node(a)

        return tmp
    
    # if the first character is '~'
    if expr[i] == '~':
        # 2 cases arise:
        ## case-1 -  no bracket after '~', only a variable
        ## case-2 - a bracket after the '~'

        if expr[i+1] == '(':
            # negate the epression in the bracket
            tmp = Node()
            tmp.op_type = opcode['~']

            tmp.left = parse(expr, i+1, j, bracket, variable)

            return tmp
        
        elif j-i == 1:
            # ~P
            # only a variable after '~'; negate only the variable
            tmp = Node()
            tmp.op_type = opcode['~']

            tmp.left = parse(expr, i+1, j, bracket, variable)

            return tmp
        
        else:
            # ~P op Q
            # a binary opeartor after the variable
            tmp = Node()
            tmp.left = parse(expr, i, i+1, bracket, variable)

            if expr[i+2] == '^':    # AND operator
                tmp.op_type = opcode['^']
                tmp.right = parse(expr, i+3, j, bracket, variable)
            
            elif expr[i+2] == 'v':  # OR operator
                tmp.op_type = opcode['v']
                tmp.right = parse(expr, i+3, j, bracket, variable)

            elif expr[i+2: i+4] == '=>':    # IMPLY operator
                tmp.op_type = opcode['=>']
                tmp.right = parse(expr, i+4, j, bracket, variable)

            else:   # invalid expression
                print('FATAL: a binary operator missing')
                exit(1)

            return tmp



    # elif the first character is an opening bracket
    elif expr[i] == '(':
        # 2 cases arise:
        ## case-1 - no unnecssary nesting, a binary operator right after the closing bracket
        ## case-2 - redundant brackets

        st = i
        end = bracket[st]

        if end == j:    # redundant brackets
            return parse(expr, i+1, j-1, bracket, variable)
        
        # no redundant brackets, a binary operator right after the closing bracket
        # extract that operator
        k = end+1

        if expr[k] == '^':  # AND operator
            tmp = Node()
            tmp.op_type = opcode['^']

            tmp.left = parse(expr, i+1, end-1, bracket, variable)
            tmp.right = parse(expr, k+1, j, bracket, variable)

            return tmp
        
        elif expr[k] == 'v':    # OR operator
            tmp = Node()
            tmp.op_type = opcode['v']

            tmp.left = parse(expr, i+1, end-1, bracket, variable)
            tmp.right = parse(expr, k+1, j, bracket, variable)

            return tmp
    
        elif expr[k:k+2] == '=>':   # IMPLY operator
            tmp = Node()
            tmp.op_type = opcode['=>']

            tmp.left = parse(expr, i+1, end-1, bracket, variable)
            tmp.right = parse(expr, k+2, j, bracket, variable)

            return tmp
        
        else:   # invalid expression
            print('FATAL: a binary operator missing')
            exit(1)
    

    # first character not an opening bracket or '~'; must be a variable then
    else:   
        # a binary operato right after this variable
        
        if expr[i+1] == '^':    # AND operator
            tmp = Node()
            tmp.op_type = opcode['^']

            tmp.left = parse(expr, i, i, bracket, variable)
            tmp.right = parse(expr, i+2, j, bracket, variable)

            return tmp
        
        elif expr[i+1] == 'v':  # OR operator
            tmp = Node()
            tmp.op_type = opcode['v']

            tmp.left = parse(expr, i, i, bracket, variable)
            tmp.right = parse(expr, i+2, j, bracket, variable)

            return tmp
        
        elif expr[i+1: i+3] == '=>':    # IMPLY operator
            tmp = Node()
            tmp.op_type = opcode['=>']

            tmp.left = parse(expr, i, i, bracket, variable)
            tmp.right = parse(expr, i+3, j, bracket, variable)

            return tmp
        
        else:   # invalid expression
            print('FATAL: a binay operator missing')
            exit(1)
        



def test(head, arr):
    '''A function that computes the value of the expression represented in the form of parse tree from
    the given assignment'''
    if head == None:
        return True
    
    # Current node is a variable
    if head.operator == False:
        res = (arr[head.var_id] == 1)
        return res
    
    # Current node is '~' operator
    if head.op_type == 0:
        res = not( test(head.left, arr))
        return res
    
    # Current node is '^' or 'v' or '=>'
    else:
        res1 = test(head.left, arr)
        res2 = test(head.right, arr)

        if head.op_type == 1:   # AND operator
            return res1 and res2
        
        elif head.op_type == 2: # OR operator
            return res1 or res2
        
        else:   # IMPLY operator
            return ((not res1) or res2)


def preorder(head):
    '''This function prints the nodes of the parse tree in 'preorder' manner'''
    if head == None:
        return
    
    if head.operator == True:
        print(head.op_type)
    
    else:
        print(head.var_id)
    
    preorder(head.left)
    preorder(head.right)
