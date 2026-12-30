import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

def full_response():
    response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
    print(json.dumps(response.json(), indent=2))

def track_name():
    response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
    o = response.json()
    for result in o["results"]:
        print(result["trackName"])

#full_response()
track_name() 