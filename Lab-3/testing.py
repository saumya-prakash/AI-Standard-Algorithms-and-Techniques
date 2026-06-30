from math import log    # log() is used to avoid underflows

def test(data, prob_c1, prob_c2, cond_c1, cond_c2, smoth1, smoth2):
    '''This function tests the model on the given testing data'''

    prediction = [] # to store the predictions made by the model

    for line in data:
        sentence = line[1:]

        # Calculate the probaiblity that it belongs to class 'ham'
        p1 = log(prob_c1)

        for word in sentence:
            if word in cond_c1:
                p1 += log(cond_c1[word])
            else:
                p1 += log(smoth1) # smoothing value added


        # Calculate the probability that it belongs to class 'spam'
        p2 = log(prob_c2)

        for word in sentence:
            if word in cond_c2:
                p2 += log(cond_c2[word])
            else:
                p2 += log(smoth2) # smoothing value added


        # Decide based on maximum probability
        if p1 > p2:
            prediction.append('ham')
        else:
            prediction.append('spam')


    return prediction




def get_accuracy(prediction, data):
    '''This function returns the accuracy of model by comparinf the predictions and the actual results'''
    
    correct = 0     # to store count of correct predictions

    for i in range(len(prediction)):
        if prediction[i] == data[i][0]:
            correct += 1

    return correct/len(data)    # return the accuracy as a decimal value