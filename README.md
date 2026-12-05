# ErioHost WordPress Site Check

A Python command-line tool that checks a site's public HTTP response for ErioHost support. It follows redirects and reports the final URL, HTTPS status, HTTP status code, and time to receive response headers.

## Run a check

Use Python 3.8 or newer. The script uses the Python standard library.

```sh
python check_site.py https://erio-art.com/
```

A bare domain defaults to HTTPS. To check whether a site redirects visitors from HTTP to HTTPS, pass the full HTTP URL.

```sh
python check_site.py http://erio-art.com/
```

Exit codes are `0` for a successful HTTPS response (HTTP 2xx), `1` for any other HTTP response, and `2` for a request or argument error. The socket timeout is 15 seconds. The reported time includes redirects and ends when Python receives the final response headers.

## Live example

See [example-output.txt](example-output.txt) for a run against Erio ART. Response times vary by network and location.

## Scope and next step

This first version checks the public page response. It does not inspect WordPress internals or measure full page load time.

The next step for Grok for Builders is to use Grok to turn check results into troubleshooting steps and draft support replies for the ErioHost team to review.
