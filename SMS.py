from sys import prefix
from tokenize import String

print('SMS')
mobile =input('Input Mobile Number:')

if len(mobile) != 11:
    print('Invalid Phone number')
elif mobile[0:2] != '09':
    print('Invalid Phone Number')
else:
    if mobile[2:4] in['13', '20', '04', '21', '28', '29', '30']:
        print('Phone Network is Smart')
    elif mobile[2:4]in["09", "09", "10", "11", "12", "18", "19"]:
        print('Phone Network is TNT')
    elif mobile[2:4]in  ["22", "23", "32", "33"]:
        print('Phone Network is Sun')
    elif mobile[2:4] in ["15", "16", "17", "25", "26", "27"]:
        print('Phone Network is Globe')
    elif mobile[2:4] in["03", "04", "05", "06", "07"]:
        print('Phone Network is TM')
    elif mobile[2:4]in ["01", "02", "24"]:
        print('Phone Network is TM')
    elif mobile[2:4]in ["91", "92", "93", "94", "95", "96", "97", "98"]:
        print('Phone Network is Dito')