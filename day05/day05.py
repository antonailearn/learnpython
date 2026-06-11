import math

# 1 question
def printString():
    return '1st Exercise'

print(printString())

#2 question

def printHello():
    print('Hello World')

printHello()


#3 Question

firstName ='Anton'
LastName = 'Allwyn'

def printTwoStrings(firstName,LastName):
    print(firstName+' '+LastName)

printTwoStrings(firstName,LastName)


#4 Question

amount=[10,20,30]

def sumAmount(amount):

    for num in amount:
        temp = num
        num = num + temp
    print(num)

sumAmount(amount)

#5 Question

data = {'firstName': 'Anton', 'lastName' : 'Allwyn'}

def printDictinoary(data):
    print(data)
    print(data['firstName']+ ' '+data['lastName'])
    name=data['firstName']+ ' '+data['lastName']
    data['fullName']=name
    print(data)

printDictinoary(data)

#6 question

import pandas as pd
fileName="day05.json"

data = pd.read_json(fileName)
#print(data[data["salary"]>10000])


#7 question

print(data[data["UserName"]==""])

