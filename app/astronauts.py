import requests

def get_astronaut_count() -> int:
    url = "http://api.open-notify.org/astros.json"
    response = requests.get(url)
    data = response.json()
    return data.get("number", 0)

if __name__ == "__main__":
    get_astronaut_count()