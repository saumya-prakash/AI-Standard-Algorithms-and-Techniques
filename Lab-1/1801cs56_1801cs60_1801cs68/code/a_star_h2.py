from utils import *

filename = input("Enter the filename: ")

src, dest = readInput(filename)

src = normalize(src)
dest = normalize(dest)

start = time.time()
# Solve the puzzle and get the results
hash, cnt = solve_a_star(src, dest, h2)
end = time.time()

print_results(src, dest, hash, cnt, start, end)


exit(0)