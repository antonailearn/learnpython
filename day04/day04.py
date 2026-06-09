
import pandas as pd
fileName="day04.json"

data = pd.read_json(fileName)
#filter_condition = data["salary"] >10000
#filterRows= data[data["salary"] >10000]
print(data[data["salary"] >10000])