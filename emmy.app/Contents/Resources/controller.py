"""Local emmy launcher; runs using the selected project's existing virtualenv."""
import contextlib
import fcntl
import json
import os
from pathlib import Path
import secrets
import signal
import socket
import subprocess
import sys
import time
import urllib.request

PORT = int(os.environ.get('EMMY_LAUNCHER_PORT', '8006'))
HOST = '127.0.0.1'
URL = f'http://{HOST}:{PORT}'


def process_matches(state):
    try:
        pid, token = int(state['pid']), state['token']
        if pid <= 1 or len(token) != 48:
            return False
        result = subprocess.run(['/bin/ps', '-p', str(pid), '-o', 'command='],
                                capture_output=True, text=True, timeout=3)
        return result.returncode == 0 and ' serve ' in result.stdout and token in result.stdout
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
        return False


def ready(state):
    try:
        # Bypass proxies; this request must remain on the local machine.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(URL + '/__emmy_launcher_status', timeout=0.8) as response:
            return json.load(response).get('token') == state['token']
    except (OSError, ValueError, KeyError):
        return False


def port_busy():
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex((HOST, PORT)) == 0


def read_state(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def wait_ready(state, timeout=45):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if ready(state):
            return True
        if not process_matches(state):
            return False
        time.sleep(0.25)
    return False


def start(project, directory, state_path):
    state = read_state(state_path)
    if process_matches(state):
        if wait_ready(state):
            return
        raise RuntimeError('emmy is already starting or its server is not responding. Use Stop emmy, then try again. See ' + str(directory / 'server.log'))
    if port_busy():
        raise RuntimeError(f'Port {PORT} is already in use. If you started emmy in Terminal, stop that server with Control-C first. No other server has been stopped.')
    token = secrets.token_hex(24)
    env = os.environ.copy()
    env['EMMY_LAUNCHER_PORT'] = str(PORT)
    # Start a detached local server. No shell, no reload process, no public bind.
    with (directory / 'server.log').open('ab') as log:
        log.write(f'\n--- emmy launch {time.ctime()} ---\n'.encode())
        log.flush()
        proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), 'serve', str(project), token],
                                cwd=project, env=env, stdin=subprocess.DEVNULL,
                                stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    state = {'pid': proc.pid, 'token': token}
    tmp = state_path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state)); tmp.replace(state_path)
    if not wait_ready(state):
        # Never signal an unrelated process if a stale PID has been reused.
        if process_matches(state):
            with contextlib.suppress(ProcessLookupError):
                os.kill(proc.pid, signal.SIGTERM)
        raise RuntimeError('emmy could not start. Check that its Python dependencies are installed. Details: ' + str(directory / 'server.log'))


def stop(state_path):
    state = read_state(state_path)
    if not process_matches(state):
        state_path.unlink(missing_ok=True)
        return 'No launcher-managed emmy server is running. If you started it in Terminal, use Control-C there.'
    with contextlib.suppress(ProcessLookupError):
        os.kill(state['pid'], signal.SIGTERM)
    deadline = time.monotonic() + 12
    while process_matches(state) and time.monotonic() < deadline:
        time.sleep(0.2)
    if process_matches(state):
        raise RuntimeError('emmy has not stopped yet. Try again in a moment.')
    state_path.unlink(missing_ok=True)
    return 'emmy has stopped. Your saved lessons are still in your project folder.'


def main():
    mode, path = sys.argv[1:3]
    project = Path(path).expanduser().resolve()
    if mode == 'serve':
        token = sys.argv[3]
        os.chdir(project)
        sys.path.insert(0, str(project))
        from main import app
        import uvicorn
        @app.get('/__emmy_launcher_status', include_in_schema=False)
        def launcher_status():
            return {'token': token}
        uvicorn.run(app, host=HOST, port=PORT, log_level='info', timeout_graceful_shutdown=5)
        return
    if not (project / 'main.py').is_file() or not (project / 'static' / 'index.html').is_file():
        raise RuntimeError('Select the emmy project folder containing main.py and static/index.html.')
    directory = project / '.emmy-launcher'
    directory.mkdir(mode=0o700, exist_ok=True)
    state_path = directory / 'server.json'
    with (directory / 'lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if mode == 'start':
            start(project, directory, state_path)
        elif mode == 'stop':
            print(stop(state_path))
        else:
            raise RuntimeError('Unknown launcher action.')


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
