
FROM node:22-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

WORKDIR /studio

# =====================================
# 1. INSTALL SYSTEM ENGINES
# =====================================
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
    && rm -rf /var/lib/apt/lists/*

# =====================================
# 2. CREATE STUDIO FOLDERS
# =====================================
RUN mkdir -p \
    /studio/blender/scripts \
    /studio/remotion/src \
    /studio/threejs/src \
    /studio/scripts \
    /studio/assets \
    /studio/output \
    /studio/projects

# =====================================
# 3. INSTALL REMOTION
# =====================================
COPY remotion/package.json /studio/remotion/package.json
COPY remotion/tsconfig.json /studio/remotion/tsconfig.json

WORKDIR /studio/remotion

RUN npm install

# =====================================
# 4. INSTALL REMOTION BROWSER
# =====================================
RUN npx remotion browser ensure

# =====================================
# 5. INSTALL THREE.JS
# =====================================
COPY threejs/package.json /studio/threejs/package.json

WORKDIR /studio/threejs

RUN npm install

# =====================================
# 6. COPY PROJECT FILES
# =====================================
WORKDIR /studio

COPY blender/ /studio/blender/
COPY remotion/ /studio/remotion/
COPY threejs/ /studio/threejs/
COPY scripts/ /studio/scripts/
COPY projects/ /studio/projects/

# =====================================
# 7. MAKE SCRIPTS EXECUTABLE
# =====================================
RUN chmod +x /studio/scripts/*.sh

# =====================================
# 8. DEFAULT WORKING DIRECTORY
# =====================================
WORKDIR /studio

CMD ["bash"]
