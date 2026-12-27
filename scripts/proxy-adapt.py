#!/usr/bin/env python3
"""proxy-adapt - 探测可用网络出口并临时注入代理配置执行命令。

按实测连通性选择：环境变量代理 → 常见手动代理端口 → 其他本机监听端口 → 直连。
扫描本机监听端口以适配会话代理端口轮换；不修改任何持久化配置。

用法:
  python scripts/proxy-adapt.py --probe
  python scripts/proxy-adapt.py -- git push origin master
  python scripts/proxy-adapt.py -- npx skills update -g -y
"""
import os
import re
import socket
import subprocess
import sys
from urllib.parse import urlparse

PROBE_URL = 'https://github.com/ElliotZhang-cd/custom-skills.git'
CONNECT_TIMEOUT = 0.6
GIT_TIMEOUT = 4
COMMON_PORTS = (7890, 7897, 10809, 1080, 8080)
PROXY_ENV_KEYS = ('HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy', 'ALL_PROXY', 'all_proxy')


def env_proxy():
    for key in ('HTTPS_PROXY', 'https_proxy', 'HTTP_PROXY', 'http_proxy'):
        value = os.environ.get(key)
        if value:
            return value.rstrip('/')
    return None


def listening_local_ports():
    ports = set()
    try:
        if sys.platform == 'win32':
            raw = subprocess.run(['netstat', '-ano'], capture_output=True, timeout=5).stdout
            text = raw.decode('utf-8', errors='replace') if raw else ''
            for line in text.splitlines():
                parts = line.split()
                if len(parts) >= 4 and parts[0].upper().startswith('TCP') and parts[3].upper() == 'LISTENING':
                    match = re.match(r'^127\.0\.0\.1:(\d+)$', parts[1])
                    if match:
                        ports.add(int(match.group(1)))
        else:
            raw = subprocess.run(['ss', '-ltn'], capture_output=True, timeout=5).stdout
            text = raw.decode('utf-8', errors='replace') if raw else ''
            for line in text.splitlines():
                match = re.search(r'127\.0\.0\.1:(\d+)', line)
                if match:
                    ports.add(int(match.group(1)))
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ports


def is_http_proxy(proxy_url):
    try:
        parsed = urlparse(proxy_url)
        host = parsed.hostname or '127.0.0.1'
        port = parsed.port or 80
        sock = socket.create_connection((host, port), timeout=CONNECT_TIMEOUT)
        sock.sendall(b'CONNECT github.com:443 HTTP/1.1\r\nHost: github.com:443\r\n\r\n')
        response = sock.recv(32)
        sock.close()
        return response.startswith(b'HTTP/1.')
    except OSError:
        return False


def candidates():
    seen = set()
    out = []
    env_val = env_proxy()
    if env_val and env_val not in seen and is_http_proxy(env_val):
        seen.add(env_val)
        out.append(env_val)

    ports = listening_local_ports()
    ordered = list(COMMON_PORTS) + sorted(p for p in ports if p not in COMMON_PORTS)
    for port in ordered:
        url = 'http://127.0.0.1:%d' % port
        if url not in seen and is_http_proxy(url):
            seen.add(url)
            out.append(url)
    out.append(None)
    return out


def child_env(proxy):
    env = os.environ.copy()
    for key in PROXY_ENV_KEYS:
        env.pop(key, None)
    if proxy:
        env['HTTP_PROXY'] = proxy
        env['HTTPS_PROXY'] = proxy
        env['http_proxy'] = proxy
        env['https_proxy'] = proxy
    env['GIT_CONFIG_COUNT'] = '2'
    env['GIT_CONFIG_KEY_0'] = 'http.proxy'
    env['GIT_CONFIG_VALUE_0'] = proxy or ''
    env['GIT_CONFIG_KEY_1'] = 'https.proxy'
    env['GIT_CONFIG_VALUE_1'] = proxy or ''
    return env


def works(proxy):
    try:
        result = subprocess.run(
            ['git', 'ls-remote', PROBE_URL, 'HEAD'],
            env=child_env(proxy), capture_output=True, timeout=GIT_TIMEOUT,
        )
        return result.returncode == 0 and bool(result.stdout.strip())
    except (OSError, subprocess.TimeoutExpired):
        return False


def main():
    args = sys.argv[1:]
    probe_only = False
    if args and args[0] == '--probe':
        probe_only = True
        args = []
    elif '--' in args:
        args = args[args.index('--') + 1:]
    else:
        print('用法: proxy-adapt.py [--probe | -- <command> ...]', file=sys.stderr)
        return 2

    tried = []
    chosen = None
    for candidate in candidates():
        tried.append(candidate or '直连')
        if works(candidate):
            chosen = candidate
            break

    if chosen is None:
        print('[proxy-adapt] 无可用出口，已尝试: ' + ', '.join(tried), file=sys.stderr)
        return 1

    print('[proxy-adapt] 选定: %s (探测: %s)' % (chosen or '直连', ' → '.join(tried)),
          file=sys.stderr)
    if probe_only:
        return 0

    return subprocess.run(args, env=child_env(chosen)).returncode


if __name__ == '__main__':
    sys.exit(main())
