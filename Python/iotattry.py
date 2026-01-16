##POST Request for HTTP
##Libraries
import requests
import time
from requests.auth import HTTPBasicAuth
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

##Login/Security - Now loaded from environment variables
url = os.getenv('HTTP_POST_URL', 'http://liandon-meetdata.nl/Kisas/Post.php')
username = os.getenv('HTTP_USERNAME')
password = os.getenv('HTTP_PASSWORD')

if not username or not password:
    raise ValueError("HTTP_USERNAME and HTTP_PASSWORD must be set in .env file")

headers = {"Content-Type": "application/json"}

payload = {
    "Src": int(username),  # Using username as source ID
    "Ptp": 2,
    "Pid": 10,
    "Fmt": 0,
    "DTm": int(time.time()),
    "MV": [
        {"Adr": 60415, "Val": 330},  # Different sensor values than httppost.py
        {"Adr": 60398, "Val": 230}
    ]
}

print(f"Timestamp: {time.time()}")
myrequest = requests.post(url, data=json.dumps(payload), auth=(username, password))
print(f"Response time: {time.time()}")
print(f"Response content: {myrequest.content}")
print(f"Status code: {myrequest.status_code}")


