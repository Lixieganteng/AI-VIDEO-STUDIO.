
import * as THREE from "three";

export function createStudioScene() {
  const scene = new THREE.Scene();

  scene.background = new THREE.Color("#18243b");

  const camera = new THREE.PerspectiveCamera(
    45,
    9 / 16,
    0.1,
    100
  );

  camera.position.set(0, 0, 5);

  const renderer = new THREE.WebGLRenderer({
    antialias: true,
    alpha: false
  });

  renderer.setSize(720, 1280);
  renderer.setPixelRatio(1);

  const geometry = new THREE.IcosahedronGeometry(1.5, 3);

  const material = new THREE.MeshStandardMaterial({
    color: "#55d6c2",
    roughness: 0.25,
    metalness: 0.35
  });

  const object = new THREE.Mesh(geometry, material);

  scene.add(object);

  scene.add(new THREE.AmbientLight("#ffffff", 1.5));

  const light = new THREE.DirectionalLight("#ffffff", 3);
  light.position.set(3, 5, 5);
  scene.add(light);

  return {
    scene,
    camera,
    renderer,
    object
  };
}

export function renderStudioFrame(studio, frame) {
  const time = frame / 30;

  studio.object.rotation.x = time * 0.4;
  studio.object.rotation.y = time;

  studio.renderer.render(
    studio.scene,
    studio.camera
  );
}
