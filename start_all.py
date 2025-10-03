#!/usr/bin/env python3
"""
Unified startup script for Dubai AI Agent.
Launches Caddy (port 5000), Flask (port 5001), and Streamlit (port 8501).
"""

import subprocess
import time
import signal
import sys

processes = []

def signal_handler(sig, frame):
    """Handle CTRL+C gracefully"""
    print("\n🛑 Shutting down all services...")
    for proc in processes:
        proc.terminate()
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

print("🚀 Starting Dubai AI Agent services...")

# Start Flask landing page server (port 5001)
print("1️⃣ Starting Flask landing page server...")
flask_proc = subprocess.Popen(
    ['python3', 'server.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    bufsize=1,
    universal_newlines=True
)
processes.append(flask_proc)
time.sleep(2)

# Start Streamlit app (port 8501)
print("2️⃣ Starting Streamlit app...")
streamlit_proc = subprocess.Popen(
    ['streamlit', 'run', 'app.py',
     '--server.port', '8501',
     '--server.address', '0.0.0.0',
     '--server.headless', 'true'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    bufsize=1,
    universal_newlines=True
)
processes.append(streamlit_proc)
time.sleep(3)

# Start Caddy reverse proxy (port 5000)
print("3️⃣ Starting Caddy reverse proxy...")
caddy_proc = subprocess.Popen(
    ['caddy', 'run', '--config', 'Caddyfile'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    bufsize=1,
    universal_newlines=True
)
processes.append(caddy_proc)

print("\n✅ All services running!")
print("📍 Access your app at: http://0.0.0.0:5000")
print("   Landing page: http://0.0.0.0:5000/")
print("   Streamlit app: http://0.0.0.0:5000/app")
print("\nPress CTRL+C to stop all services\n")

# Keep processes alive by consuming output
import threading

def consume_output(proc, name):
    """Consume process output to prevent blocking"""
    try:
        for line in iter(proc.stdout.readline, ''):
            if line:
                print(f"[{name}] {line.rstrip()}")
    except:
        pass

# Start output consumers
threading.Thread(target=consume_output, args=(flask_proc, "Flask"), daemon=True).start()
threading.Thread(target=consume_output, args=(streamlit_proc, "Streamlit"), daemon=True).start()
threading.Thread(target=consume_output, args=(caddy_proc, "Caddy"), daemon=True).start()

# Wait for all processes
try:
    for proc in processes:
        proc.wait()
except KeyboardInterrupt:
    signal_handler(signal.SIGINT, None)
