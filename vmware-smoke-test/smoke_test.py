
import time
import requests

TARGETS = {
    "App1": "http://192.168.11.30:8000/",
    "App2": "http://192.168.11.31:8000/",
    "App-LB": "http://192.168.11.39/",
}

def check_service(name, url):
    try:
        start = time.time()
        response = requests.get(url, timeout=5)
        elapsed = (time.time() - start) * 1000

        if response.status_code == 200:
            print(f"[PASS] {name} | HTTP {response.status_code} | {elapsed:.2f} ms")
            return True

        print(f"[FAIL] {name} | HTTP {response.status_code} | {elapsed:.2f} ms")
        return False

    except requests.RequestException as error:
        print(f"[FAIL] {name} | {error}")
        return False


def main():
    results = []

    for name, url in TARGETS.items():
        results.append(check_service(name, url))

    passed = sum(results)
    failed = len(results) - passed

    print("\n===== Smoke Test Summary =====")
    print(f"Total: {len(results)} | PASS: {passed} | FAIL: {failed}")

    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
