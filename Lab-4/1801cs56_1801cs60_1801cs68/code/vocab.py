import heapq
from nltk import pos_tag

def get_n_grams(data, n, limit):
    '''This function returns top 'limit' n-grams extracted from each line of data. The frequencies of occurrence
    are also returned'''
    res = dict()

    for line in data:
        i = 1
        while i < len(line) - (n-1):
            
            gram = '~'.join(line[i:i+n])    # '~' used as joiner becausse it is not present in the dataset
            
            if gram in res:
                res[gram] += 1
            else:
                res[gram] = 1
            
            i += 1


    # Select the top 500 n-grams
    all = list()
    heapq.heapify(all)

    for key in res:
        heapq.heappush(all, (res[key], key))
    
    while len(all) > limit:
        heapq.heappop(all)
    
    res = dict()
    for a in all:
        res[a[1]] = a[0]
    
    return res



def get_speech_tags(data):
    '''This function returns top 500 speech tags'''
    res = dict()

    for line in data:
        for tag in pos_tag(line[1:]):
            if tag[1] in res:
                res[tag[1]] += 1
            else:
                res[tag[1]] = 1

    
    all = list()
    heapq.heapify(all)

    for key in res:
        heapq.heappush(all, (res[key], key))

    while len(all) > 500:
        heapq.heappop(all)
    
    res = dict()

    for a in all:
        res[a[1]] = a[0]

    return res