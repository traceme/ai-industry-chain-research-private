/** Pure navigation shared by keyboard/buttons/hash; unknown fragments return to the panorama. */
export function deckIndex(ids, hash = '') {
  let id;
  try { id = decodeURIComponent(hash.replace(/^#/, '')); } catch { return 0; }
  const index = ids.indexOf(id);
  return index < 0 ? 0 : index;
}
export function deckStep(index, delta, count) {
  return Math.max(0, Math.min(Math.max(0, count - 1), index + delta));
}
export function keyStep(key) {
  return ({ ArrowRight: 1, PageDown: 1, ' ': 1, ArrowLeft: -1, PageUp: -1 })[key] ?? null;
}
