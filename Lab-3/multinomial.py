def train_multinomial(data):
    '''This function trains a multinomial naive Bayes classifier and returns P(c1), P(c2),
    P(w|c1) and P(w|c2) for each word 'w' and smoothing values '''

    # To store the set of all words
    vocab = set()

    # variables to store count of samples in each class
    count_c1 = 0
    count_c2 = 0

    # variables to store count of total number of words in each class
    total_1 = 0
    total_2 = 0

    # hashmaps to store frequency count of each word in each class
    fq1 = dict()
    fq2 = dict()

    for line in data:       # analyse each sample
        category = line[0]

        fq = dict()

        if category == 'ham':   # if this sample is of ham category
            count_c1 += 1
            total_1 += len(line) - 1
            fq = fq1

        else:                   # if this sample is of spam category
            count_c2 += 1
            total_2 += len(line) - 1
            fq = fq2
        

        for j in range(1, len(line)):
            word = line[j]

            # add this word to the vocabulary
            vocab.add(word)

            # increment the frequency of the word
            if word in fq:      
                fq[word] += 1
            else:
                fq[word] = 1

    
    prob_c1 = count_c1/len(data)
    prob_c2 = count_c2/len(data)

    vocab_size = len(vocab)

    # Calculate conditional probabilities for class ham
    for key in fq1:
        fq1[key] = (fq1[key]+1)/(total_1+vocab_size)

    # Calculate conditional probabilites for class spam
    for key in fq2:
        fq2[key] = (fq2[key]+1)/(total_2+vocab_size)  

    cond_c1 = fq1
    cond_c2 = fq2

    smoth1 = 1/(total_1+vocab_size)     # add-one smoothing
    smoth2 = 1/(total_2+vocab_size)     # add-one smoothing

    return prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2
