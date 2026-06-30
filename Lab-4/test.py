def predict(head, row):
    '''This function predicts the class of 'row' using the decision tree 'head'
    '''
    if head.isLeaf == True:
        return head.label
    
    for ch in head.children:
        if ch[0](row) == True:
            return predict(ch[1], row)
