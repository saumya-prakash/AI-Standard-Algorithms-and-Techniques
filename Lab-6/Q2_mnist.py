import numpy as np

from keras.models import Sequential
from keras.layers import Dense
from keras.utils import to_categorical
from keras.datasets.mnist import load_data

# dataset is ((X_train, Y_train), (X_test, Y_test))
(X_train, Y_train), (X_test, Y_test) = load_data()
print('[+] Data loaded succesfully')


# Normalize the pixel values
X_train = X_train / 255
X_test = X_test /255

# Flatten the 2D image into 1D array
X_train = np.reshape(X_train, newshape=(len(X_train), 28*28))
X_test = np.reshape(X_test, newshape=(len(X_test), 28*28))

# Create one-hot encoding
Y_train = to_categorical(Y_train)
Y_test = to_categorical(Y_test)

print('[+] Training and testing sets created')


# Define the model
def create_model(m):

    model = Sequential()

    model.add(Dense(units=28, input_dim=28*28, activation='relu'))
    model.add(Dense(units=m, activation='relu'))
    model.add(Dense(units=10, activation='softmax'))

    model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
    
    return model


# Train the model
model = create_model(100)
model.fit(X_train, Y_train, epochs=30, batch_size=32)

actual = np.argmax(Y_test, axis=-1)
pred = np.argmax(model.predict(X_test), axis=-1)

# Calculate accuracy
cnt = 0
for i in range(len(pred)):
    if actual[i] == pred[i]:
        cnt += 1

print('Accuracy =', '%.2f' %(cnt/len(pred)*100))

n = 10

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
    
    precision.append(cnt/total*100)
    print('\tPrecision for class-',i, ' = ', '%.2f' %(cnt/total*100), sep='')
    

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
    
    recall.append(cnt/total*100)
    print('\tRecall for class-',i, ' = ', '%.2f' %(cnt/total*100), sep='')

    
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

    model = create_model(m)

    model.fit(X_train, Y_train, epochs=30, batch_size=32, verbose=0)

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


