import argparse
import logging
import time
import urllib.request
import urllib.error

# Configuration
TIMEOUT = 5
MAX_ATTEMPTS = 3
RETRY_DELAY = 2

# Logging configuration
logging.basicConfig(
    filename="application_health.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def check_application(url):
    print("\n" + "=" * 50)
    print("       APPLICATION HEALTH CHECKER")
    print("=" * 50)
    print(f"Application URL : {url}")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        start_time = time.perf_counter()

        try:
            with urllib.request.urlopen(
                url, timeout=TIMEOUT
            ) as response:

                status_code = response.getcode()
                response_time = (
                    time.perf_counter() - start_time
                ) * 1000

                if 200 <= status_code < 300:
                    print(f"HTTP Status     : {status_code}")
                    print(f"Response Time   : {response_time:.2f} ms")
                    print("Health Status   : UP")
                    print(f"Attempt         : {attempt}")

                    logging.info(
                        f"{url} | UP | HTTP {status_code} | "
                        f"{response_time:.2f} ms"
                    )

                    print("=" * 50)
                    return True

                error = f"Unexpected HTTP status: {status_code}"

        except urllib.error.HTTPError as e:
            error = f"HTTP Error: {e.code}"

        except (urllib.error.URLError, TimeoutError, OSError) as e:
            error = str(e)

        print(f"Attempt {attempt} failed: {error}")
        logging.warning(f"{url} | Attempt {attempt} | {error}")

        if attempt < MAX_ATTEMPTS:
            print("Retrying...")
            time.sleep(RETRY_DELAY)

    print("Health Status   : DOWN")
    logging.error(f"{url} | DOWN | {error}")
    print("=" * 50)

    return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Monitor application availability"
    )

    parser.add_argument(
        "urls",
        nargs="+",
        help="One or more application URLs"
    )

    args = parser.parse_args()

    results = [check_application(url) for url in args.urls]

    print("\n--- HEALTH CHECK SUMMARY ---")
    print(f"Total Applications : {len(results)}")
    print(f"Applications UP    : {sum(results)}")
    print(f"Applications DOWN  : {len(results) - sum(results)}")

    raise SystemExit(0 if all(results) else 1)
