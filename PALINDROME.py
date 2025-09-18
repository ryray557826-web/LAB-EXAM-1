def ispalin(value):
    if value == value[:-1]:
        print('True')
    elif value != value[:]:
        print(value[:-1])
        print('False')


def binary_representation_of(value):
    pass


def pain(value):
    return binary_representation_of(value)


val = input('Input a Value:')
ispalin(val)
if val is int:
    pain(val)
