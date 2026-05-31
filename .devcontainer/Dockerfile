FROM mcr.microsoft.com/devcontainers/universal:2-linux

# Install VNC server and noVNC
RUN apt-get update && apt-get install -y \
    tigervnc-server \
    novnc \
    python3-websockify \
    build-essential \
    libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev \
    libportmidi-dev libjpeg-dev libfreetype6-dev libpng-dev \
    xfce4 xfce4-terminal \
    && rm -rf /var/lib/apt/lists/*

# Create VNC startup script
RUN mkdir -p /home/codespace/.vnc
COPY start-vnc.sh /start-vnc.sh
RUN chmod +x /start-vnc.sh
