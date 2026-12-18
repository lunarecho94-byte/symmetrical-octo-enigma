"""Мінімальний HTTP-клієнт без сторонніх бібліотек."""
import json
import urllib.error
import urllib.request


class HttpError(Exception):
    def __init__(self, status, body):
        super().__init__(f'HTTP {status}: {str(body)[:300]}')
        self.status = status
        self.body = body


def request(method, url, data=None, headers=None, timeout=20, raw=False):
    h = {'User-Agent': 'urban-ai-manager/1.0'}
    if headers:
        h.update(headers)
    body = None
    if data is not None:
        if isinstance(data, (bytes, bytearray)):
            body = bytes(data)
        else:
            body = json.dumps(data, ensure_ascii=False).encode('utf-8')
            h.setdefault('Content-Type', 'application/json')
    req = urllib.request.Request(url, data=body, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            b = r.read()
            if raw:
                return b
            return json.loads(b.decode('utf-8')) if b else {}
    except urllib.error.HTTPError as e:
        b = e.read().decode('utf-8', 'replace')
        try:
            b = json.loads(b)
        except Exception:
            pass
        raise HttpError(e.code, b)


def get(url, headers=None, timeout=20, raw=False):
    return request('GET', url, None, headers, timeout, raw)


def post(url, data, headers=None, timeout=20):
    return request('POST', url, data, headers, timeout)
