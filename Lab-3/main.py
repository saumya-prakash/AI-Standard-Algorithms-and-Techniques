from input import *
from multinomial import *
from multivariate import *
from testing import *
import numpy as np


# Read the data set
filename = 'SMSSpamCollection'
with open(filename, 'r') as fi:
    data = fi.read()


# Clean the data
data = clean(data)

print('Data read successfully -', len(data), 'messages found')
print()

print('Starting 5-fold cross validation...')

# Divide the data set into 5 equal chunks
size = int(len(data)/5)
chunk = [[], [], [], [], []]
chunk[0] = data[:size]
chunk[1] = data[size:2*size]
chunk[2] = data[2*size:3*size]
chunk[3] = data[3*size:4*size]
chunk[4] = data[4*size:]


multinomial_accuracy = []
multivariate_acccuracy = []

for i in range(5):
    print('Iteration-', i+1, ':', sep='')

    testing_set = chunk[i]

    training_set = []
    for j in range(5):
        if i == j:
            continue
        
        training_set += chunk[j]
    
    print('\tSize of training set =', len(training_set))
    print('\tSize of testing set =', len(testing_set))
    
    # Train, test and get the accuracy of multinomial model
    prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2 = train_multinomial(training_set)

    prediction = test(testing_set, prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2)

    acc = get_accuracy(prediction, testing_set)

    print('\tAccuracy of the multinomial model =', acc)
    multinomial_accuracy.append(acc)


    # Train, test and get the accuracy of multivariate model
    prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2 = train_multivariate(training_set)

    prediction = test(testing_set, prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2)

    acc = get_accuracy(prediction, testing_set)

    print('\tAccuracy of the multivariate model =', acc)
    multivariate_acccuracy.append(acc)

    print()


# Print the mean accuracies of the models
print()
print('Mean acccuracy of multinomial model =', np.mean(multinomial_accuracy))
print('Mean acccuracy of multivariate model =', np.mean(multivariate_acccuracy))


