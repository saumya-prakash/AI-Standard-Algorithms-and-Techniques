from measures import create_test_function, entropy_best_split, entropy_node, gini_node, gini_best_split, misclassification_best_split, misclassification_node

class Node:
    def __init__(self):
        
        self.isLeaf = False     # if the node is a leaf node
        self.children = []      # will contain pairs of (test_function, nextPointer); use function closures for test_functions
        self.label = -1         # only meaningful when isLeaf == True
        return

        # test_function() - takes attribute index and splitting value


def build_tree(data, impurity_measure):
    '''This function takes a labelled data and returns the built decision tree. It follows depth-first,
    recursive strategy.'''

    node_impurity = None
    split_gain = None

    if impurity_measure == 'gini':
        node_impurity = gini_node
        split_gain = gini_best_split
    
    elif impurity_measure == 'entropy':
        node_impurity = entropy_node
        split_gain = entropy_best_split

    elif impurity_measure == 'misclassification':
        node_impurity = misclassification_node
        split_gain = misclassification_best_split


    # A very basic but useful operation
    count_class = [0]*6
    for row in data:
        count_class[row[0]] += 1

    ind = -1
    cur = -1
    for i in range(len(count_class)):
        if count_class[i] > cur:
            cur = count_class[i]
            ind = i


    head = Node()

    # Check if termination condition(s) has(have) been reached
    
    ## check if all the records belong to the same class
    for i in range(len(data)-1):
        if data[i][0] != data[i+1][0]:
            break
    
    else:
        head.isLeaf = True
        head.label = data[0][0]
        return head


    ## check if attributes of all the records are the same
    for i in range(len(data)-1):
        if data[i][1:] != data[i+1][1:]:
            break
    
    else:
        # choose the label that occurs most of the times
        head.isLeaf = True
        head.label = ind
        return head



    # Otherwise, do the splitting based on some attribute using the provided impurity_measure

    ## try all the 3 attributes one by one
    ## if splitting doesn't improve the situation, then simply return

    parent_val = node_impurity(data)
    k1, split1 = split_gain(data, 1)
    k2, split2 = split_gain(data, 2)
    k3, split3 = split_gain(data, 3)

    if parent_val <= split1 and parent_val <= split1 and parent_val <= split3:
        # no point in splitting further
        head.isLeaf = True
        head.label = ind
        return head

    split = split1
    k = k1
    fea = 1

    if split2 < split:
        split = split2
        k = k2
        fea = 2
    
    if split3 < split:
        split = split3
        k = k3
        fea = 3

    # split this node based on pivot k
    left_data = []
    right_data = []

    for row in data:
        val = row[fea]
        if val <= k:
            left_data.append(row)
        else:
            right_data.append(row)

    del data

    # print(len(left_data), len(right_data))

    # Check if one of the nodes did not get any records!
    if len(left_data) == 0:
        head.isLeaf = True
        head.label = ind
        return head

    elif len(right_data) == 0:
        head.isLeaf = True
        head.label = ind
        return head
    

    left_node = [create_test_function(fea, k, True), build_tree(left_data, impurity_measure)]
    right_node = [create_test_function(fea, k, False), build_tree(right_data, impurity_measure)]

    head.children.append(left_node)
    head.children.append(right_node)

    return head


