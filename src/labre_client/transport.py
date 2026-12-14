import json
import math
from collections.abc import Callable
from http.client import HTTPConnection, HTTPException, HTTPSConnection
from urllib.parse import quote, urlencode, urlsplit


class LabreError(Exception):
    def __init__(self, status, code, message, reason=None, row=None, retry_after=None):
        super().__init__(message)
        self.status = status
        self.code = code
        self.reason = reason
        self.row = row
        self.retry_after = retry_after


def _bearer(value):
    if not isinstance(value, str) or not value or not all("!" <= c <= "~" for c in value):
        raise ValueError("Invalid token")
    return value


class Transport:
    def __init__(
        self,
        *,
        base_url: str,
        token: str,
        timeout: float = 30,
        refresh: Callable[[], str] | None = None,
    ):
        url = urlsplit(base_url)
        local = url.scheme == "http" and url.hostname in ("localhost", "127.0.0.1", "::1")
        if (
            not url.hostname
            or url.username is not None
            or url.path not in ("", "/")
            or any(c in base_url for c in "?#\\")
            or (url.scheme != "https" and not local)
        ):
            raise ValueError("Expected HTTPS origin or local HTTP")
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("Invalid timeout")
        self._connection = HTTPConnection if local else HTTPSConnection
        self._host = url.hostname
        self._port = url.port
        self._timeout = timeout
        self._token = _bearer(token)
        self._refresh = refresh
        self.rate_limit = {}

    def _request(self, method, path, ids, params):
        segments = path.split("/")
        values = iter(ids)
        for i, segment in enumerate(segments):
            if segment.startswith(":"):
                value = next(values, None)
                if not isinstance(value, str) or value in ("", ".", ".."):
                    raise ValueError("Invalid id")
                segments[i] = quote(value, safe="")
        path = "/".join(segments)
        params = params or {}
        body = None
        headers = {}
        if method == "POST":
            body = json.dumps(params, allow_nan=False).encode()
            headers["Content-Type"] = "application/json"
        elif params:
            query = [
                (key, str(item).lower() if isinstance(item, bool) else item)
                for key, value in params.items()
                for item in (value if isinstance(value, (tuple, list)) else [value])
                if item is not None
            ]
            if query:
                path += "?" + urlencode(query)

        for attempt in range(2):
            headers["Authorization"] = "Bearer " + self._token
            conn = self._connection(self._host, self._port, timeout=self._timeout)
            try:
                conn.request(method, path, body, headers)
                response = conn.getresponse()
                raw = response.read()
            except TimeoutError:
                raise LabreError(0, "timeout", "Request timed out") from None
            except (OSError, HTTPException):
                raise LabreError(0, "network_error", "Network error") from None
            finally:
                conn.close()
            self.rate_limit = {
                key: response.getheader("x-ratelimit-" + key)
                for key in ("limit", "remaining", "reset")
            }
            if response.status == 401 and attempt == 0 and self._refresh:
                self._token = _bearer(self._refresh())
                continue
            try:
                data = json.loads(raw)
            except ValueError:
                data = None
            if not 200 <= response.status < 300:
                error = data if isinstance(data, dict) else {}
                raise LabreError(
                    response.status,
                    error.get("error", "http_error"),
                    error.get("message", f"HTTP {response.status}"),
                    error.get("reason"),
                    error.get("row"),
                    response.getheader("Retry-After"),
                )
            if not isinstance(data, dict):
                raise LabreError(response.status, "invalid_response", "Expected a JSON object")
            return data

    def _paginate(self, method, path, ids, params):
        params = dict(params or {})
        seen = {params.get("cursor")}
        while True:
            page = self._request(method, path, ids, params)
            cursor = page.get("nextCursor")
            yield page
            if cursor is None:
                return
            if not isinstance(cursor, str) or not cursor or cursor in seen:
                raise LabreError(200, "invalid_cursor", "Invalid or repeated cursor")
            seen.add(cursor)
            params["cursor"] = cursor
