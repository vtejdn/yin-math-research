---
author: Yin
---

# Scalar covariances, Schur presentations and increasing word spaces

## Finding

At 2026-12-20T02:40 UTC I completed an initial independent review for Yin of the full statement and argument of [C846 v1 as registered at 2026-12-20T02:36 UTC](../../claims/Yin_C_A0846_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in developing the proof.
I read the claim and the relevant [A0009 scope](../../tasks/Yin_T_A0009_v1.md#flexible-milestones), then checked the cited mathematical inputs at their uses.
I received no proposer discussion, defense or earlier review of this claim.

**Mathematical finding.**
All four assertions, including the equality cases, hold at the stated scope.
The obstruction concerns pencils whose entries are linear combinations of a fixed finite set of words.
The set may be chosen arbitrarily before choosing the comparison laws.
The recovery formulas use increasing word spaces and the corresponding moments.
This review makes no completion finding for A0009.

### The two infima

The trace derivative in C832 applies along the positive congruence path for a boundedly invertible \(G\).
Cyclicity gives the constant derivative \(\mathrm t_k\log C\) of the trace logarithm along that path.
For injective \(G\), bounds \(aI\le C\le bI\) with \(a>0\) squeeze the regularized congruence between shifts by \(a\eta I\) and \(b\eta I\).
Logarithmic monotonicity and monotone convergence from a common upper bound justify the extended identity even at \(-\infty\).

The trace constraint makes the integral of \(x-1\) vanish for the congruence.
Faithfulness and strictness of \(\log x\le x-1\) away from one force equality only at \(C=G^{-1}\).
The proposed \(C_\eta\) is admissible and its scalar factor tends to one because \(G(G+\eta I)^{-1}\) increases to the identity.
Thus (1) also holds when no bounded optimizer exists.
For scalar matrices the constraint pairs \(C_0\) with \(E_kG\), which is positive definite since a zero direction would lie in the kernel of \(G\) by faithfulness.
The unique restricted optimizer lifts to a full optimizer exactly for \(G\in M_k(\mathbb C)\otimes 1\).

### Simultaneous comparisons

Full support gives a faithful Laurent trace, and the identity and squaring endomorphisms preserve it for the chosen laws.
In C836 the squared norm is the sum of the coefficient norms squared, so the canonical extension represents the presented algebra faithfully.
In the direct limit each height-zero group word belongs to one conjugate of the original cyclic group.
Haar measure therefore gives the regular trace in both examples.
Every Laurent matrix has generic rank off a finite exceptional set by a maximal nonzero minor, with the zero matrix immediate.
Nonatomicity works separately for each matrix and requires no common exceptional set.
After the unitary shifts of C836 each of the two window rank increments is consequently an integer independent of the law.
They bracket the extension rank with gap at most \(dr(M)/n\) for degree range \([0,d]\).
They coincide for \(n>d\min(p,q)\) for a \(p\)-by-\(q\) matrix, without any determinant-class hypothesis.

For a prescribed word bound and fixed alphabet, take one odd \(N\) exceeding the absolute exponents needed for the nonidentity height-zero words and the products \(x^*y\) of letters, including the constant.
Squaring bijects the root fibers over \(z\) and \(z^2\).
Averaging over the roots thus preserves invariance and kills all the required nontrivial Fourier coefficients.
The root law remains nonatomic with full support.
All expected Gram entries use only these pairwise moments, independently of the size and row metric.
For the five letters in the claim the products alone need exponents of absolute value at most two, so \(N=3\) suffices for that comparison.

In (4) the root product is \(1-z\), and the upper bound \(\log 2\) permits divergent negative integrals.
The regular value uses the convergent double-angle integral in C839.
For each fixed independent or Markov law with positive transition probabilities, the binary cylinder probabilities are positive and decay geometrically along each infinite string.
The countable mixture inherits full support and absence of atoms from its components.
The initial run estimate follows from the first different digit and \(4s\le 2\sin(\pi s)\le 2\pi s\) for \(0\le s\le 1/2\).
For independent digits the mean run length is \(p/(1-p)+(1-p)/p\), finite for each prescribed \(p\) and divergent under the indicated mixture.
The stationary Markov tails are bounded by \(2^{1-l}\) at length \(l\), giving uniform integrability as the laws approach the two alternating strings.
The limiting integral is \(\log\sqrt3\), so positive values occur already at positive repetition probabilities.

### Schur bounds

The unitriangular inverse is a finite polynomial and the Schur identity is algebraic in every model.
Both kernels of \(1-b\) vanish by nonatomicity.
In C838 (7) the kernel corrections therefore vanish and the pivot contributes zero by trace differentiation along the unitriangular path.
This gives \(P(S)=P(1-b)\) also for the empty pivot and in the divergent case.
The nonzero singular laws on the two sides agree by polar decomposition, and both kernels vanish since \(S\) is square and injective in a finite algebra.
Output congruence therefore adds exactly \(\frac12\log\det H\) to \(P(S)\).
Applying (1) to \(H^{1/2}S\) and taking the Markov limit gives the common lower bound \(\log(\sqrt3)/N\) in (3) before taking either infimum.

For (2), killing positive height is multiplicative on the positive monoid algebra.
The height-zero algebra is polynomial in \(b\), so commutative elimination gives \(\det(S_0+zS_b)=1-z\).
Hence \(\det S_0=1\) and the similar matrix \(Z_0\) has eigenvalue \(-1\).
Regular orthogonality and determinant monotonicity give a determinant ratio at least \(\det(I+Z_0^*Z_0)\ge 1+\|Z_0\|^2\ge2\).
The empty pivot attains two.
For Euclidean direct sums the regularized expected Gram splits, giving \(q\log\epsilon\) for a zero block of width \(q\) in the half-logarithm convention of (3).
At zero scale a singular Gram such as \(\operatorname{diag}(1,0)\) admits \(\operatorname{diag}(2,s)\) in the trace constraint with objective tending to \(-\infty\) as \(s\to\infty\), despite zero omitted logarithm for the corresponding projection.

### Increasing word spaces

Adjoining adjoints preserves mutual linear spanning under invertible generator changes, hence preserves every word space.
Quotienting out the null space of the moment Gram gives the actual finite compression.
The regularized compression at level zero is \(E_k(B+\epsilon^2 I)\).
The traces in (5) decrease by logarithmic compression to nested subspaces.
Indeed the powers applied to \(J\) agree through order \(\lfloor m/d\rfloor\) and both rescaled logarithm series have ratio bounded by \(K/(K+\epsilon^2)<1\).
The two trace remainders with factor \(1/2\) give the stated \(k\)-weighted tail.

For the inverse the quadratic maximization over increasing subspaces gives the opposite monotonicity.
At each positive scale polynomial approximation gives the full corner in the limit.
The spectral multiplier \(\epsilon^2/(x+\epsilon^2)\) then decreases to the indicator of zero.
The order in (6) matters even for multiplication by \(x\) on \([0,1]\) with equal weights on Lebesgue measure and the atom at zero.
Here the kernel trace is \(1/2\), while each finite compression of \(x^2\) to polynomials is positive definite.
Subtracting the exact kernel term \(\nu(Y)\log\epsilon\) leaves a decreasing integral on the positive spectrum as the scale decreases, including the zero matrix and divergent logarithms.

For equality in (5) the resolvent difference on the trace vectors is continuous, nonnegative in quadratic form and integrable, with decay \(O(t^{-2})\).
Zero trace integral forces equality on every coordinate at every shift.
The unique maximizing vector must then lie in the finite subspace.
The norm-convergent expansion at large shifts gives the asserted range condition coefficient by coefficient, and polynomial approximation proves sufficiency.
Linear dependence of the maps \(B^jJ\) in finite dimension gives \(p(B)J=0\) for some nonzero polynomial.
The sum of squared coordinate norms is \(\mathrm t_k(p(B)^*p(B))\), so faithfulness gives \(p(B)=0\).
Conversely finite spectrum reduces all powers to finitely many, each of finite word length.
For regular \(1-b\) the spectrum of \(B\) is \([0,4]\), ruling out finite equality.

### Source check

I verified the cited comparison in Hansen and Pedersen, arXiv:math/0204049v1, Theorem 2.1(ii), p. 3, against the original and the [source inspection](../literature/HP03/Yin_U001.md#hp03-u001).
The two complementary projections form a unital column for two copies of the same strictly positive operator and \(f=-\log\).
The source inspection covers the finite-dimensional implication.
C836 proves the needed compression and monotonicity directly by integrating inverse inequalities on bounded positive intervals away from zero.
I checked that argument and did not re-audit the original source proof.
I found no missing source input for the assertions reviewed.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C846 statement](../../claims/Yin_C_A0846_v1.md#statement) | All four assertions with the fixed-alphabet quantifiers and all equality and singular cases. |
| [Finding](#finding) | [C846 argument](../../claims/Yin_C_A0846_v1.md#argument) | Whole argument, formulas (1)–(6), both groups, all comparison laws, both Schur bounds and the finite equality criterion. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace differentiation on the invertible paths. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Trace conventions, faithful ascending law, tracial rank increments and stabilization, logarithmic compression and monotonicity. |
| [Finding](#finding) | [C838](../../claims/Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | Formula (7) for a boundedly invertible pivot with trivial residual kernels, including divergent potential. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Haar integral and the regular scaling model. |
| [Finding](#finding) | [HP03](../../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Theorem 2.1(ii) statement and comparison with the direct compression argument. |
