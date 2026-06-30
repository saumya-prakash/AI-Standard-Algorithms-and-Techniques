import re
from copy import deepcopy
from vocab import pos_tag
from utils import label_to_index

def read_file(filename):
    '''This fucntion the reads the given file with latin-1 encoding'''
    with open(filename, 'r', encoding='latin-1') as fi:
        data = fi.read()
    
    return data


def clean_data(data):
    '''This function cleans the given data'''
    data = data.splitlines()
    
    # Process each line
    for i in range(len(data)):
        
        # Split the line
        data[i] = re.split(r'\s|:|\?|,|`|\'', data[i])
        
        # Remove the fine-grain label
        data[i] = data[i][:1] + data[i][2:]

        # Remove the blanks
        j = 0
        while j < len(data[i]):
            word = data[i][j]
            if word == '':
                data[i].remove(word)
            else:
                j += 1

        # Covnert to lower-case
        j = 1
        while j < len(data[i]):
            data[i][j] = data[i][j].lower()
            j += 1


    return data




def transform(data_temp, grams, n, speech_tags):
    '''[label, length, probability_1, probability_2]'''

    data = deepcopy(data_temp)

    total1 = 0
    for key in grams:
        total1 += grams[key]
    
    total2 = 0
    for key in speech_tags:
        total2 += speech_tags[key]

    for i in range(len(data)):
        
        label = label_to_index(data[i][0])
        text = data[i][1:]

        # Calculate the length of the question
        length = len(text)

        # Calculate the probability for lexical feature
        prob1 = 1
        for j in range(len(text)-n+1):
            tmp = '~'.join(text[j:j+n])

            if tmp in grams:
                prob1 *= grams[tmp]/total1
            
        # Calculate the probability for syntactic feature
        prob2 = 1
        for _, tag in pos_tag(text):
            if tag in speech_tags:
                prob2 *= speech_tags[tag]/total2
        

        data[i] = [label, length, prob1, prob2]
    

    return data