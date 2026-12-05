#!/usr/bin/env python3
"""Check the public HTTP response of a website."""

import argparse
from datetime import datetime, timezone
from time import perf_counter
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", help="Domain or HTTP(S) URL to check")
    args = parser.parse_args()

    url = args.site.strip()
    if "://" not in url:
        url = f"https://{url}"
    try:
        target = urlsplit(url)
        if target.scheme not in {"http", "https"} or not target.hostname:
            parser.error("Provide a domain or an HTTP(S) URL.")
        if target.username is not None or target.password is not None:
            parser.error("Use a public URL without embedded credentials.")
        request = Request(url, headers={"User-Agent": "ErioHost-WP-Check/0.1"})
    except ValueError as error:
        parser.error(str(error))

    print(f"Checked at (UTC): {datetime.now(timezone.utc).isoformat(timespec='seconds')}")
    print(f"Requested URL: {url}")
    started = perf_counter()
    try:
        response = urlopen(request, timeout=15)
    except HTTPError as error:
        response = error
    except (URLError, OSError, ValueError) as error:
        print(f"Result: request failed ({error})")
        return 2

    elapsed_ms = (perf_counter() - started) * 1000
    with response:
        final_url = response.geturl()
        status = response.code
    https = urlsplit(final_url).scheme == "https"
    print(f"Final URL: {final_url}")
    print(f"HTTPS: {'yes' if https else 'no'}")
    print(f"HTTP status: {status}")
    print(f"Response headers received in: {elapsed_ms:.0f} ms")
    return 0 if https and 200 <= status < 300 else 1


if __name__ == "__main__":
    raise SystemExit(main())
