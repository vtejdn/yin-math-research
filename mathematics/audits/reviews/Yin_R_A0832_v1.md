---
author: Yin
---

# Independent review of finite tests and descent of common weights

## Finding

At 2026-12-20T06:06 UTC a separate agent acting for Yin made an initial independent review of the entire [statement](../../claims/Yin_C_A0875_v1.md#statement) and [argument](../../claims/Yin_C_A0875_v1.md#argument) in the revision registered at 2026-12-20T06:03 UTC.
The reviewer had no part in proof development and received the fixed claim, its necessary inputs, the applicable rules and the human scope before forming findings.
No proposer discussion, defense or earlier verdict on this claim was supplied or consulted.

The argument proves all three equivalences and the two directions of passage along unital normal trace-preserving inclusions.
In (1) the same \(w\) works for every affiliated \(a\) at the given \(q\) and \(v\).
The claim makes no assertion that descent preserves the constants in the finite tests.
This review makes no completion finding on [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Common compression and weight

In the rank split, the bounded summand is defined everywhere, so on the kernel of the error the sum acts by that summand.
The intersection with the singular subspace above its norm bound is zero, giving the stated trace inequality.
I checked the underlying dimension argument in [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) and the splitting in C869.
Multiplication by contractions preserves the norm bound and cannot increase either error rank.
This also gives the two-sided tail comparison for rank perturbations used at the end.

The complement of \(p_n\) has trace at most \(2^{1-n}\), so \(p_n\uparrow I\) by faithfulness and the positive coefficients give \(\ker w=\bigcap_n\ker p_n=\{0\}\).
Both projections in the mixed compression lie below \(e_{\max(n,m)}\), regardless of commutation among the original cuts.
The factor \(1+K_{\max(n,m)}\) in the denominator covers its bound.
The thresholds \(2^{-n-m}s\) sum to at most \(s\) on any finite set of pairs.
Integration therefore gives a summable bound \(\sum_{n,m}2^{-(n+m)q}\) for every \(q>0\), without a triangle inequality in \(L^q\).
For square sums converging in measure, the tail at \(s+\delta\) of the limit is at most the lower limit of the tails at \(s\).
Fatou and then monotone convergence give the same bound for the product.
Conversely the spectral cuts of the injective weight increase to \(I\) as \(\alpha\downarrow0\) and the two truncated inverses cost at most \(\alpha^{-2}\) in \(\|\cdot\|_q\).
A common projection immediately works for every finite list.

### Conditional expectation and injectivity

Each iterate bounded below by \(cI\), \(c>0\), gives \(I/2\le E((H_n+X)^{-1})\le I/c\) while \(H_n\le I\).
The first step and order preservation thus give boundedly invertible decreasing iterates, without assuming a common positive lower bound.
Bimodularity applied to \(H_n^{1/2}(H_n+X)^{-1}H_n^{1/2}\) gives the displayed identity for \(E R_{H_n}(X)\).
Its lower bound follows from \(H_{n+1}^{-1}\ge H_n^{-1}\).

Raising \(X\) to the floor \(bI\) decreases the resolvent by a positive contraction whose rank is at most \(\tau(1_{[0,b)}(X))\) by the inverse identity.
The new resolvent is at most \(H_n/b\).
Pairing with \(e=1_{\{0\}}(H)\in\mathcal M\) preserves the trace pairing through \(E\).
Normality gives \(\tau(eH_ne)\downarrow0\), even if \(e\) does not commute with the iterates.
Only then is \(b\) sent to zero, giving \(\gamma\tau(e)=0\) by injectivity of \(X\).
Thus the limit is a unit in the affiliated algebra.
The [inverse estimate](../../claims/Yin_C_A0869_v1.md#error-of-the-disk-cut) used by C872 controls the small singular subspace of a perturbation of \(I\), so inversion applies to both \(H_n\) and \(H_{n+1}\) at their common limit.
The right side tends in measure to \(\gamma I\).
On the left the resolvents are contractions, so measure convergence gives \(L^2\) convergence by splitting their difference at each positive threshold.
The \(L^2\) projection property of \(E\) now gives (2).

### Trace tails and unbounded products

The positive affiliated unit \(D=w^{-1}Xw^{-1}\) gives \(T=D(I+D)^{-1}\) with zero kernel.
Congruence preserves positivity even for an affiliated multiplier by factoring the positive element through its square root.
Thus \(T\le D\) yields \(wTw\le X\) and \(L^*L\le I\) in the stated order of factors.
This makes \(L\) bounded, and the cancellations in \(L(vav)L^*\) are identities in the affiliated algebra.

For \(Z=lZr\) the polar factors of \(T^{1/2}l,T^{1/2}r\) have initial projections \(l,r\) by injectivity.
They carry \(B=lBr\) to \(T^{1/2}ZT^{1/2}\) and their adjoints recover \(B\), giving equality of positive tails by contraction in both directions.
For \(h=l,r\) the trace of \(h-hTh\) is \(\gamma\tau(h)\) by (2).
It dominates half the trace discarded inside \(h\) at the cut \(1/2\).
The two terms \((l-l')Z\) and \(l'Z(r-r')\) therefore cost at most \(4\gamma N_z(s)\) in total rank, including the zero-support case.
The two inverse square roots on the retained corners have product of norms at most \(2\), taking the threshold \(4s\) to \(2s\).
The discarded bounded part \(z-Z\) then costs at most \(s\) after contraction, proving (3).

The left integral is \(4^{-q}J(4R)\ge4^{-q}J(R)\).
Since \(J(R)\le R^q\), subtraction of \(4\gamma J(R)=4^{-q}J(R)/2\) is legitimate before taking the limit.
The resulting constant is \(2\cdot4^q\) on the moments, with the case of infinite right side automatic.
Together with contraction by \(L\) this verifies (1).
Preservation of spectral distributions transports weights forward, and (1) transports the uniform bound back.

### Simultaneous tests

The tails of the finite subsets have the finite intersection property by taking unions, even when the full family is finite.
The ultralimit state on the bounded product is tracial and may have a null ideal.
In the GNS space right multiplication is bounded by the product norm by traciality, and the right orbit of the trace vector is dense.
Hence that vector separates the generated von Neumann algebra, where its state is normal and tracial by the vector state property and separate weak continuity, respectively.
Faithfulness of the two traces gives injectivity of the constant inclusion and equality of increasing projection suprema by trace comparison.
The resulting normal inclusion preserves spectral tails and extends to closed affiliated operations by truncation and continuity in measure.

At each tolerance, \(p\) depends only on the chosen family of projections and has complement trace at most \(\epsilon/2<\epsilon\).
For each fixed \(a\), the sets containing \(a\) form a tail.
The bounded truncations pass through the product representation by continuous calculus, and integrating the rank comparison on either side costs at most \(2R N_a(L)\) altogether for \(\min(t^q,R)\).
This goes to zero for fixed \(R\) before monotone convergence in \(R\).
The proof needs neither uniform truncation over \(a\) nor an intersection of infinitely many ultrafilter sets.
The weight construction in the extension and (1) then give a common projection in the original algebra.

### Sources and limits

I found the indicated sources sufficient for their uses.
I checked AP18, Anantharaman and Popa, *An introduction to II1 factors*, [Definition 9.1.1](../../literature/pdf/AP18.pdf#page=145), Theorem 9.1.2 and Remark 9.1.3, printed pp. 139–140.
The ambient algebra has a faithful normal tracial state and the smaller algebra is a von Neumann subalgebra, so I accept its positive bimodular trace-preserving expectation and \(L^2\) projection property.
The [GNS construction](../../literature/pdf/AP18.pdf#page=51) applies to the bounded product as a unital \(C^*\)-algebra.
C844 supplies the cyclic right action argument.
C873 supplies the truncation precedent for a countable group, with the arbitrary directed index and general exponent checked above.

I accept the [FK86 finite-trace interface](../literature/FK86/Yin_U001.md#measure-topology-interface) for closed products and measure convergence at its recorded scope.
I checked [BHL21, Proposition 5.7](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) against the [separability restriction](../../literature/pdf/BHL21--arxiv-v2.pdf#page=24) and the [sequential reduction](../literature/BHL21/Yin_U001.md#separability-in-the-applications).
The square root is needed only on a sequence of positive contractions and its limit, which lie in a countably generated subalgebra with separable tracial Hilbert space and unchanged spectral traces.
The corrected tail bound in the [source note](../literature/BHL21/Yin_U001.md#continuous-functions-in-measure) still tends to zero.
These are established inputs accepted for the indicated uses, without a full review of their original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C875 statement](../../claims/Yin_C_A0875_v1.md#statement) | All three conditions for any nonempty affiliated family and every fixed positive finite exponent, both directions under inclusions and the uniform inequality (1). |
| [Finding](#finding) | [C875 argument](../../claims/Yin_C_A0875_v1.md#argument) | Whole proof including the weight series, injectivity, conditional equation (2), tail comparison (3), truncated absorption and GNS limit for arbitrary families. |
| [Finding](#finding) | [C869](../../claims/Yin_C_A0869_v1.md#root-distributions-under-changes-of-coordinates) | Upper tails by a norm bound and a rank error. |
| [Finding](#finding) | [C868](../../claims/Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Measure operations and nested cutoffs for the mixed compressions. |
| [Finding](#finding) | [C872](../../claims/Yin_C_A0872_v1.md#tail-control-and-covariance) | Measure continuity of inversion at units and square roots on the sequence used. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 for the tracial inclusion and passage to the limit. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#which-germs-occur) | Tracial GNS construction and separation by the commuting cyclic right action. |
| [Finding](#finding) | [C873](../../claims/Yin_C_A0873_v1.md#from-finite-lists-to-the-group) | Earlier bounded truncation and rank comparison for individual unbounded group members. |
