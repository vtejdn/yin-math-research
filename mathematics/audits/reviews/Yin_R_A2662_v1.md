---
author: Yin
---

# Independent review of the Gram matrix tests for a scaled interchange

## Finding

At 2026-12-31T05:23 UTC I independently checked the full [statement](../../claims/Yin_C_A2679_v1.md#statement) and [argument](../../claims/Yin_C_A2679_v1.md#argument) of C2679 v1 as a separate agent who took no part in their development.
I used the specified mathematical texts, the original Coste passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior findings or development discussion.
I find the argument valid for all the stated conclusions.
These are obstructions to a scaled interchange and give no decision on the individual or uniform determinant bounds in the contract.

### The two lower bounds

For \(j=\max(m,n)\), left multiplication by \(X^{j-m}\) and right multiplication by \(Y^{j-n}\) give the required nonvanishing of \(X^mY^n\) from (1).
The positive map \(H\mapsto XHX^*\) sends \(T_n\) below \(|\lambda|^{2n}\|X\|^2 C_n T_n\), since \(XY^n=\lambda^n Z^n X\).
Its \(m\)-fold iterate yields (6) even without nonvanishing.
For the algebraic case I checked the [coefficient bound in C2341 v1](../../claims/Yin_C_A2341_v1.md#finite-arithmetic-under-repeated-squaring) with length \(m+n\).
In fixed field degree, the exponential path count and common denominator give an exponential upper bound on the multiplication matrix norm and an inverse exponential lower bound on its nonzero determinant.
The chosen coefficient is an eigenvalue and a convolution matrix element, so the lower bound applies to the operator norm.
For the other case, the image of the indicated spectral subspace of \(|Y^n|\) is closed and has trace dimension greater than \(k-\epsilon\).
Its projection to the complement of the high spectral subspace of \(|X^m|\) has a nonzero kernel by the trace dimension inequality.
A unit preimage in the input subspace gives the bound \(a_n r^m\) along the specified subsequence.
Taking \(m\)-th roots with \(n\) fixed gives (3) with \(c=e^{-2C}/\|X\|^2\) and \(c=r^2/\|X\|^2\), respectively.

### Simultaneous certificates

The real and imaginary parts of the field generators suffice for every certificate after adjoining \(i\).
At algebraically independent coordinates each successive minimal polynomial stays irreducible over the image of the preceding field.
The real branches and the fixed image of \(i\) therefore preserve conjugation and all the coefficient identities at once.
Compression from each overgroup to \(\ell^2(K)^k\) preserves the positive comparison.
With \(m=n\) this gives the bound \(M^{2n}q^{n^2}\) on a dense subset of one box, without any estimate on certificate denominators or any assumption of specialized injectivity.

For a nonzero original coefficient the cleared multiplication matrix has fixed size, degree \(O(n)\) and norm at most exponential on that box.
Its determinant is a nonzero integer polynomial.
Evaluation of the power basis gives a nonzero left eigenvector with eigenvalue bounded in modulus by \(\sup |d|^{2n}M^{2n}q^{n^2}\), while the other eigenvalues grow at most exponentially.
Continuity extends the determinant bound to the entire box.
A grid of common denominator \(O(n)\) with more points per axis than the degree detects a nonzero value of modulus at least \(\exp(-O(n\log(n+1)))\), or at least one for an empty transcendence basis.
This contradicts the upper bound along any unbounded set.
Taking \(t=1\) and zero certificates includes equality of the Grams.
The [fixed denominator calculation in C2475 v1](../../claims/Yin_C_A2475_v1.md#the-two-spaces-of-leading-powers) serves only as a comparison.

### Effectivity and source use

With the summed trace, \(\mathrm t(D_jD_j^*)\) is the sum of squared moduli of collected coefficients.
The bound \(kB^{2j}\) limits both their number and each squared modulus for Gaussian integers, and hence also the number of nonempty columns.
Every actual instance induces the finite word answers via the kernel of the free group map sending each slot to its label, as in the [encoding in C2341 v1](../../claims/Yin_C_A2341_v1.md#the-tree-calculation-and-effectivity).
After the finite choices, all tests are rational polynomial conditions, including nonvanishing and the optional norm bound using nonnegative auxiliary roots.

I checked [Coste, October 2002](../../literature/pdf/Cos00--october-2002.pdf), PDF pages 12–18 and 29.
I accept Theorem 1.9, its following rational coefficient remark and the general systems reduction in §1.3.4 for this use.
Repeated elimination on the finite disjunctions ends in decidable rational sign tests without bounds on the variables.
Theorem 2.6 confirms semialgebraicity, while the algorithm and rational coefficients come from the earlier passages.
I found no missing source input in this application and did not re-audit the underlying root counting theory.

The stabilized Boolean answers define a normal subgroup, and eventual vanishing in the fixed real slots defines a prime ideal because every polynomial has stabilized zero status.
For each fixed power, the partition and all its collected coefficient tests thus pass to the quotient group and the residue domain.
In the fraction field, the finite tower of minimal polynomials has nonzero derivatives at the slot classes.
After clearing denominators, all its equations, denominator tests and derivative tests hold at one sufficiently late witness.
The strict scalar conditions hold on a neighborhood of that witness, however small.
Choosing algebraically independent coordinates there and following the simple real roots embeds the field, preserving every required nonvanishing condition.
With no independent slots the same tower embeds using the witness roots directly.
The bound on \(Y\) has already supplied finite certificate choices and plays no role in the contradiction to part 1.
Thus both searches halt, with no uniform separation from the scalar boundary required.

### Rank and automorphisms

For at most \(d\ge1\) collected terms the summed trace gives \(\|W\|^2\le d\,\mathrm t(W^*W)\le d\,\operatorname{rk}(W)\|W\|^2\), so rank below \(1/d\) forces zero.
Failure of (4) forces all the differences to vanish by the term bound \(2b^{2N}\), while successive multiplication loses at most \(j(\nu(X)+\nu(Y))<k\) dimensions through \(N\).
This contradicts the equality horizon.

The right cosets of \(G\) give copies of its regular representation, and the group factors preserve injectivity and term counts.
Substitution gives \(XY=\lambda a^{-1}b_0aQa^{-1}b_0Pb_0^{-1}=\lambda c_0YX\).
Adjoints remain injective by equality of the two support traces in the finite algebra.
Rank is subadditive and cannot increase under left or right multiplication.
For \(|\lambda|<1\) the recursion therefore bounds the rank of the difference by the sum of commutator ranks for the output Grams through \(j\).
For \(|\lambda|>1\) the triple \(X^*,Z^*,Y^*\) has multiplier \(1/\bar\lambda\) and the corresponding bound uses the input Grams from \(0\) through \(j-1\).
The index zero term vanishes.
In either case rank at least \(\delta\) forces a positive index with commutator rank at least \(\delta/N\), excluding \(c_0=e\) and hence commuting automorphisms.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2679_v1.md#statement) | All hypotheses and conclusions, including varying overgroups, both uniform searches and both modulus regimes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2679_v1.md#argument) | Whole proof, coefficient and source inputs, specialization, finite search, rank estimates and semidirect product application. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_A2341_v1.md#finite-arithmetic-under-repeated-squaring) | Power bases, simple real roots and the exponential coefficient bound at length \(m+n\). |
| [Finding](#finding) | [Word tests](../../claims/Yin_C_A2341_v1.md#the-tree-calculation-and-effectivity) | Finite lists of word tests in arbitrary quotients and countable normal subgroup constraints only. |
