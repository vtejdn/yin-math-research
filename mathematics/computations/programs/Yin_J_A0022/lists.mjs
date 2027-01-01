// Necessary identities for the first negative word at length eight.
// Lowercase a,b are the generators, uppercase A,B their inverses.
// No decision about unequal elements is inferred from an incomplete table.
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
  // A distinguished length-eight word can be normalized by independent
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

const eight = classes(8);
const positives = eight.filter(w => parity(w) === 0);
const first = eight.filter(w => parity(w) && leading(w));
const negatives = eight.concat(classes(9)).filter(w => parity(w) === 1);
const weight = w => w.length === 8 ? 48 : 18;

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
const plus0 = Uint8Array.from(names, w => parity(w) ? 100 : w.length);
const minus0 = Uint8Array.from(names, w => parity(w) ? w.length : 100);
const split = new Map();
for (const w of negatives) {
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
const plus = new Uint8Array(size);
const minus = new Uint8Array(size);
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
  plus.set(plus0);
  minus.set(minus0);
  pending.length = 0;
  for (const w of relations) pending.push(...split.get(w));
  for (let n = 0; n < pending.length; n += 2) {
    let i = root(pending[n]), j = root(pending[n+1]);
    if (i === j) continue;
    if (i > j) [i, j] = [j, i];
    // Distinct classes contain distinct reduced names.  Their comparison
    // gives a nonempty relation of length at most the sum of the lengths.
    if (plus[i] + plus[j] < 6 || minus[i] + minus[j] < 6 ||
        plus[i] + minus[j] < 8 || minus[i] + plus[j] < 8) return false;
    plus[i] = Math.min(plus[i], plus[j]);
    minus[i] = Math.min(minus[i], minus[j]);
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
  return true;
}

let starts = 0, pairs = 0, triples = 0, heavy = 0;
const bySize = [];
const rows = [];
for (const x of first) {
  if (!possible([x])) continue;
  ++starts;
  const pool = negatives.filter(y => x !== y && possible([x, y]));
  pairs += pool.length;
  const later = new Map(pool.map(y => [y, new Set()]));
  for (let j = 1; j < pool.length; ++j) {
    for (let i = 0; i < j; ++i) {
      if (possible([x, pool[i], pool[j]])) {
        later.get(pool[i]).add(pool[j]);
        ++triples;
      }
    }
  }

  function visit(chosen, remaining, value) {
    const n = chosen.length;
    bySize[n] = (bySize[n] ?? 0) + 1;
    if (value > 162) {
      ++heavy;
      const label = chosen.join(" ");
      if (!possible(chosen)) rows.push(label + "  short or periodic");
      else if (read("abAB".repeat(13)) === root(0))
        rows.push(label + "  commutator power");
      else {
        const pos = positives.find(w => read(w) === root(0));
        assert(pos && value - 48 <= 162, "unresolved list " + label);
        rows.push(label + "  positive " + pos);
      }
    }
    // Visit all cliques, even extensions of a list already tested.
    for (const y of remaining) {
      visit([...chosen, y], remaining.filter(z => later.get(y).has(z)),
            value + weight(y));
    }
  }
  visit([x], pool, weight(x));
}
console.log("negative classes", negatives.filter(w => w.length === 8).length,
            negatives.filter(w => w.length === 9).length);
console.log("leading, surviving, pairs, triples", first.length, starts, pairs, triples);
console.log("cliques by total size", bySize.slice(1).join(" "));
console.log("above 162", heavy);
console.log(rows.join("\n"));
