// Complete local tests when the first negative word has length seven.
// Uppercase A,B stand for the generators, lowercase a,b for their inverses.
// Word generation and finite path identifications adapted from J22 lists.mjs.
import assert from "node:assert/strict";

const alphabet = "aAbB";
const inverseLetter = c => alphabet[alphabet.indexOf(c) ^ 1];
const inverse = w => [...w].reverse().map(inverseLetter).join("");
const parity = w => [...w].filter(c => c === "b" || c === "B").length % 2;
const rotations = w => [...w].map((_, i) => w.slice(i) + w.slice(0, i));
const readings = w => rotations(w).concat(rotations(inverse(w)));
const canonical = w => readings(w).sort()[0];

function primitive(w) {
  for (let d = 1; d < w.length; ++d)
    if (w.length % d === 0 && w.slice(0, d).repeat(w.length / d) === w)
      return false;
  return true;
}

function leading(w) {
  // A distinguished length-seven word can be normalized by independent
  // inversions of the two generators, without exchanging the signs.
  for (let mask = 1; mask < 4; ++mask) {
    const changed = [...w].map(c => {
      const index = alphabet.indexOf(c);
      return mask & (1 << (index >> 1)) ? inverseLetter(c) : c;
    }).join("");
    if (canonical(changed) < w) return false;
  }
  return true;
}

function classes(n) {
  const result = [];
  function visit(w) {
    if (w.length < n) {
      for (const c of alphabet)
        if (!w.endsWith(inverseLetter(c))) visit(w + c);
      return;
    }
    const b = [...w].filter(c => c === "b" || c === "B").length;
    if (b < 2 || n - b < 2 || w[0] === inverseLetter(w.at(-1))) return;
    if (!primitive(w) || w !== canonical(w)) return;
    assert.equal(new Set(readings(w)).size, 2 * n);
    result.push(w);
  }
  visit("");
  return result.sort();
}

const grouped = [6, 7, 8, 9].map(classes);
const allowed = grouped.flat();
const first = grouped[1].filter(w => parity(w) && leading(w));
console.log("Class sizes", grouped.map(g => g.length), "starts", first.length);

const radius = 7;
const names = [""];
for (const w of names) {
  if (w.length === radius) continue;
  for (const c of alphabet)
    if (!w.endsWith(inverseLetter(c))) names.push(w + c);
}
const number = new Map(names.map((w, i) => [w, i]));
const size = names.length;
assert.equal(size, 4373);
assert.equal(number.size, size);

// At row i use four right extensions, four left extensions and inversion.
// A missing extension has value -1.  No lookup uses word-problem answers.
const base = new Int32Array(9 * size);
for (let i = 0; i < size; ++i) {
  const w = names[i];
  for (let k = 0; k < 4; ++k) {
    const c = alphabet[k], d = inverseLetter(c);
    const right = w.endsWith(d) ? w.slice(0, -1) : w + c;
    const left = w.startsWith(d) ? w.slice(1) : c + w;
    base[9*i+k] = number.get(right) ?? -1;
    base[9*i+4+k] = number.get(left) ?? -1;
  }
  base[9*i+8] = number.get(inverse(w));
}
// Names are numbered by increasing length.  The least index in a class
// thus always supplies a shortest name, regardless of sign.
const split = new Map();
for (const w of allowed) {
  const pairs = [];
  for (const t of readings(w)) {
    const m = Math.floor(t.length / 2);
    const i = number.get(t.slice(0, m));
    const j = number.get(inverse(t.slice(m)));
    assert(i !== undefined && j !== undefined);
    pairs.push(i, j);
  }
  split.set(w, pairs);
}

const parent = new Int32Array(size);
const step = new Int32Array(base.length);
const pending = [];

function root(i) {
  while (parent[i] !== -1) i = parent[i];
  return i;
}

function read(w) {
  let i = root(0);
  for (const c of w) {
    const j = step[9*i+alphabet.indexOf(c)];
    if (j === -1) return -1;
    i = root(j);
  }
  return i;
}

function possible(relations) {
  parent.fill(-1);
  step.set(base);
  pending.length = 0;
  for (const w of relations) pending.push(...split.get(w));
  for (let n = 0; n < pending.length; n += 2) {
    let i = root(pending[n]), j = root(pending[n+1]);
    if (i === j) continue;
    if (i > j) [i, j] = [j, i];
    // Distinct classes contain distinct reduced names.  Their comparison
    // gives a nonempty relation of length at most the sum of the lengths.
    if (names[i].length + names[j].length < 6) return false;
    parent[j] = i;
    for (let k = 0; k < 9; ++k) {
      const x = step[9*i+k], y = step[9*j+k];
      if (x === -1) step[9*i+k] = y;
      else if (y !== -1 && x !== y) pending.push(x, y);
    }
  }
  // An orbit starting at the identity cannot repeat for either generator.
  for (const k of [0, 2]) {
    const seen = new Set();
    let i = root(0);
    while (true) {
      if (seen.has(i)) return false;
      seen.add(i);
      const j = step[9*i+k];
      if (j === -1) break;
      i = root(j);
    }
  }
  for (const w of ["abAB", "ab", "aB"]) {
    for (let k = 1; k <= 32; ++k) {
      const j = read(w.repeat(k));
      if (j === -1) break;
      if (j === root(0)) return false;
    }
  }
  return true;
}

