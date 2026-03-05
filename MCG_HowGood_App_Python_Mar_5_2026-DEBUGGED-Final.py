import hashlib
import hmac
import json
import requests


secret = "hg2026_python_engineer@!"
endpoint = "https://howgood-apply-api.howgood.workers.dev/apply"

payload = {
    "name": "MELISSA CARRILLO GALAVIZ",
    "email": "MELI55555@DUCK.COM",
    "resume": "https://drive.google.com/file/d/1yw1PCRo006Zqeoa0vt8LBAfiAK6Im8lj/view?usp=sharing",
    "location": "PHOENIX, AZ, UNITED STATES OF AMERICA",
    "linkedin": "https://www.linkedin.com/in/melissacarrillogalaviz",
    "codeLink": "https://github.com/meli-55555/MCG-HowGood-App-Python-Github-Repo-Mar-5-2026.git",
    "yearsPython": 5,
    "yearsDjango": 1
}

body = json.dumps(payload)

signature = hmac.new(
    secret.encode(),
    body.encode(),
    hashlib.sha256
).hexdigest()

response = requests.post(
    endpoint,
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-HMAC-Signature": signature
    }
)

print(response.status_code)
print(response.text)
