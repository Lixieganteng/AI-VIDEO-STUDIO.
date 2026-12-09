
#!/bin/bash

set -euo pipefail

echo "================================"
echo "       AI VIDEO STUDIO"
echo "       REMOTION RENDER ENGINE"
echo "================================"

cd /studio/remotion

echo "[1/4] Checking Node.js..."
node --version
npm --version

echo "[2/4] Checking Remotion installation..."
node -e "console.log('Remotion CLI:', require('@remotion/cli/package.json').version)"
node -e "console.log('Remotion:', require('remotion/package.json').version)"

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

echo "================================"
echo "       RENDER COMPLETED"
echo "================================"

ls -lh /studio/output/remotion-video.mp4
