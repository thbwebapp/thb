// kostum.js - ganti kostum tokoh di three.js. Berkas *_kostum.glb berisi semua kostum dengan rangka dan gerakan yang sama.
// import { GLTFLoader } ...; import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js'; import { siapkanKostum } from './kostum.js';
// const g = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('narumi_kostum.glb'); const K = await siapkanKostum(g); K.nama -> ["Asli", ...]; K.pilih(2);
export async function siapkanKostum(gltf) {
  const v = gltf.userData?.gltfExtensions?.KHR_materials_variants?.variants; if (!v) return null;
  const J = [], cari = []; gltf.scene.traverse((o) => { const q = o.userData?.gltfExtensions?.KHR_materials_variants; if (o.isMesh && q) cari.push([o, q.mappings]); });
  const no = [...new Set(cari.flatMap(([, m]) => m.map((x) => x.material)))], bahan = new Map((await Promise.all(no.map((i) => gltf.parser.getDependency('material', i)))).map((b, i) => [no[i], b]));   // semua sekaligus, supaya tidak menunggu satu per satu
  for (const [o, m] of cari) {
    const asli = o.material, peta = [];
    for (const { material, variants } of m) { o.material = bahan.get(material); gltf.parser.assignFinalMaterial(o); for (const k of variants) peta[k] = o.material; }
    o.material = asli; J.push([o, peta]);
  }
  const K = { nama: v.map((x) => x.name), kini: 0, pilih(k) { K.kini = k; for (const [o, p] of J) { const h = p[k]; if (!h) continue; o.visible = h.name !== 'tak_tampak'; if (o.visible) o.material = h; } } };
  K.pilih(0); return K;
}
