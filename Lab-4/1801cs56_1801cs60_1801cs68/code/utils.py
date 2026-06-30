
# The 6 classes
labels = ['ABBR', 'DESC', 'ENTY', 'HUM', 'LOC', 'NUM']

def index_to_label(i):
    return labels[i]

def label_to_index(s):
    return labels.index(s)


if __name__ == '__main__':
    pass