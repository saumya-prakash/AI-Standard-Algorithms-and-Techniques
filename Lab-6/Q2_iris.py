# import the required libraries

import pandas as pd
import numpy as np
import random

from keras.models import Sequential
from keras.layers import Dense

# load the dataset

dataset = pd.read_csv('IRIS/iris.data', delimiter=',', header=None)
print('[+] Data loaded')

labels = dict()
n = 0
for a in dataset[4]:
    if a not in labels:
        labels[a] = n
        n += 1


# Separate the data on the basis of label

data = list()
for i in range(n):
    data.append(list())

for row in dataset.itertuples():
    
    _, fea1, fea2, fea3, fea4, label = row
    
    fea1 = float(fea1)
    fea2 = float(fea2)
    fea3 = float(fea3)
    fea4 = float(fea4)
    
    ind = labels[label]
    
    # Create one-hot encoding
    tmp = []
    for j in range(n):
        tmp.append(0)
    tmp[ind] = 1
    
    data[ind].append([fea1, fea2, fea3, fea4, tmp])


# Create training data and testing data
X_train = []
Y_train = []

X_test = []
Y_test = []

for i in range(n):
    
    # 80% in train and 20% in test
    random.shuffle(data[i])
    
    m = int(len(data[i]) * 0.8)
    
    for j in range(m+1):
        X_train.append(data[i][j][0:4])
        Y_train.append(data[i][j][4])
        
    for j in range(m+1, len(data[i])):
        X_test.append(data[i][j][0:4])
        Y_test.append(data[i][j][4])
        
        
# Shuffle the training samples
tmp = list(zip(X_train, Y_train))
random.shuffle(tmp)
X_train, Y_train = zip(*tmp)

print('[+] Training set and test set created')        




# Define the model

model = Sequential()

# input layer
model.add(Dense(units=5, input_dim=4, activation='relu'))

# hidden layer
model.add(Dense(units=20, activation='relu'))

# output layer
model.add(Dense(units=n, activation='softmax'))

# Compile the model
model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

model.fit(X_train, Y_train, epochs=30, batch_size=10)

actual = np.argmax(Y_test, axis=-1)
pred = np.argmax(model.predict(X_test), axis=-1)

# Calculate accuracy
cnt = 0
for i in range(len(pred)):
    if actual[i] == pred[i]:
        cnt += 1

print('Accuracy =', '%.2f' %(cnt/len(pred)*100))

# Calculate precision for each class
print('Precision:')
precision = []
for i in range(n):
    # for class-i
    cnt = 0
    total = 0
    
    for j in range(len(pred)):
        if pred[j] == i:
            total += 1
            
            if actual[j] == i:
                cnt += 1
    
    res = 1.0
    if total != 0:
        res = cnt/total*100

    precision.append(res)
    print('\tPrecision for class-',i, ' = ', '%.2f' %(res), sep='')
    

# Calculate recall for each class
print('Recall:')
recall = []
for i in range(n):
    # for class-i
    cnt = 0
    total = 0
    
    for j in range(len(pred)):
        if actual[j] == i:
            total += 1
            
            if pred[j] == i:
                cnt += 1
    
    res = 1.0
    if total != 0:
        res = cnt/total*100

    recall.append(res)
    print('\tRecall for class-',i, ' = ', '%.2f' %(res), sep='')

    
# Calculate F-score for each class
print('F-score:')
for i in range(n):
    # for class-i
    
    print('\tF-score for class-',i, ' = ', '%.2f' %((2*precision[i]*recall[i])/(precision[i]+recall[i])), sep='')




#######################################################################################################

# Plot accuracy v/s number of neurons in the hidden layer
print()
print('Training different models to gather data for Accuracy v/s Number of neurons')
print()

acc = []    # to store the accuracies
num = []    # to store the number of nodes

m = 0    # number of neurons in the hidden layer
while m <= 100:       

    # Define the model
    model = Sequential()

    # input layer
    model.add(Dense(units=5, input_dim=4, activation='relu'))

    # hidden layer
    model.add(Dense(units=m, activation='relu'))

    # output layer
    model.add(Dense(units=n, activation='softmax'))

    # Compile the model
    model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

    model.fit(X_train, Y_train, epochs=50, batch_size=10, verbose=0)

    res = model.evaluate(X_test, Y_test)
    
    print('Number of nodes =', m, '\tAccuracy =', res[1]*100)
    
    num.append(m)
    acc.append(res[1]*100)
    
    m += 1


# Plot the graph

import matplotlib.pyplot as plt

plt.xlabel('Number of neurons in the hidden layer')
plt.ylabel('Accuracy of the model')

plt.plot(num, acc)
plt.show()

