
FROM node:22-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

WORKDIR /studio

# Install Blender, FFmpeg, Python, Chromium dependencies,
# and OpenGL/EGL libraries required by Blender.
RUN apt-get update && apt-get install -y --no-install-recommends \
    blender \
    ffmpeg \
    python3 \
    python3-pip \
    bash \
    ca-certificates \
    fonts-dejavu-core \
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
    libegl1 \
    libgl1 \
    libgles2 \
    && rm -rf /var/lib/apt/lists/*

# Create studio directories
RUN mkdir -p \
    /studio/blender/scripts \
    /studio/remotion/src \
    /studio/threejs/src \
    /studio/scripts \
    /studio/assets \
    /studio/output \
    /studio/projects

# Install Remotion dependencies
COPY remotion/package.json /studio/remotion/package.json
COPY remotion/tsconfig.json /studio/remotion/tsconfig.json

WORKDIR /studio/remotion
RUN npm install
RUN npx remotion browser ensure

# Install Three.js dependencies
COPY threejs/package.json /studio/threejs/package.json

WORKDIR /studio/threejs
RUN npm install

# Copy all studio source files
WORKDIR /studio

COPY blender/ /studio/blender/
COPY remotion/ /studio/remotion/
COPY threejs/ /studio/threejs/
COPY scripts/ /studio/scripts/
COPY projects/ /studio/projects/

# Make shell scripts executable
RUN chmod +x /studio/scripts/*.sh

WORKDIR /studio

CMD ["bash"]
