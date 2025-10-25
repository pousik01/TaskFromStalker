import json
import pandas as pd
import lxml
def jsonParser(filename):
    with open(filename+'.json', 'r') as file:
        data = pd.read_json(file)
    return data
    
def readTxt(filename):
    with open(filename+'.txt', 'r') as file:
        inner = file.read()
    print(inner)

def readXML(filename):
    with open(filename+'.xml', 'r') as file:
        data = pd.read_xml(file)
    return data
    
def main():
    readTxt('money_logs')
    readTxt('inventory_logs')
    readXML('items')
    jsonParser('db')

if __name__ == "__main__":
    main()