// The upper triangle on all freely reduced words through radius four.
// Store terms according to the identity that contributes them.
function reduceCyclic(w) {
  let s = "";
  for (const c of w)
    s = s.endsWith(inverseLetter(c)) ? s.slice(0, -1) : s + c;
  while (s.length > 1 && s[0] === inverseLetter(s.at(-1)))
    s = s.slice(1, -1);
  return s;
}

const n = names.filter(w => w.length <= 4).length;
assert.equal(n, 161);
const terms = new Map(["", ...allowed].map(w => [w, []]));
for (let i = 0; i < n; ++i) {
  for (let j = i; j < n; ++j) {
    for (const c of ["", ...alphabet]) {
      const t = reduceCyclic(names[i] + c + inverse(names[j]));
      if (t && t.length < 6) continue;
      const key = t ? canonical(t) : "";
      // Excluded words cannot be relations by the hypotheses.
      if (terms.has(key)) terms.get(key).push([n*i + j, c]);
    }
  }
}

function matrix(words, alpha) {
  const M = new Int16Array(n*n);
  for (const w of ["", ...words]) {
    for (const [k, c] of terms.get(w))
      M[k] += c === "" ? 3 : c.toUpperCase() === "B" ? 1 : -alpha;
  }
  return M;
}

// Elimination proposes a vector only.  The integer matrix M is untouched.
function negative(M) {
  const S = Float64Array.from(M);
  const x = new Float64Array(n);
  const used = new Uint8Array(n);
  function confirm(k) {
    for (let i = k - 1; i >= 0; --i) {
      if (!used[i]) continue;
      let sum = 0;
      for (let j = i + 1; j < n; ++j) sum += S[n*i+j] * x[j];
      x[i] = -sum / S[n*i+i];
    }
    const scale = 1e9 / Math.max(...x.map(Math.abs));
    const y = Array.from(x, v => BigInt(Math.round(v * scale)));
    let q = 0n;
    for (let i = 0; i < n; ++i) {
      for (let j = i; j < n; ++j) {
        const c = M[n*i+j];
        if (c) q += BigInt(c) * y[i] * y[j] * (i === j ? 1n : 2n);
      }
    }
    assert(q < 0n, "Uncertified vector");
    return true;
  }
  for (let k = 0; k < n; ++k) {
    const d = S[n*k+k];
    if (d < -1e-7) {
      x[k] = 1;
      return confirm(k);
    }
    if (d <= 1e-7) {
      for (let j = k + 1; j < n; ++j) {
        const c = S[n*k+j];
        if (Math.abs(c) <= 1e-5) continue;
        x[k] = 1;
        x[j] = -c / (1 + Math.abs(S[n*j+j]));
        return confirm(k);
      }
      continue;
    }
    used[k] = 1;
    for (let i = k + 1; i < n; ++i) {
      const factor = S[n*k+i] / d;
      if (!factor) continue;
      for (let j = i; j < n; ++j) S[n*i+j] -= factor * S[n*k+j];
    }
  }
  return false;
}

let viable = 0, calls = 0, lists = 0, earlier = 0, rejected = 0;
const left = [];
for (const x of first) {
  if (!possible([x])) continue;
  ++viable;
  const pool = allowed.filter(w => w !== x && possible([x, w]));
  const seen = new Set();
  function extend(required) {
    ++calls;
    if (!possible(required)) return;
    const forced = pool.filter(w => required.includes(w) || read(w) === root(0));
    const key = forced.join(" ");
    if (seen.has(key)) return;
    seen.add(key);
    ++lists;
    const words = [x, ...forced];
    for (const alpha of [1, -1]) {
      if (alpha === 1 && words.some(w => w.length === 6 && parity(w))) {
        ++earlier;
      } else if (negative(matrix(words, alpha))) {
        ++rejected;
      } else {
        left.push([alpha, ...words]);
      }
    }
    // A negative vector tests only this exact list, never an extension.
    for (const w of pool)
      if (!forced.includes(w)) extend([...words, w]);
  }
  extend([x]);
}
assert.equal(earlier + rejected + left.length, 2 * lists);
console.log("Viable starts", viable, "calls", calls, "lists", lists);
console.log("Earlier negative", earlier, "negative vectors", rejected, "left", left.length);
for (const row of left) console.log(row.join(" "));
