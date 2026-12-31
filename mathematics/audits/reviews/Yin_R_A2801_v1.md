---
author: Yin
---

# Independent review of sparse row relations on a cyclic quotient

## Finding

At 2026-12-31T20:42 UTC I checked the entire statement and argument of [C2812 v1](../../claims/Yin_C_A2812_v1.md#statement) as an isolated agent outside proof development.
I received the fixed mathematics, the source passages identified below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, without prior assessments, reviews or development discussion.
I find (1) proved with the divisor \(e\) allowed to vary among generators.
The bound counts the terms of \(T\) before multiplication by \(S_e\).
This review establishes no determinant bound or Task completion.

### Annihilation and coefficient fields

I checked and accept [Hungerford, V.8.3(i), printed pp. 299–300](../../literature/pdf/Hun74.pdf#page=325), including the reduction argument on PDF pages 325–326.
For a prime \(p\nmid e\), distinct monic irreducible factors containing a primitive root and its \(p\)-th power would share a factor modulo \(p\), contradicting separability of \(t^e-1\) there.
Clearing negative powers preserves vanishing at nonzero roots, so rational irreducibility gives vanishing on the full product of primitive primary parts.

After each enlargement the product allows arbitrary values in the enlarged parts and primitive values in all others.
Fixing the other parts therefore gives every primitive root in the next part even though the resulting coefficients can be complex.
For \(\ell^\nu\Vert e\), a reduced multiple of the prime power sum has coefficients constant on each residue class modulo \(\ell^{\nu-1}\), since the multiplier has degree below \(\ell^{\nu-1}\).
Each nonzero class contributes \(\ell\) terms, impossible for \(\ell>K\).
For each remaining prime \(\ell\le K\) dividing \(e\), \(1-t^{e/\ell}\) vanishes precisely at those \(e\)-th roots whose \(\ell\)-part has order below \(\ell^\nu\).
Thus \(fq\) vanishes on all \(e\)-th roots while \(f(\chi)\ne0\), including the empty product for \(e=1\).

### Generation and uniformity

The fraction field of \(D\) and the residue field at every maximal ideal give admissible substitutions, so the rank hypothesis makes the \(r\)-minors generate the unit ideal separately at each \(\chi\).
Expansion along the appended column gives relations even for repeated columns.
For a kernel row \(v\) and a nonzero pivot minor \(\Delta\), each coordinate \(i\) of \(\Delta v\) outside the pivot rows cancels against the corresponding cofactor row with multiplier \(\pm v_i\).
Independence of the pivot rows forces the remainder to vanish, and a unit combination of minors recovers \(v\) over \(D\).
The empty minor gives coordinate generators at rank zero, full row rank gives zero kernel, and the argument includes \(b=0\).

Each of the \(r+1\) selected coordinates of \(U\) has at most \(r!B^r\) terms, so each entry of \(UX\) has at most \((r+1)!B^{r+1}\le K=a!B^a\) terms.
Collecting by free monomial and reducing exponents cannot increase this count.
The same \(f\) works for every such rational coefficient in every column and has at most \(2^K\) terms, giving exactly the asserted upper bound for \(T\) without a factor depending on the order or the number of columns.
Since \(e\mid m\), reduction modulo \(1-t^e\) is well defined and \(S_e(t)(1-t^e)=0\) in \(R\).
The resulting relation specializes to \((m/e)f(\chi)U(\chi)\) at the chosen character, with \((m/e)f(\chi)\ne0\).
The complex product ring has projections onto individual components by multiplication by idempotents, so simultaneous generation needs no common rank.
Fixing the finite monomial supports of a complex representation leaves a finite rational linear system because all lifted rows are rational.
Elimination therefore gives generation over \(R\).

### Source correction

I confirmed that the final specialization of [Lam and Leung, arXiv v1, Theorem 2.2](../../literature/pdf/LL00--arxiv-v1.pdf#page=4) and the [corresponding equality on p. 5](../../literature/pdf/LL00--arxiv-v1.pdf#page=5) incorrectly restrict the ideal to integer multiples when \(\nu>1\).
Monic division gives the full integral ideal, whose \(\ell^{\nu-1}\) distinct coset sums are independent by disjoint support, including the two translates at order four.
The proof of (2) uses the geometric sum directly and avoids the incorrect equality.
In [C800 v1](../../claims/Yin_C_A0800_v1.md), lines 107–118, the additive group of the generated ring is free abelian of positive finite rank, so its reduction modulo \(p\) is nonzero.
In a residue field every \(p\)-power root becomes one, so divisibility of the number of summands follows independently.
I checked only this arithmetic implication in C800 and the cited source passages, without assessing the journal edition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2812_v1.md#statement) | All rank hypotheses, divisor choices, module generation and the bound on the support of \(T\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2812_v1.md#argument) | Entire proof, including rational and complex coefficient steps, every character component, descent and the preprint correction. |
