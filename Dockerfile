FROM node:22-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    blender \
    ffmpeg \
    python3 \
    fonts-dejavu-core \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /studio

RUN mkdir -p \
    /studio/blender \
    /studio/remotion \
    /studio/threejs \
    /studio/scripts \
    /studio/assets \
    /studio/output \
    /studio/projects

CMD ["bash"]
