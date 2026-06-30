import heapq
import time
import copy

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

    # Remove empty lines
    for i in range(len(data)-1):
        if len(data[i]) == 0:
            data = data[:i] + data[i+1:]


    # Extract initial state and final state
    src = data[0:3]
    dest = data[3:6]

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
######################################### heuristic functions start ################################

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

################################# heuristic functions end ##########################################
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




######################################################################################################
################################ printer functions start #############################################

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


def print_results(src, dest, hash, cnt, start, end):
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
        print('No solution found!')

        print('Start state: ')
        print_aux(flatten(src))

        print('Goal Sate: ')
        print_aux(flatten(dest))
        
        print('Total number of states explored before termination =', cnt)

    return


################################## printer functions end #######################################
#################################################################################################





def solve_bfs(src, dest, heu):
    '''This function solves the 8-puzzle problem using best-first search and number of misplaced tiles
    heuristic'''

    hash = dict()   # a hashmap to store g(n) and predecessors for constructing paths
    
    pq = list()     # a priority queue to store the frontier
    heapq.heapify(pq)

    cnt = 0 # to store total number of states explored

    tmp = flatten(src)

    hash[tmp] = ('', 0) # first component is the predecessor, second component is the distance from the source state
    heapq.heappush(pq, (heu(src, dest), tmp))

    if src == dest:
        return hash, cnt


    while len(pq) > 0:  # Run until destination reached or all states explored
        
        # Pop a state from the priority queue
        a = heapq.heappop(pq)
        cur = a[1]  # current state
        
        cnt += 1

        t1, t2 = hash[cur]

        state = expand(cur)

        # Locate the '0' (blank)
        x , y = -1, -1
        
        for i in range(3):
            for j in range(3):
                if state[i][j] == '0':
                    x = i
                    y = j 

        # Shift the blank in all 4 directions, if possible
        ax = (1, -1, 0, 0)
        ay = (0, 0, 1, -1)

        for i in range(4):
            nx = x + ax[i]
            ny = y + ay[i]

            if nx < 0 or ny < 0 or nx > 2 or ny > 2:
                # invalid shift of blank
                continue
            
            # Swap blank with a cell to generate a new state
            state[x][y], state[nx][ny] = state[nx][ny], state[x][y]

            tmp = flatten(state)

            if tmp not in hash: # a new state found that was not seen before; add to the priority queue
                
                hash[tmp] = (cur, 1+t2)
                heapq.heappush(pq, (heu(state, dest), tmp))

                if state == dest:   # destination reached, return
                    return hash, cnt

            state[x][y], state[nx][ny] = state[nx][ny], state[x][y]

    # end of while() loop
    
    return hash, cnt





def solve_a_star(src, dest, heu):
    '''This function solves the 8-puzzle problem using A* search'''

    hash = dict()   # a hashmap to store distance and predecessors for constructing paths later
    dead = set()    # to store the dead states
    pq = list()     # a priority queue to store the frontier
    heapq.heapify(pq)

    cnt = 0 # to store the count of states explored

    tmp = flatten(src)

    hash[tmp] = ('', 0) # first component is the predecessor, second compoment is the distance from the source state
    heapq.heappush(pq, (0+heu(src, dest), tmp))

    
    if src == dest:
        return hash, cnt

    while len(pq) > 0:  # Run until destination reached or all states explored
        
        # Pop a state from the priority queue
        a = heapq.heappop(pq)
        cur = a[1]  # current state

        # If this state has already been explored, then skip
        if cur in dead:
            continue
        
        cnt += 1

        # Add this state to the list of already-explored states
        dead.add(cur)
        t1, t2 = hash[cur]

        state = expand(cur)

        if state == dest:   # destination reached, return
            return hash, cnt

        # Locate the '0' (blank)
        x , y = -1, -1
        
        for i in range(3):
            for j in range(3):
                if state[i][j] == '0':
                    x = i
                    y = j 

        # Shift the blank in all 4 directions if possible
        ax = (1, -1, 0, 0)
        ay = (0, 0, 1, -1)

        for i in range(4):
            nx = x + ax[i]
            ny = y + ay[i]

            if nx < 0 or ny < 0 or nx > 2 or ny > 2:
                # invalid shift of the blank
                continue
            
            # Swap the blank and the T-cell to generate a new state
            state[x][y], state[nx][ny] = state[nx][ny], state[x][y]

            tmp = flatten(state)

            if tmp in dead: # The generated state has already been explored
                pass
            
            elif tmp not in hash:   # The generated state is being seen for the first time
                hash[tmp] = (cur, 1+t2)
                heapq.heappush(pq, (1+t2+heu(state, dest), tmp))

            else:
                q1, q2 = hash[tmp]

                if q2 > 1+t2:   # The generated state was seen before, but has not been explored and this is a shorter path
                                # to it from the source state
                    hash[tmp] = (cur, 1+t2)
                    heapq.heappush(pq, (1+t2+heu(state, dest), tmp))


            state[x][y], state[nx][ny] = state[nx][ny], state[x][y]

    # end of while() loop

    return hash, cnt




