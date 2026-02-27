from flask import Flask
import pybreaker
import requests
from requests.adapters import HTTPAdapter, Retry
app = Flask(__name__)

#circuit breaker variable
circuit_breaker = pybreaker.CircuitBreaker(fail_max=5, reset_timeout=30)

#retry mechanism
session_requests = requests.Session()
retry =  Retry(total=3, backoff_factor=0.1, status_forcelist=[500, 501, 502, 503, 504])


@app.route("/")
def main():
    try:
        return "hello world"
    except pybreaker.CircuitBreakerError: #if an error occurs trigger the circuit breaker
        #retry logic when circuit breaker trips
        session_requests.mount("hello world", HTTPAdapter(max_retries=retry))
        return "Service is down"



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



