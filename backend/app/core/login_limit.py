"""单进程登录限流。每个来源和账号组合每分钟最多十次尝试。"""
from collections import OrderedDict
from threading import Lock
from time import monotonic

from fastapi import HTTPException, Request

_windows = OrderedDict()
_lock = Lock()


def limit_login(request: Request, portal: str, account: str):
    source = request.client.host if request and request.client else ""
    key = (portal, source, account.strip().casefold()[:128])
    with _lock:
        now = monotonic()
        start, count = _windows.get(key, (now, 0))
        if now - start >= 60:
            start, count = now, 0
        if count >= 10:
            raise HTTPException(429, "登录尝试过于频繁，请稍后重试")
        _windows[key] = (start, count + 1)
        _windows.move_to_end(key)
        if len(_windows) > 10000:
            _windows.popitem(last=False)
