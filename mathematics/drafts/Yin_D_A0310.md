---
author: Yin
---

# Can a finite change of the path states always restore the grading of D309?

On 31 December 2026 UTC I continued A0006 v2 on S49.
The delegated argument D309 excludes pairs, and allows finite splitting of the states whenever the paths in each cancelling part can be assigned equal costs increasing around every cycle.
Here is a test of the first multiplicity left by that result.

## Three branches

Take three copies of the free group on \(a,b,c\).
In each branch use all words \(a^n b c^m\), \(n,m\ge0\), with weight \(2^{-(n+m+3)}\) and sign respectively positive, negative, positive.
The two extra steps are entrance and exit with identity label.
Use sequences \(n_j,m_j\) starting above four and increasing by at least three, and \(d_j\in\{0,1\}\).
Choose the triples so that every residue pair for every modulus occurs infinitely often for each value of \(d_j\).
This is possible by listing the requirements repeatedly and choosing large representatives successively.

In the first two free groups identify the lists of words at
\[
             (n_j+d_j,m_j)\qquad\text{and}\qquad(n_j,m_j)
\]
respectively by an amalgam.
For \(d_j=1\) identify that element also with the word at \((n_j+1,m_j)\) in the third group by a second amalgam.
In each list, the left exponents are distinct and the right exponents are distinct.
In a reduced word in list members and inverses every middle letter \(b^{\pm1}\) survives, since consecutive opposite signs give a nonzero difference of exponents.
Thus these are free bases and no other positive word of the displayed shape is in the corresponding subgroup.
Normal forms imply that the only collisions are the indicated pairs and triples.
All of them have total weight zero.
Every other word survives and the words with both exponents at most one already generate the three vertex groups.

## State splitting

For any finite deterministic device whose transitions assign real costs to individual steps, including initial and final costs, the cost on a branch is an affine function of \(n,m\) at large values in each residue pair modulo some common positive integer.
If all cycles have positive cost, its slope in the first variable is positive.
Even if the slope requirement is replaced by finiteness of every cost sublevel, it is positive.
The pair equalities therefore give, eventually on every residue pair, equality of the first and second cost functions on \(n,m\).
For this implication choose a richer list of exponents, containing arbitrarily late triples of noncollinear pairs in each residue class with each bit.
It suffices instead to take \(m_j\ge n_j^2\).
A nonzero affine difference cannot vanish along that sequence.
The triples force equality of the first cost at \(n+1,m\) with the second cost at \(n,m\) by the same reasoning.
This contradicts growth in the first variable.
The example only obstructs a proof by grading.
It has finite generation of its actual surviving subgroup, and the total path weight is absolutely summable.
