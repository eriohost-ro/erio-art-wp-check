# ErioHost WordPress Site Check

A Python command-line tool built for ErioHost support. Use it to check whether a public site responds over HTTPS, see where a redirect ends, or record the HTTP status when investigating an availability report. It reports the final URL and the time to receive the final response headers.

## Run a check

Use Python 3.8 or newer. The script uses the Python standard library and runs directly from the repository directory.

```sh
python check_site.py https://erio-art.com/
```

A bare domain defaults to HTTPS. To check whether a site redirects visitors from HTTP to HTTPS, pass the full HTTP URL.

```sh
python check_site.py http://erio-art.com/
```

Exit codes are `0` for a successful HTTPS response (HTTP 2xx), `1` for any other HTTP response, and `2` for a request or argument error. The socket timeout is 15 seconds. The reported time includes redirects and ends when Python receives the final response headers.

## Anonymized example

A public homepage was checked to see whether it returned a successful response over HTTPS. The hostname below is a placeholder, the timestamp is omitted, and the timing is rounded from the recorded run.

```text
$ python check_site.py https://example.com/
Requested URL: https://example.com/
Final URL: https://example.com/
HTTPS: yes
HTTP status: 200
Response headers received in: ~1 second
Exit code: 0
```

The homepage returned HTTP 200 over HTTPS. This confirms that the public URL responded successfully when checked. If a browser still shows a problem, check the exact affected URL and whether the issue depends on the network, browser, or a signed-in session.

## Scope

The timing covers the HTTP request and redirects up to the final response headers. For a full page load measurement or a WordPress application check, use a browser or WordPress diagnostics.

## Report an issue

Include your Python version, the command you ran, the exit code, and the result you expected. If you include a URL or command output, remove query tokens and customer identifiers first.

## License

[MIT](LICENSE)
