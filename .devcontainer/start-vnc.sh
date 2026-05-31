#!/bin/bash
# Start VNC server and noVNC for Codespaces

set -e

VNC_DISPLAY=:1
VNC_PORT=5900
NOVNC_PORT=6080
HOME_DIR=${HOME:-/home/codespace}

echo "Starting VNC setup..."

# Create .vnc directory if it doesn't exist
mkdir -p "${HOME_DIR}/.vnc"

# Set VNC password (default: codespace)
echo "codespace" | vncpasswd -f > "${HOME_DIR}/.vnc/passwd"
chmod 600 "${HOME_DIR}/.vnc/passwd"

# Kill any existing VNC servers on this display
vncserver -kill "${VNC_DISPLAY}" 2>/dev/null || true
sleep 1

# Start Xvfb with Xfce
export DISPLAY="${VNC_DISPLAY}"
vncserver \
  -depth 24 \
  -geometry 1280x720 \
  -SecurityTypes VncAuth,None \
  "${VNC_DISPLAY}" \
  > "${HOME_DIR}/.vnc/startup.log" 2>&1 &

sleep 2

# Start the XFCE desktop environment in the background
DISPLAY="${VNC_DISPLAY}" startxfce4 > "${HOME_DIR}/.xfce4.log" 2>&1 &

sleep 3

# Start noVNC (websocket proxy to VNC)
python3 /usr/share/novnc/utils/websockify.py \
  --web /usr/share/novnc \
  "${NOVNC_PORT}" \
  "localhost:${VNC_PORT}" \
  > "${HOME_DIR}/.novnc.log" 2>&1 &

echo "VNC server started on port ${VNC_PORT}"
echo "noVNC available on port ${NOVNC_PORT}"
echo "Open http://localhost:6080/vnc.html in your browser"

# Wait indefinitely
wait
