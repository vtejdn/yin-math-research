// Second enumeration.  Digits 0,1,2,3 mean a,A,b,B.
// Use all base-four strings, identify relations up to inversion of the
// whole word and rotations, and do not normalize the distinguished class.
import assert from "node:assert/strict";

const flip = "1032";
const reverse = s => [...s].reverse().map(c => flip[c]).join("");
function rotations(s) {
  const values = new Set();
  for (const w of [s, reverse(s)]) {
    const ww = w + w;
    for (let j = 0; j < s.length; j++) values.add(ww.slice(j, j+s.length));
  }
  return [...values];
}
function reduce(s) {
  let t = "";
  for (const c of s) t = t.endsWith(flip[c]) ? t.slice(0, -1) : t + c;
  return t;
}
const countB = s => s.replace(/[01]/g, "").length;
const positive = [], negative = [];
for (const length of [8, 9]) {
  const done = new Set();
  for (let i = 0; i < 4 ** length; i++) {
    const w = i.toString(4).padStart(length, "0");
    if (done.has(w) || countB(w) < 2 || countB(w) > length - 2) continue;
    if (reduce(w + w) !== w + w) continue;
    const orbit = rotations(w);
    for (const s of orbit) done.add(s);
    // Fewer than 2n readings here is exactly the proper power case.
    if (orbit.length !== 2 * length) {
      assert((w + w).slice(1, -1).includes(w));
      continue;
    }
    if (countB(w) % 2) negative.push(w);
    else if (length === 8) positive.push(w);
  }
}

const names = [""];
for (const w of names) {
  if (w.length < 7)
    for (const c of "0123") if (reduce(w + c) === w + c) names.push(w + c);
}
const ids = new Map(names.map((w, j) => [w, j]));
const n = names.length;
assert.equal(n, 4373);
const zero = ids.get("");
const init = names.map(w => {
  const moves = [reverse(w)];
  for (const c of "0123") moves.push(reduce(c+w), reduce(w+c));
  return moves.map(u => ids.get(u) ?? -1);
});
const even = names.map(w => countB(w)%2 === 0 ? w.length : 99);
const odd = names.map(w => countB(w)%2 === 1 ? w.length : 99);
const seeds = new Map();
for (const w of negative) {
  const list = [];
  for (const s of rotations(w)) {
    const k = Math.ceil(s.length / 2);
    list.push(ids.get(s.slice(0, k)), ids.get(reverse(s.slice(k))));
  }
  assert(list.every(Number.isInteger));
  seeds.set(w, list);
}

const row = new Array(n), leader = new Int32Array(n);
const lo = new Uint8Array(n), neg = new Uint8Array(n);
const stamp = new Uint32Array(n);
let round = 0;
const stack = [];

function representative(i) {
  assert(i >= 0);
  if (stamp[i] !== round) {
    stamp[i] = round;
    row[i] = init[i];
    leader[i] = i;
    lo[i] = even[i];
    neg[i] = odd[i];
  }
  while (leader[i] !== i) {
    leader[i] = leader[leader[i]];
    i = leader[i];
  }
  return i;
}

function apply(i, c) {
  const j = row[i][2+2*Number(c)];
  return j < 0 ? -1 : representative(j);
}

function identity(w) {
  const start = representative(zero);
  let u = start;
  for (const c of w) {
    u = apply(u, c);
    if (u < 0) return false;
  }
  return u === start;
}

function feasible(relations) {
  round++;
  assert(round < 2**32);
  stack.length = 0;
  for (const w of relations) stack.push(...seeds.get(w));
  while (stack.length) {
    const p = representative(stack.pop()), q = representative(stack.pop());
    if (p === q) continue;
    if (lo[p]+lo[q] <= 5 || neg[p]+neg[q] <= 5 ||
        lo[p]+neg[q] <= 7 || neg[p]+lo[q] <= 7) return false;
    leader[q] = p;
    lo[p] = Math.min(lo[p],lo[q]);
    neg[p] = Math.min(neg[p],neg[q]);
    if (row[p] === init[p]) row[p] = init[p].slice();
    const a = row[p], b = row[q];
    for (let j = 0; j < 9; j++) {
      if (a[j] < 0) a[j] = b[j];
      else if (b[j] >= 0 && a[j] !== b[j]) stack.push(a[j], b[j]);
    }
  }
  for (const c of "02") {
    let v = representative(zero);
    const visited = new Set();
    while (v >= 0) {
      if (visited.has(v)) return false;
      visited.add(v);
      v = apply(v, c);
    }
  }
  return true;
}

assert.equal(negative.filter(w => w.length === 8).length, 196);
assert.equal(negative.filter(w => w.length === 9).length, 544);
let tested = 0, four = 0, same = 0, short = 0, power = 0, extra = 0;
for (const x of negative.filter(w => w.length === 8)) {
  if (!feasible([x])) continue;
  tested++;
  const pool = negative.filter(w => w !== x && feasible([x,w]));
  const edges = pool.map(() => new Set());
  for (let i = 0; i < pool.length; i++) {
    for (let j = 0; j < i; j++) {
      if (feasible([x, pool[i], pool[j]])) {
        edges[i].add(j);
        edges[j].add(i);
      }
    }
  }
  for (let i = 0; i < pool.length; i++) {
    for (const j of edges[i]) {
      if (j >= i) continue;
      for (const k of edges[j]) {
        if (k >= j || !edges[i].has(k)) continue;
        four++;
        // Another common neighbor would give five words including x.
        for (const l of edges[k]) assert(!edges[i].has(l) || !edges[j].has(l));
        const list = [x, pool[i], pool[j], pool[k]];
        if (list.some(w => w.length === 9)) continue;
        same++;
        if (!feasible(list)) short++;
        else if (identity("0213".repeat(13))) power++;
        else {
          assert(positive.some(identity), list.join(","));
          extra++;
        }
      }
    }
  }
}
console.log({tested, four, same, short, power, extra});
