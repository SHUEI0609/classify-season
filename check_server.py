import requests
import time
import sys

def verify():
    url = "http://127.0.0.1:8000/predict"
    print("Waiting for server to start...")
    
    # Retry loop
    for i in range(100):
        try:
            # Test with "Sakura" (Spring)
            response = requests.post(url, json={"text": "桜"})
            if response.status_code == 200:
                data = response.json()
                print("Server is up!")
                print("Response:", data)
                if data["season"] in ["Spring", "Summer", "Autumn", "Winter"]:
                     print("Verification SUCCESS")
                     return
                else:
                    print("Verification FAILED: Invalid season returned")
                    sys.exit(1)
        except requests.exceptions.ConnectionError:
            pass
        time.sleep(2)
        print(".", end="", flush=True)
    
    print("\nServer did not start in time.")
    sys.exit(1)

if __name__ == "__main__":
    verify()
