def train_multivariate(data):
    '''This function trains a multivariate naive Bayes classifier and returns P(c1), P(c2),
    P(x|c1) and P(x|c2) for each word 'x' and smoothing values '''

    # variables to store count of samples in each class
    count_c1 = 0
    count_c2 = 0

    # hashmaps to indicate occurences of a word in a sample
    fq1 = dict()
    fq2 = dict()


    for line in data:       # analyse each sample
        category = line[0]

        fq = dict()

        if category == 'ham':   # if this sample is of ham category
            fq = fq1
            count_c1 += 1
        
        else:                   # if this sample is of spam category
            fq = fq2
            count_c2 += 1

        # Collect all the words in this sample
        tmp = set()
        for j in range(1, len(line)):
            word = line[j]
            tmp.add(word)

        # mark occurrence of the words that were found in this sample
        for word in tmp:
            if word in fq:
                fq[word] += 1
            else:
                fq[word] = 1        


    prob_c1 = count_c1/len(data)
    prob_c2 = count_c2/len(data)

    # Calculate conditional probabilities for class ham
    for key in fq1:
        fq1[key] = (fq1[key]+1)/(count_c1+2)

    # Calculate conditional probabilites for class spam 
    for key in fq2:
        fq2[key] = (fq2[key]+1)/(count_c2+2)

    cond_c1 = fq1
    cond_c2 = fq2

    smoth1 = 1/(count_c1+2)     # add-one smoothing
    smoth2 = 1/(count_c2+2)     # add-one smoothing


    return prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2
            

