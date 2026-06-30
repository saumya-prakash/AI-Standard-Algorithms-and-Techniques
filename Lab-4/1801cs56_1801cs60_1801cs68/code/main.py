from operator import countOf

from numpy.core.numeric import correlate
from input import read_file, clean_data, transform
from vocab import get_n_grams, get_speech_tags
from tree import build_tree
from test import predict

import numpy

# Ignore warnings. This is a time-taking program. So, ignore any warnings that is not threatening the 
# execution of the program
import warnings
warnings.filterwarnings('ignore')

# The filenames
filename_train = 'train_5500.label'
filename_test = 'TREC_10.label'

# Read the files and clean the data
print('[-] Reading the data...')
train = read_file(filename_train)
test = read_file(filename_test)
print('[+] Done')

print('[-] Cleaning the data...')
train = clean_data(train)
test = clean_data(test)
print('[+] Done')


# Extract top 500 one-grams, two-grams, three-grams
print('[-] Extracting n-grams (n=1,2,3)...')
one_grams = get_n_grams(train, 1, 500)
two_grams = get_n_grams(train, 2, 300)
three_grams = get_n_grams(train, 3, 200)
print('[+] Done')

print('[-] Extracting part-of-speech tags...')
speech_tags = get_speech_tags(train)
print('[+] Done')



# Transform the training set -> [label, features...]
print('[-] Transforming the data...')
train_1 = transform(train, one_grams, 1, speech_tags)
train_2 = transform(train, two_grams, 2, speech_tags)
train_3 = transform(train, three_grams, 3, speech_tags)

# get the test set
test_1 = transform(test, one_grams, 1, speech_tags)
test_2 = transform(test, two_grams, 2, speech_tags)
test_3 = transform(test, three_grams, 3, speech_tags)
print('[+] Done')


del train

print()

res = []

i = 1
for alpha in [[train_1, test_1], [train_2, test_2], [train_3, test_3]]:
    print('Using', i, '- grams: ')

    train = alpha[0]
    test = alpha[1]

    for meth in ['gini', 'entropy', 'misclassification']:
        
        print('\tUsing', meth, 'as the impurity measure-')
        
        # BUILD THE DECISION TREE!
        head = build_tree(train, meth)

        # will be useful in getting precision, recall, F-score, etc.
        confusion_matrix = numpy.zeros(shape=(6, 6), dtype=int)

        for row in train:
            real =  row[0]
            apparent = predict(head, row)

            confusion_matrix[real][apparent] += 1

        total = numpy.sum(confusion_matrix)
        total_correct = numpy.trace(confusion_matrix)

        print('\t\tAccuracy =', total_correct/total)

        for j in range(6):
            print('\t\tFor class-', j+1, sep='')

            a = confusion_matrix[j][j]
            b = numpy.sum(confusion_matrix[:, j])
            precision = a/b
            print('\t\t\tPrecision =', precision)

            b = numpy.sum(confusion_matrix[j])
            recall = a/b
            print('\t\t\tRecall =', recall)

            f_score = (2*precision*recall)/(precision+recall)
            print('\t\t\tF-score =', f_score)

            print()

        tmp = []
        for row in test:
            if row[0] == predict(head, row):
                tmp.append(1)
            else:
                tmp.append(0)
        
        res.append(tmp)

        print()
    
    print()
    i += 1

print()

for i in range(3):
    print('For', i+1, '- grams: ')

    cnt = [0, 0, 0, 0, 0, 0]

    p = 3*i
    q = 3*i + 1
    r = 3*i + 2

    j = 0
    for a, b in [(p, q), (q, p), (q, r), (r, q), (r, p), (p, r)]:

        for k in range(len(res[0])):
            if res[a][k] == 0 and res[b][k] == 1:
                cnt[j] += 1

        j += 1

    print(cnt[0], 'records were incorrectly classified by GINI but correctly classified by entropy')
    print(cnt[1], 'records were incorrectly classified by entropy but correctly classified by GINI')
    print(cnt[2], 'records were incorrectly classified by entropy but correctly classified by misclassification')
    print(cnt[3], 'records were incorrectly classified by misclassification but correctly classified by entropy')
    print(cnt[4], 'records were incorrectly classified by misclassification but correctly classified by GINI')
    print(cnt[5], 'records were incorrectly classified by GINI but correctly classified by misclassification')

    print()

