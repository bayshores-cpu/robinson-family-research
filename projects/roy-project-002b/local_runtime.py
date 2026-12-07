"""Shared loopback runtime controls copied from Roy Project 002A."""

import hashlib
import http.client
import json
import os
import signal
import socket
import subprocess
import time



HOST = "127.0.0.1"
PORT = 11434
MODEL = "qwen3.8:27b-mlx"
DIGEST = "5642e97495e1a088883805981563dcdc4a040c2f53388b7a41d1f24d3622cf7e"
VERSION = "0.40.21"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def timeout(_signum, _frame):
    raise TimeoutError("Local request deadline reached")


def request(route, deadline, payload=None, cap=100):
    remaining = min(cap, deadline - time.monotonic())
    if remaining <= 0:
        raise TimeoutError("Benchmark deadline reached")
    conn = http.client.HTTPConnection(HOST, PORT, timeout=remaining)
    signal.setitimer(signal.ITIMER_REAL, remaining)
    try:
        conn.request("GET" if payload is None else "POST", f"/api/{route}",
                     None if payload is None else json.dumps(payload),
                     {"Content-Type": "application/json"})
        with conn.getresponse() as reply:
            if reply.status != 200:
                raise RuntimeError(f"Local engine HTTP {reply.status}")
            response = reply.read(128 * 1024 + 1)
        if len(response) > 128 * 1024:
            raise ValueError("Local response exceeded the byte cap")
        return response
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        conn.close()


def sample_rss(group, stopped, rss):
    while not stopped.is_set():
        try:
            listing = subprocess.check_output(
                ["/bin/ps", "-axo", "pgid=,rss="], text=True, timeout=1,
            )
            total = sum(int(kib) for pgid, kib in map(str.split, listing.splitlines())
                        if int(pgid) == group) * 1024
            rss["peak"] = max(rss["peak"], total)
            rss["samples"] += 1
        except (OSError, subprocess.SubprocessError, ValueError):
            rss["errors"] += 1
        stopped.wait(0.25)


def group_alive(group):
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        listing = subprocess.check_output(
            ["/bin/ps", "-axo", "pgid="], text=True, timeout=1,
        )
        return any(int(value) == group for value in listing.split())
    return True


def stop_group(server):
    for sig, seconds in ((signal.SIGTERM, 3), (signal.SIGKILL, 2)):
        if not group_alive(server.pid):
            break
        try:
            os.killpg(server.pid, sig)
        except ProcessLookupError:
            break
        end = time.monotonic() + seconds
        while group_alive(server.pid) and time.monotonic() < end:
            server.poll()
            time.sleep(0.05)
    server.poll()
    return server.returncode is not None and not group_alive(server.pid)
