from prometheus_client import Gauge, start_http_server
import requests
import time
import random

fact_length = Gauge('random_fact_length', 'Length of random fact string')
fact_number = Gauge('random_fact_number', 'Random number from fact API')

def get_random_fact():
    try:
        resp = requests.get('https://uselessfacts.jsph.pl/random.json?language=en', timeout=5)
        fact = resp.json().get('text', '')
        fact_length.set(len(fact))
        fact_number.set(random.randint(1, 100))
    except Exception as e:
        fact_length.set(-1)
        fact_number.set(-1)

if __name__ == '__main__':
    start_http_server(9091)
    while True:
        get_random_fact()
        time.sleep(30)
