
#!/bin/bash

set -e

echo "================================"
echo "      AI VIDEO STUDIO"
echo "      BLENDER RENDER ENGINE"
echo "================================"

mkdir -p /studio/output/frames

echo "[1/3] Checking Blender..."
blender --version

echo "[2/3] Rendering Blender animation..."

blender \
  --background \
  --python /studio/blender/scripts/create_scene.py \
  --render-anim \
  --python-exit-code 1

echo "[3/3] Encoding video with FFmpeg..."

ffmpeg -y \
  -framerate 30 \
  -i /studio/output/frame_%04d.png \
  -c:v libx264 \
  -preset veryfast \
  -crf 20 \
  -pix_fmt yuv420p \
  -movflags +faststart \
  /studio/output/blender-video.mp4

echo "================================"
echo "       RENDER COMPLETED"
echo "================================"

ls -lh /studio/output/blender-video.mp4
