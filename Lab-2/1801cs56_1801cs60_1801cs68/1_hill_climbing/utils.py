import heapq
import copy
import random
import time


#############################################################################################

## Functions to read matrices from the input file ahead

def readInput(filename):
    '''This function reads the initial state and the final state from the provided filename'''

    # Read all the contents of the file
    with open(filename, 'r') as fi:
        data = fi.read()

    # Split around newline characters
    data = data.split('\n')

    # Split around spaces
    for i in range(len(data)):
        data[i] = data[i].split()

    data2 = list()

    # Remove empty lines
    for i in range(len(data)):
        if len(data[i]) > 0:
            data2.append(data[i])

    # Extract initial state and final state
    src = data2[0:3]
    dest = data2[3:6]

    return src, dest



def normalize(arr):
    '''This function removes 'T' and 'B', and replaces with numbers for easy processing of the states'''
    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] == 'B':    # replace 'B' with a 0 
                arr[i][j] = '0'
            else:                   # remove 'T' character and keep only the number
                arr[i][j] = arr[i][j][1]

    return arr



####################################################################################################

## Heuristic functions ahead

def h1(cur, dest):
    '''This function calculates number of misplaced tiles'''
    res = 0
    for i in range(3):
        for j in range(3):
            if cur[i][j] == '0':
                continue
            
            if cur[i][j] != dest[i][j]: # this tile is out of position
                res += 1

    return res


def h2(cur, dest):
    '''This function calculates the Manhattan distance of tiles from their required positions'''
    sum = 0

    location = [(-1, -1)] * 9

    for i in range(3):      # hash the locations of tile in destination state
        for j in range(3):
            location[int(dest[i][j])] = (i, j)
        
    for i in range(3):
        for j in range(3):
            if cur[i][j] == '0':
                continue
            num = int(cur[i][j])
            sum += abs(i-location[num][0]) + abs(j-location[num][1])    # use the computed hashmap to find Manhattan distance

    return sum                    


###################################################################################################


def flatten(arr):
    '''This function flattens the 3x3 matrix into a string so that it can be hashed easily'''
    res = ''
    for i in range(3):
        for j in range(3):
            res += arr[i][j]
    
    return res


def expand(a):
    '''This function expands the given string into a 3x3 matrix'''
    res = [ 
            [a[0], a[1], a[2]],
            [a[3], a[4], a[5]],
            [a[6], a[7], a[8]]
        ]
    
    return res



#####################################################################################################

## Printer functions ahead

def print_aux(a):
    '''This function helps in pretty-printing the solution'''
    for i in range(3):
        for j in range(3):
            c = a[i*3+j]
            if c == '0':
                print('B  ', end='', sep='')
            else:
                print('T', c, ' ', end='', sep='')
        print() # change line for next row
   
    print()
    return


def print_sol(src, dest, hash):
    '''This function prints the path to the solution'''
    if src == dest: # destination reached
        print_aux(src)
        return
    
    print_sol(src, hash[dest][0], hash) # do a recursive call
    print_aux(dest)

    return



def print_results(src, dest, hash, cnt, start, end, last_state):
    '''This function prints the final results'''

    tmp = flatten(dest)

    if tmp in hash:     # if solution is found
        print('Solution found!')

        print('Start state: ')
        print_aux(flatten(src))

        print('Goal Sate: ')
        print_aux(flatten(dest))

        print('Total number of states explored =', cnt)

        res = hash[tmp]

        print('Total number of states to optimal path =', res[1]+1)

        print('Optimal path: ')
        print_sol(flatten(src), tmp, hash)

        print('Optimal path cost =', res[1])

        print('Time taken for execution =', '%.6f'%(end-start), 'seconds')


    else:       # if failed to find a solution
        
        print('Solution not found')
        print('Found a local maxima!')
        print_aux(flatten(last_state))

        print('Start state: ')
        print_aux(flatten(src))

        print('Goal Sate: ')
        print_aux(flatten(dest))
        
        print('Total number of states explored before termination =', cnt)

    return




###################################################################################################

## The MAIN hill climbing function ahead

def hill_climbing(src, dest, heu):
    '''This function solves the 8-puzzle problem using hill-climbing algorithm with some sideways movements
    allowed. heu is the heuristic function to be used'''
    
    hash = dict()

    cnt = 0     # to store number of explored states
    hash[flatten(src)] = ('', 0)
    depth = 0

    cur = copy.deepcopy(src)
    val = -heu(cur, dest)

    if src == dest:     # already at the goal state
        return cur, hash, cnt

    max_sideways = 1000    # number of maximum sideways movement allowed
    side_cnt = 0        # count of sideways movements at this point   

    while True:     # run while we are able to find better neighbours

        cnt += 1
        depth += 1

        if src == dest:     # GOAL state reached
            return cur, hash, cnt

        # Locate the blank
        x, y = -1, -1
        for i in range(3):
            for j in range(3):
                if cur[i][j] == '0':
                    x, y = i, j
                    break
        
        # Shift the blank in all possible directions
        ax = [0, 0, 1, -1]
        ay = [1, -1, 0, 0]

        nei = list()
        a = val

        for i in range(4):
            dx = x + ax[i]
            dy = y + ay[i]

            if dx < 0 or dy < 0 or dx > 2 or dy > 2:
                # invalid shift
                continue
            
            # shiting the blank
            cur[x][y], cur[dx][dy] = cur[dx][dy], cur[x][y]
            
            tmp = flatten(cur)

            if tmp not in hash: 			# a new state that was not seen before
                tmp_val = -heu(cur, dest)
                a = max(a, tmp_val)
                if tmp_val >= val:
                    nei.append((dx, dy, tmp_val))

            cur[x][y], cur[dx][dy] = cur[dx][dy], cur[x][y]


        # all the 'equal or better' neighbours are in nei[] list
        
        if len(nei) == 0:       # no new neighbours found
            return cur, hash, cnt
        
        else:       
            random.shuffle(nei)
            if a == val:    # a flat region detected; hope it's a shoulder
                if side_cnt == max_sideways:    # maximum sideways tried; very likely that it's a plateau and not a shoulder
                    return cur, hash, cnt
                
                else:   # choose one of the neighbours to move to
                    side_cnt += 1
                    
                    dx, dy, val = nei[0]

                    tmp = flatten(cur)
                    cur[x][y], cur[dx][dy] = cur[dx][dy], cur[x][y]
                    hash[flatten(cur)] = (tmp, depth)
            
            else:   # better neighbours found, so move to them
                side_cnt = 0

                best_nei = list()
                
                for i in range(len(nei)):
                    if nei[i][2] == a:
                        best_nei.append(nei[i])

                dx, dy, val = best_nei[0]

                tmp = flatten(cur)

                cur[x][y], cur[dx][dy] = cur[dx][dy], cur[x][y]

                hash[flatten(cur)] = (tmp, depth)



