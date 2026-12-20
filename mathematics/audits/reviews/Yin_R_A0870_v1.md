---
author: Yin
---

# Weak containment of the regular free pair and the two markings

## Finding

At 2026-12-20T09:16 UTC I independently checked the full statement and argument of [C913](../../claims/Yin_C_A0913_v1.md#statement) as registered at 2026-12-20T09:13 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the claim, its mathematical inputs and the relevant Task scopes without proposer discussions, defenses or prior verdicts on C913.
I then compared the review records of the dependencies at the uses below.

The proof establishes (1), the pointwise separation of all the indicated competitors and the assertions for both choices of marks.
I found no unresolved mathematical step.
The conclusion concerns representations and the indicated tracial realizations.
It gives no general integrality conclusion for regular kernel dimensions in [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
Task completion, including [A0009](../../tasks/Yin_T_A0009_v1.md#contract), lies outside this review.

### Common prefixes and the fixed witness

For a reduced word of length at most \(m\) containing a \(v^{\pm1}\), remove its initial and terminal \(u\)-powers, allowing either to be empty.
Conjugation by \(u^{m+1}\) leaves a strictly positive initial exponent and a strictly negative final one.
A nontrivial pure \(u\)-power survives unchanged.
The two outer \(v\)-powers therefore survive in both cases and meet the prescribed ends of \(t,t^{-1}\) without cancellation.
Only an input starting with \(t\) can remove the entire suffix.
Thus for the conjugate \(B_t\) of \(\lambda(x)\) the range of \(B_t(I-E_t)\) lies in \(E_t\ell^2(F)\) for the entire support at once.
For \(L=2^n\) and a unit vector, orthogonality bounds the squared norm of the sum of those outputs by \(L\|\lambda(x)\|^2\).
On the other pieces \(\sum_t\|E_t\xi\|\le\sqrt L\) for a unit vector \(\xi\).
This gives (2) with the operator norm of the polynomial, including the trivial zero case.

Failure in the stated direction gives \(\|\pi(y)\|<b<\|\lambda(y)\|\) for \(y=p^*p\).
The nonzero upper spectral projection has regular trace \(\delta>0\), so the normalized power has norm at most \(\delta^{-1}(\|\pi(y)\|/b)^k\) at \(\pi\).
Fixing \(k\) first makes the regular norm of the centered power a fixed finite number for (2).
Conjugate averaging preserves the small upper bound at \(\pi\), and rounding with coefficient error below \(1/20\) in \(\ell^1\) works in both representations.

### Rational arithmetic and rates

A positive integer upper bound for the squared sum of the absolute real and imaginary parts works for both \(r\) and \(\bar r\), even at zero.
Thus \(S\) and \(\bar S\) are positive contractions.
Coefficient conjugation fixes the symmetrized product, and taking its square gives positivity since the two orders are adjoints.
Under (3) the regular lower bound for \(r^*r\) is \(0.9^2 I\).
Conjugation in the regular basis transfers the error \(e^{-8(0.9)^2}<0.01\) to \(\bar S\).
The symmetrized product is therefore at least \(0.98I\) there.
At \(\pi\), the bound \(1-(1-t)^{8M}\le8Mt\) gives norm at most \(0.08\) for \(S\), and contractivity suffices for \(\bar S\).
Squaring yields (5) without any reality assumption on \(\pi\).

In the lower binomial tail bound for \(1-f_d\), even the tie has at least \(d/2\) factors of \(1-t\).
The opposite tail has at least \(d/2\) factors of \(t\), giving the two errors \(2^{-d/2}\).
Only \(2^j\le n\) need be considered.
All lengths and the coefficient at the identity in (6) are computed by finite free reduction over rational coefficients.
The witness index eventually meets the degree cutoff, and then its squared regular error is at most \(2^{-d}\le2^{-2(j+4)}\).

Telescoping \(I-Z_n\) gives a sum in which each \(I-H_{j,n}\) is multiplied on the left by the preceding contractions.
The sum of their regular \(L^2\) bounds is at most \(1/16\), hence \(t_n\ge(15/16)^2\), also for the empty product.
At \(\pi\) the factors on either side of the witness are contractions, so \(\|\pi(A_n)\|\le2\cdot2^{-d_{j,n}}\) eventually.
Averaging and applying \(2t-t^2\) preserve the required bounds on \([0,2]\), with \(4\cdot2^{-d_{j,n}}\le8\cdot2^{-n2^{-j}/l_j}\).
A larger constant absorbs the finite initial segment.
In the regular representation \(A_n-I\) is centered of norm at most one, so (2) and \(I-P_n=(I-Y_n)^2\) give the squared error in (1).
The norm inequality passes the lower bound to every \(\pi\) weakly containing \(\lambda\).
In a direct sum with a failing summand the distance to the identity tends to one on that summand.
The length budget follows from \(\deg f_d\le d\), \(\sum_j d_{j,n}l_j\le n\), doubling for \(Z_n^*Z_n\), adding \(2(n+1+4n+2)\) for conjugation and doubling again for the square.

### The two realizations and inverse letters

In [C833](../../claims/Yin_C_A0833_v1.md#a-small-change-in-the-original-von-neumann-algebra) Haar absorption gives a free Haar partner \(uW^*\) of \(v\).
Applying the sector map preserves freeness from \(v\).
Rotation through all \(q\)-th roots kills the first moment and preserves the \(q\)-th moment \(c_q>0\) for every \(q\ge2\).
On the alternating centered tensor spaces, multiplying a word outside the initial \(v^j\) space by \(v^{-j}\) either inserts a first letter or changes its exponent from \(m\ne j\) to \(m-j\ne0\).
This includes insertion on the constant vector.
The centered \(d\) and then \(v^j\) give an output in the initial \(v^j\) space.
The two orthogonality bounds give \(2\|d\|/\sqrt l\), and faithfulness identifies this norm estimate with the one in the original algebra.
After subtracting \(c_qI\), the regular norms tend to \(c_q\) and the competing norms to zero.
For fixed \(l\) the geometric expansion with \(\alpha<1\) permits the same group-polynomial approximation on both sides, so this contradicts exactly \(\lambda\prec\pi\).

The extension in [C834](../../claims/Yin_C_A0834_v1.md#transport-from-the-free-pair) uses this pair, and right cosets give copies of \(\lambda\) on restriction of the regular representation.
For fixed \(n\), telescoping each word of \(P_n\) costs at most its length times \(2\pi/q\) before multiplication by its coefficient.
Taking \(q\) large at fixed \(n\) therefore rules out uniform decay.
The affine linear parts invert the opposite squared translations, so the two six-letter blocks of \(w\) give \(a^{-4}b^2\) and \(b^{-4}a^2\).
The translations commute, giving \(ab^2w=a^{-1}\) in fifteen letters and hence each required inverse in seventeen letters.

For two marks, \(Wv^j\) has strictly positive frequencies for \(j\ge0\), including consecutive occurrences of \(U\).
Cyclic rotation thus gives alternating centered factors for every positive word containing \(U\), while pure positive powers of \(v\) are centered as well.
The common constant coefficient cannot converge to both traces under \(L^1\) convergence.
For measure convergence the Haar marginals allow one approximant for both inverses in every realization.
The corrected factors have norm at most two for \(\eta\le1\), so the total norm error is bounded by \(\eta\sum_w |a_w||w|2^{|w|}\) for \(P_n=\sum_w a_w w\).
Each term in the telescoping expansion restoring the exceptional parts has rank at most \(\eta\) even after multiplication on either side, by the support trace bounds.
The sum costs at most the number of inverse occurrences times \(\eta\).
On its kernel the norm bound remains, so both errors can be made smaller than \(1/n\) independently of the pair.

### Source scope

I checked the unchanged inputs against [R787](Yin_R_A0787_v1.md#finding), [R788](Yin_R_A0788_v1.md#finding), [R838](Yin_R_A0838_v1.md#finding) and [R866](Yin_R_A0866_v1.md#finding) at the scopes below.
The orthogonality argument in C834 is reused directly, with the common prefix verified above.
For C881 the [Runge statement](../literature/GW25/Yin_U001.md#gw25-u001) applies to separated closed rectangles with connected complement and locally constant holomorphic extensions.
The discarded Haar mass can be arbitrarily small and coefficient rounding is uniform on the retained compact set.
The kernel estimate matches the [finite trace measure neighborhoods](../literature/FK86/Yin_U001.md#measure-topology-interface).
I found no unresolved source use and accepted the recorded external statements without rechecking their original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0913_v1.md#statement) | All nonzero unitary representations, the effective sequence and bounds, both example families, nonuniformity and both markings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0913_v1.md#argument) | Whole proof including (2)–(7), arithmetic and degree estimates, both weak containment cases, the direct sum, the positive substitutions and both tracial limits. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Haar marginals, rotated moment, free transport, equivariance and the perturbation bound at every indicated parameter. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Group relations, restrictions, transport and the orthogonal input and output estimates. |
| [Finding](#finding) | [C881](../../claims/Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable Haar approximation in measure with rational complex coefficients. |
| [Finding](#finding) | [C909](../../claims/Yin_C_A0909_v1.md#replacing-the-inverse-letters) | Finite word norm and rank bounds with marginal density one. |
| [Finding](#finding) | [GW25](../literature/GW25/Yin_U001.md#gw25-u001) | Polynomial Runge theorem, published Theorem 2 and preprint Theorem 2.1, at the scalar approximation step. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Tracial measure neighborhoods in Sections 1.4–1.5. |
