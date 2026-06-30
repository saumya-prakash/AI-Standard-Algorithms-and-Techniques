import heapq
import copy
import random
import time
import math

#################################################################################################

## Functions to read matrices from the file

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

def h1(cur, dest, isTile):
    '''This function calculates number of misplaced tiles'''
    res = 0
    for i in range(3):
        for j in range(3):
            if cur[i][j] == '0' and isTile == False:
                continue
            
            if cur[i][j] != dest[i][j]: # this tile is out of position
                res += 1

    return res


def h2(cur, dest, isTile):
    '''This function calculates the Manhattan distance of tiles from their required positions'''
    sum = 0

    location = [(-1, -1)] * 9

    for i in range(3):      # hash the locations of tile in destination state
        for j in range(3):
            location[int(dest[i][j])] = (i, j)
        
    for i in range(3):
        for j in range(3):

            if cur[i][j] == '0' and isTile == False:
                continue

            num = int(cur[i][j])
            sum += abs(i-location[num][0]) + abs(j-location[num][1])    # use the computed hashmap to find Manhattan distance

    return sum                    



def h3(cur, dest, isTile):
    '''This function implements the heuristic h1*h2'''
    return h1(cur, dest, isTile) * h2(cur, dest, isTile)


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



####################################################################################################


## Printer functions ahead

def print_aux(fi, a):
    '''This function helps in pretty-printing the solution'''
    for i in range(3):
        for j in range(3):
            c = a[i*3+j]
            if c == '0':
                print('B  ', end='', sep='', file=fi)
            else:
                print('T', c, ' ', end='', sep='', file=fi)
        print(file=fi)  # change line for next row
   
    print(file=fi)
    return


#######################################################################################


## Probability-relaed functions ahead

def prob_expo(e, t):
    '''This function returns value for considering exponential probability'''
    e = float(e)
    t = float(t)
    return math.exp(-e/t)


def prob_normal(e, t):
    '''This function returns value for considering standard normal probability'''
    e = float(e)
    t = float(t)

    return (1/(math.sqrt(2*math.pi))) * math.exp(-math.pow(e/t, 2)/2)


#################################################################################################

## Cooling functions ahead

epsilon = 1e-3

def linear(t):
    t = float(t)
    t -= 0.1

    if t <= epsilon:
        return 0

    return t

def exponential(t):
    t = float(t)
    t -= t/2

    if t <= epsilon:
        return 0

    return t

############################################################################################

## The MAIN search function ahead

def simulated_annealing(src, dest, temp, heu, dir, prob, cool, isTile):
    '''This function solves the 8-puzzle problem using simulated annealing'''

    chain = list()  # to store the path to the solution, if found
    dead = set()    # to store the set of explored states

    tmp = flatten(src)

    chain.append(tmp)

    if src == dest:     # if source and destination are same
        return chain, len(dead)

    cur = copy.deepcopy(src)
    dead.add(tmp)

    # Start the process
    while temp > 0:

        if cur == dest:     # Goal reached
            return chain, len(dead)
        
        # Locate the blank
        x, y = -1, -1
        for i in range(3):
            for j in range(3):
                if cur[i][j] == '0':
                    x, y = i, j
                    break

        
        # Generate all the neighbours according to the given neighbourhood-generating function
        for i in range(4):
            dx = x + dir[i][0]
            dy = y + dir[i][1]

            if dx < 0 or dy < 0 or dx > 2 or dy > 2:
                continue
            
            # energy of the current state
            e_cur = -heu(cur, dest, isTile)
            
            cur[x][y], cur[dx][dy] = cur[dx][dy], cur[x][y]
            # energy of the neighbour
            e_next = -heu(cur, dest, isTile)
            
            diff = e_next - e_cur   # energy difference

            tmp = flatten(cur)
            if tmp not in dead:
                dead.add(tmp)

            if diff > 0:   # move to the better neighbour
                chain.append(flatten(cur))
                pass

            else:
                p = prob(1, temp)    # find the probability
                a = random.random()

                if a <= p:  # accept this neighbour
                    chain.append(flatten(cur))
                    pass
                else:       # don't accept this neighbour
                    cur[x][y], cur[dx][dy] = cur[dx][dy], cur[x][y]

            break


        # Apply the cooling function
        temp = cool(temp)

    return chain, len(dead)