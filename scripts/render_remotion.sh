
#!/bin/bash

set -e

echo "================================"
echo "       AI VIDEO STUDIO"
echo "       REMOTION RENDER ENGINE"
echo "================================"

cd /studio/remotion

echo "[1/4] Checking Node.js..."
node --version
npm --version

echo "[2/4] Checking Remotion..."
npx remotion --version

echo "[3/4] Rendering video..."

mkdir -p /studio/output

npx remotion render \
  src/index.ts \
  StudioVideo \
  /studio/output/remotion-video.mp4 \
  --codec=h264 \
  --crf=18

echo "[4/4] Checking output..."

if [ ! -s /studio/output/remotion-video.mp4 ]; then
  echo "ERROR: Video was not created."
  exit 1
fi

ls -lh /studio/output/remotion-video.mp4

echo "================================"
echo "       RENDER COMPLETED"
echo "================================"
