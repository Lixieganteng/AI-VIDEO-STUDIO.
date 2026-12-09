
FROM node:22-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

WORKDIR /studio

# Install system engines and browser dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    blender \
    ffmpeg \
    python3 \
    fonts-dejavu-core \
    ca-certificates \
    libnss3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpango-1.0-0 \
    libcairo2 \
    libatspi2.0-0 \
    libgtk-3-0 \
    && rm -rf /var/lib/apt/lists/*

# Prepare studio folders
RUN mkdir -p \
    /studio/blender \
    /studio/remotion \
    /studio/threejs \
    /studio/scripts \
    /studio/assets \
    /studio/output \
    /studio/projects

# Install Remotion dependencies
COPY remotion/package.json /studio/remotion/package.json

RUN cd /studio/remotion && npm install

# Install Remotion browser
RUN cd /studio/remotion && npx remotion browser ensure

# Install standalone Three.js dependencies
COPY threejs/package.json /studio/threejs/package.json

RUN cd /studio/threejs && npm install

WORKDIR /studio

CMD ["bash"]
