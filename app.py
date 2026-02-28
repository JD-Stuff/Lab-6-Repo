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

#products
@app.route("/products")
def product():
    try:
        return "Product List: Juice, Fruits, Bread, Deli Meat"
    except pybreaker.CircuitBreakerError: #if an error occurs trigger the circuit breaker
        #retry logic when circuit breaker trips
        session_requests.mount("Product List: Juice, Fruits, Bread, Deli Meat", HTTPAdapter(max_retries=retry))
        return "Service is down"

#reviews
@app.route("/reviews")
def reviews():
        try:
        return "Reviews List: 7/10, 10/10, 3/10, 6/10"
    except pybreaker.CircuitBreakerError: #if an error occurs trigger the circuit breaker
        #retry logic when circuit breaker trips
        session_requests.mount("Reviews List: 7/10, 10/10, 3/10, 6/10", HTTPAdapter(max_retries=retry))
        return "Service is down"

#personalized
@app.route("/health")
def health():
    return "All Good"

main_response_test = "Main Response Test"
fallback_response_test = "Fall Back Response"
#fallback 
@app.route("/test")
def test():
    try:
        return main_response_test
    except:
        return fallback_response_test

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



