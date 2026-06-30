from utils import *


filename = input("Enter the filename: ")

src, dest = readInput(filename)

src = normalize(src)
dest = normalize(dest)

start = time.time()
# Solve the puzzle and get the result
hash, cnt = solve_bfs(src, dest, h2)
end = time.time()

print_results(src, dest, hash, cnt, start, end)

exit(0)

