---
author: Yin
---

# Unequal side lengths at spectral equality

## Finding

At 2026-12-16T18:35 UTC a separate agent who took no part in developing the proof independently checked the whole [initial claim](../../claims/Yin_C_A0818_v1.md#decision-initial) at Git blob `c019ecc90f167336a20a03e9a368c2b21ce19851`.
The reviewer formed and reported the first findings from the statement, argument and necessary mathematics before reading assessment conclusions, without proposer discussion or prior reviews.
The proof establishes all the stated necessary conditions for unequal sizes.
It makes no realizability assertion, including for the cases \(k=2,3\) where it gives no further upper bound on \(t\).

For a walk on \(s\) labels the matrix of squared distances of the Gram vectors is \(2sR\).
This gives precisely the stated parts and makes the multiplicities constant between parts.
Column counts are at most \(2m/n<2\), so the column degree is \(m\) and every part has size \(n-m\).
Singleton parts would give centered eigenvalue \(-1/(n-1)\).
For \(k\ge4\) the analogous row bound gives multiplicities one and two across parts.
I checked (5) by counting the extra neighbors and restricting the Gram matrix to one representative per part.
Two components would give two disjoint positive directions for \(D-I\) with zero mixed term, contradicting its nonpositivity on vectors of sum zero.
The neighbor norm estimate reduces to \(d(k-1)(k-4)\le k(k-1)\) for \(d>0\).
Some vertex has degree at least two by the positive increment \(t\) in (5), giving \(k\le8\).

The displayed trigonometric vectors have sum zero and exclude exactly the indicated long paths and cycles.
The path endpoint conditions give \(x=2t\), \(x=t\), or \(0<x<t\) for three, four or five vertices, with totals \(7t,6t,6t\).
The recurrence on cycles repeats after six steps, and period five forces constant size \(t\).
Equality in the degree bound gives neighbor sums \(-2z_i\) at \((k,d)=(6,3)\) and \(-3z_i\) at \((5,5)\), hence the respective nonneighbor counts one and two.
In the cubic case the six vertices at distance two form a cycle, and uniqueness of a common neighbor forces the two children of each first neighbor to be opposite.
For \(k=4\) uniqueness of the third vertex on a triangle makes the common neighbors of a nonedge independent.
Their vector sum has squared norm \(c(c+3)/4\), giving \(c\le5\).
The \(t+1\) neighbors and \(2t-2\) other possible endpoints exhaust the two-step count, forcing both bounds to be attained when \(t=9\).

I checked the implication in [C795 (4)](../../claims/Yin_C_A0795_v1.md#statement) through the vanishing of both centered upper eigenvalues.
The normalized supports generate an infinite countable amenable subgroup, and taking adjoints in reverse order exchanges the walks and preserves minimality.
The real grading consequence of [C103 (2)](../../claims/Yin_C_A0103_v1.md#statement) also follows directly since the maximizing rows and columns of a grading give a rectangle closed under mates and hence a zero product.
I checked the limiting lists, equality of the conditional norm bounds and the resulting constant norms in (10).
If the largest centered row eigenvalue were negative, all row pairs would be adjacent and (9) would force a common off-diagonal inner product, giving \(\mu_A=-1/(m-1)\).
The two-row case contradicts torsion-freeness, so \(m/(m-1)\) cannot be a rational eigenvalue of the integral column count matrix.
This application needs neither the second Gram construction nor the kernel dimension bound.

I verified the statements and applications of [BHV08, Corollary G.3.4](../../literature/pdf/BHV08--draft-2007.pdf#page=463) and [Theorem G.5.1](../../literature/pdf/BHV08--draft-2007.pdf#page=472) for discrete subgroups and finite Følner tests and [AP18, §2.2](../../literature/pdf/AP18.pdf#page=37) for the bounded positive operator \(\mathcal L^*\mathcal L\).
I did not audit their original proofs.
For attribution I checked Brouwer and Haemers, *Spectra of Graphs* (1 February 2011), [§§1.4.3–4](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=19) for the cycle and path spectra and [§9.1.7, p. 117](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=127) immediately after Theorem 9.1.5 for uniqueness at parameters \((10,3,0,1)\).
The claim supplies its own calculations for both steps.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0818_v1.md#statement) | All hypotheses, unequal size bound, graph restrictions (1)–(3) and the application at equality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0818_v1.md#argument) | Entire proof from the two Gram matrices through the complete row case, including endpoints and equality cases. |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Part 3 through the first conclusion of (4) for normalized minimal complex zero products with pair fibers. |
