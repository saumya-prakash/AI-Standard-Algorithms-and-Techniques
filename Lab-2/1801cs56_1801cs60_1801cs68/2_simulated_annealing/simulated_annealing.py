from utils import *

# Get the file comtiang the start state and the goal state
filename = input("Enter filename containing the start state and the goal state: ")

src, dest = readInput(filename)

src = normalize(src)
dest = normalize(dest)

# Get the intial starting temperature
temp = int(input("Enter the starting temperature (must be greater than 0): "))

# Get the heuristic
print('Consider the following heuristic functions - ')
print('\t1. h1(n) = number of displaced tiles')
print('\t2. h2(n) = total Manhattan distance')
print('\t3. h3(n) = h1(n)*h2(n)')

heu_option = int(input('Choose one option (1 or 2 or 3): '))

heu = None
if heu_option == 1:
    heu = h1
elif heu_option == 2:
    heu = h2
else:
    heu = h3


# Get the neighbourhood generating function
print('Consider the following neighbourhood-generating functions - ')
print('\t1. In order UP, RIGHT, DOWN, LEFT')
print('\t2. In order UP, LEFT, DOWN, RIGHT')

nei_generate_option = int(input('Select one option (1 or 2): '))

dir = list()
if nei_generate_option == 1:
    dir = [[-1, 0], [0, 1], [1, 0], [0, -1]]
else:
    dir = [[-1, 0], [0, -1], [1, 0], [0, 1]]



# Get the probability function
print('Consider the following probability functions - ')
print('\t1. Negative exponential')
print('\t2. Standard normal distribution')

prob_option = int(input('Select one option (1 or 2 or 3): '))


prob = None
if prob_option == 1:
    prob = prob_expo
else:
    prob = prob_normal


# Get the cooling function
print('Consider the following cooling functions - ')
print('\t1. linear cooling')
print('\t2. exponential cooling')

cooling_option = int(input('Select one option (1 or 2): '))

cool = None
if cooling_option == 1:
    cool = linear
else:
    cool = exponential


# Ask if blank tile is considered as another tile
isTile = int(input('Is blank tile considered as another tile? (0/1): '))
isTile = bool(isTile)


# Solve the puzzle and note the time taken
start = time.time()
chain, cnt = simulated_annealing(src, dest, temp, heu, dir, prob, cool, isTile)
end = time.time()



# Print the results
with open('output.txt', 'w') as fi:

    tmp = chain[len(chain)-1]

    if tmp != flatten(dest):
        print('Solution not found', file=fi)
        print('Found a local maxima!', file=fi)
        print_aux(fi, tmp)   

    else:
        print('Solution found!', file=fi)


    print('Heuristic chosen = ', file=fi, end='')
    if heu_option == 1:
        print('Number of displaced tiles', file=fi)
        print('The chosen heuristic is admissible\n', file=fi)

    elif heu_option == 2:
        print('Total Manhattan distance', file=fi)
        print('The chosen heurisitc is admissible\n', file=fi)
    
    else:
        print('h1(n) * h2(n)', file=fi)
        print('The chosen heuristic is not admissible\n', file=fi)
    

    print('Temperature chosen =', temp, file=fi)

    print('Cooling function chosen = ', file=fi, end='')
    if cooling_option == 1:
        print('Linear cooling', file=fi)
    else:
        print('Exponential cooling', file=fi)

    print('Start state: ', file=fi)
    print_aux(fi, flatten(src))

    print(file=fi)

    print('Goal state: ', file=fi)
    print_aux(fi, flatten(dest))

    if tmp == flatten(dest):
        print('(Sub) Optimal path to success: ', file=fi)
        for a in chain:
            print_aux(fi, a)


    print('Total number of states explored =', cnt, file=fi)

    print('Time amount of time taken =', '%.6f'%(end-start), 'seconds', file=fi)

