import csv
import requests
from io import StringIO

def load_csv_from_url():
    url = "https://drive.google.com/uc?export=download&id=13nk_FYpcayUck2Ctrela5Tjt9JQbjznt"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    csv_file = StringIO(response.text)
    reader = csv.DictReader(csv_file)
    data = list(reader)

    return data

def average_height_weight(rows: list[dict]):
    count = 0
    average_height = 0
    average_weight = 0
    for row in rows:
        count +=1
        average_height += float(row['Height(Inches)'])
        average_weight += float(row['Weight(Pounds)'])


    average_height = average_height / count
    average_weight = average_weight / count
    return(average_height, average_weight)

if __name__ == "__main__":
    average_height_weight(load_csv_from_url())

    
