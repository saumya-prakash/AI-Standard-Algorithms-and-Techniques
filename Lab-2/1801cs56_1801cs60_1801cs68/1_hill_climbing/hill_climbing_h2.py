from utils import *

filename = input("Enter filename: ")    # take the filename as input

src, dest = readInput(filename)

src = normalize(src)
dest = normalize(dest)

start = time.time()

# solve with h1 as heuristic
last_state, hash, cnt = hill_climbing(src, dest, h2)

end = time.time()

print_results(src, dest, hash, cnt, start, end, last_state)