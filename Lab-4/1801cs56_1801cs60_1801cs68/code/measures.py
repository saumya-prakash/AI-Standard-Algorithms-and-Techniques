from math import log2
import numpy



def get_candidates(data, ind):

    candidates = []

    if ind == 1:    # length is a continous attribute, have to find the best split
        for i in range(1, 31):
            candidates.append(i)
    
    else:  # on the basis of lexical or syntactic features
        candidates = [0, 1]
        a = 1
        for i in range(30):
            a /= 10
            candidates.append(a)

    


    return candidates



def get_count_matrix(data, candidates, ind):
    
    m = len(candidates) # number of columns
    
    count_matrix = numpy.zeros(shape=(6, m, 2), dtype=int)

    for row in data:
        label = row[0]
        val = row[ind]

        # update only label's row
        for i in range(len(count_matrix[label])):
            
            if val <= candidates[i]:
                count_matrix[label][i][0] += 1
            
            else:
                count_matrix[label][i][1] += 1
    
    return count_matrix



def gini_node(data):
    '''This function returns GINI index of a node'''
    count_class = [0, 0, 0, 0, 0, 0]
    for row in data:
        count_class[row[0]] += 1
    
    sum = 0
    for c in count_class:
        p = c/len(data)
        sum += p**2
    
    return 1-sum



def gini_best_split(data, ind):

    candidates = get_candidates(data, ind)    

    count_matrix = get_count_matrix(data, candidates, ind)

    # Find the best GINI_split
    k = 0
    cur = 10

    for i in range(len(candidates)):
        # Calculate GINI_split considering candidate[i] as the pivot

        # calculate gini of the left node
        total_left = 0
        for j in range(6):
            total_left += count_matrix[j][i][0]
        
        gini_left = 1

        for j in range(6):
            p = count_matrix[j][i][0]/total_left
            gini_left -= p**2
        

        # calculate gini of the right node
        total_right = 0
        for j in range(6):
            total_right += count_matrix[j][i][1]

        gini_right = 1

        for j in range(6):
            p = count_matrix[j][i][1]/total_right
            gini_right -= p**2

        # combine them to get gini_split
        total = total_left + total_right

        gini_split = ((total_left/total) * gini_left) + ((total_right/total) * gini_right)

        if gini_split < cur:
            cur = gini_split
            k = candidates[i]

        
    return (k, cur)




def entropy_node(data):
    '''This function calculates entropy of a node'''
    count_class = [0, 0, 0, 0, 0, 0]
    for row in data:
        count_class[row[0]] += 1
    
    sum = 0
    for c in count_class:
        if c == 0:
            continue

        p = c/len(data)
        sum -= p * log2(p)
    
    return sum



def entropy_best_split(data, ind):

    candidates = get_candidates(data, ind)
    count_matrix = get_count_matrix(data, candidates, ind)

    # Find the best entropy split
    k = 0
    cur = -1    
    
    for i in range(len(candidates)):
        # Calculate gain split considering candidate[i] as the pivot

        # calculate entropy of left node
        total_left = 0
        for j in range(6):
            total_left += count_matrix[j][i][0]

        entropy_left = 0


        for j in range(6):
            if count_matrix[j][i][0] == 0:
                continue

            p = count_matrix[j][i][0]/total_left
            entropy_left -= p * log2(p)
        
        
        # calculate entropy of right node
        total_right = 0
        for j in range(6):
            total_right += count_matrix[j][i][1]
        
        entropy_right = 0
        for j in range(6):
            if count_matrix[j][i][1] == 0:
                continue

            p = count_matrix[j][i][1]/total_right
            entropy_right -= p * log2(p)


        # combine entropies of left and right nodes
        total = total_left + total_right
        entropy_split = ((total_left/total) * entropy_left) + ((total_right/total) * entropy_right)

        
        if cur == -1:
            cur = entropy_split
            k = candidates[i]
        
        elif entropy_split < cur:
            cur = entropy_split
            k = candidates[i]


    return (k, cur)




def misclassification_node(data):
    '''This function calculates miscalculation error of a node'''
    count_class = [0, 0, 0, 0, 0, 0]
    for row in data:
        count_class[row[0]] += 1

    return 1-(max(count_class)/len(data))



def misclassification_best_split(data, ind):
    candidates = get_candidates(data, ind)
    count_matrix = get_count_matrix(data, candidates, ind)

    # Find the best miscalculation split
    k = 0
    cur = 10

    for i in range(len(candidates)):
        # find the miscalculation split using candidate[i] as the pivot

        # calculate miscalcultion error of the left node
        total_left = 0
        c = 0
        for j in range(6):
            total_left += count_matrix[j][i][0]
            c = max(c, count_matrix[j][i][0])

        miscalculation_left = 1 - (c/total_left)

        # calculate miscalculation error of the right node
        total_right = 0
        c = 0
        for j in range(6):
            total_right += count_matrix[j][i][1]
            c = max(c, count_matrix[j][i][1])

        miscalculation_right = 1 - (c/total_right)


        # calcuate miscalculation of the split
        total = total_left + total_right
        miscalculation_split = ((total_left/total) * miscalculation_left) + ((total_right/total) * miscalculation_right)

        if miscalculation_split < cur:
            cur = miscalculation_split
            k = candidates[i]


    return (k, cur)




def create_test_function(ind, k, res):
    '''This function creates a function closure that can be used to test conditions at the nodes'''
    def test_function(row):
        return (row[ind] <= k) == res
    
    return test_function