
#!/bin/bash

set -euo pipefail

echo "================================"
echo "       AI VIDEO STUDIO"
echo "       BLENDER RENDER ENGINE"
echo "================================"

mkdir -p /studio/output

# Remove previous render frames
rm -f /studio/output/frame_*.png
rm -f /studio/output/blender-video.mp4

echo "[1/4] Checking Blender..."
blender --version

echo "[2/4] Rendering animation..."

blender \
  --background \
  --python-exit-code 1 \
  --python /studio/blender/scripts/create_scene.py \
  --render-anim

echo "[3/4] Checking rendered frames..."

if ! ls /studio/output/frame_*.png >/dev/null 2>&1; then
  echo "ERROR: Blender did not generate any frames."
  exit 1
fi

echo "[4/4] Encoding MP4 with FFmpeg..."

ffmpeg -y \
  -framerate 30 \
  -start_number 1 \
  -i /studio/output/frame_%04d.png \
  -c:v libx264 \
  -preset veryfast \
  -crf 20 \
  -pix_fmt yuv420p \
  -movflags +faststart \
  /studio/output/blender-video.mp4

if [ ! -s /studio/output/blender-video.mp4 ]; then
  echo "ERROR: MP4 output was not created."
  exit 1
fi

echo "================================"
echo "       BLENDER RENDER DONE"
echo "================================"

ls -lh /studio/output/blender-video.mp4
