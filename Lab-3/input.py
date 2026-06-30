import random
import re


stop_words = ('', 'a', 'the', 'an', 'of', 'to', 'for', 'off', 'at')


def clean(data):

    # Split the lines
    data = data.split('\n')

    # Split each line around whitespaces, commas, dots, questions marks, exclamation marks

    for i in range(len(data)):
        data[i] = re.split(r'\.+|\s|,+|\?|!', data[i])

    # Process each line
    i = 0
    while i < len(data):

        category = data[i][0]   # spam or ham

        if category != 'spam' and category != 'ham':    # illegal line
            data.remove(data[i])
            continue
        
        # Process each word on the line
        j = 1
        while j < len(data[i]):
            
            # Convert to lowercase -> increases the accuracy
            data[i][j] = data[i][j].lower()   

            # Remove leading and trailing whitespaces
            data[i][j] = data[i][j].strip()

            # Remove trailing and leading .,?! -> increases the accuracy
            data[i][j] = data[i][j].strip('!.,')
            
            # remove stop words
            if data[i][j] in stop_words:
                data[i].remove(data[i][j])
                continue

            j += 1


        if len(data[i:]) == 0:   # remove this empty line
            data.remove(data[i])
            continue    
   

        i += 1


    # Randomly shuffle the data set
    random.shuffle(data)

    return data


