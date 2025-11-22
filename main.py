import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://faruk-hasan.com/ai_resources/grocery.html"
data = requests.get(url).text
# print(data)

soup = BeautifulSoup(data, 'html.parser')
table = soup.find('table')
# print(table)


df = pd.DataFrame(columns=['Item','Price'])


for row in table.tbody.find_all('tr'):
    columns = row.find_all('td')

    if columns != []:
        item = columns[0].text.strip()
        price = columns[1].text.strip()
        # df = df.append({'Item':item,'Price':price})
        df = pd.concat([df, pd.DataFrame.from_records([{'Item':item,'Price':price}])])



def clean_value_item(item):
    if item == '' or item == "None" or item == "null":
        return "unknown"
    else:
        return item

df['Item'] = df['Item'].map(clean_value_item)


def clean_value_price(item):
    if item == '' or item == "None" or item == "null":
        return "None"
    else:
        item = float(item[1:])
        return item

df['Price'] = df['Price'].map(clean_value_price)


price_column = list(df['Price'])

average_price = 0
for i in price_column:
    if i == "None":
        pass
    else:
        average_price = average_price + float(i)
average_price = average_price/len(price_column)

def clean_value_price(item):
    if item == "None":
        return average_price
    return item


df['Price'] = df['Price'].map(clean_value_price)

df.to_csv('output.csv', index=False)

print("Exit")