---
author: Yin
---

# The Klein bottle scalar and its two-by-two comparison

## Finding

At 2027-01-02T10:06 UTC a separate Codex agent for Yin independently reviewed the full statement and argument of C3066 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the applicable rules in isolation, without prior findings or development discussion.
I find the argument valid with the specified upstream results as inputs.

### Representations and positivity

The normal forms are \(v^j s^k\) in \(K\) and \(u^i v^j s^k\) in \(\Gamma\).
Projection to \(k\) has free abelian kernel, so a nontrivial finitely generated subgroup maps onto the integers through its nonzero image or through a coordinate of the kernel.
This projection also excludes torsion, and the preimage of \(2\mathbb Z\) is abelian of index two.
The map \(\Gamma\to K\) takes \(u^i v^j\) to \(v^j s^{2i}\) injectively on \(L\), with \(\Gamma/L\cong\mathbb Z\) and \(K/L\cong\mathbb Z/2\mathbb Z\).

In the basis \(1,s\) over \(L\), the two columns of \(s\) are \((0,1)^{\mathsf T}\) and \((u,0)^{\mathsf T}\).
Adding the adjoint and using \(Ds=sD^\sigma\) gives (8) with the indicated signs.
Right translations give equal diagonal trace contributions at the two representatives for every spectral projection, including the kernel projection.
On \(\Gamma\), conjugation by \(\operatorname{diag}(1,s)\) cancels both off-diagonal letters and conjugates the second diagonal entry to \(D^\sigma\).
Restriction of this matrix over \(L\) preserves the summed trace by the identical right coset copies.
Consequently \(\mu_Y=2\mu_T\) on the full spectrum.

The complement of \(E\) contains a closed arc about \(\pi\), so C3065 (8) gives the common region \(b=1/8\) through radius \(3d\) for small \(d>0\).
The rescaling of C3064 (3) traverses the full transition over distance \(d\), with constant values near both corners of the circle distance.
Outside radius \(2d\), \(P\ge 2\sin d>0\) and the two exponential factors multiply to one.
Writing \(h=64\rho+H(\theta,\phi,\rho)\) and \(g=\exp(\rho\sin\theta\sin\phi)\), the determinant there equals
\[
 b\big(Pg h^\sigma+P g^{-1}h+b h h^\sigma\big).
\]
The bracket has uniform positive lower and finite upper bounds.
Inside that radius both diagonal entries exceed seven and \(|1+u|\le2\), giving the same determinant comparison since \(b=1/8\).
The diagonal bounds and determinant thus give positivity, a larger eigenvalue comparable to one and a smaller one comparable to \(b\), uniformly in \(U\).

### Simultaneous arithmetic control

On the smaller arc the holomorphic expression is \(F_*=(64z+H)/8\).
The two squares at the continued values of \(z\) differ by \(64\rho^2(1-\omega^2)+O(\eta)\), separated from zero since \(\rho\ge1\) and \(\omega^2\ne1\).
The path of C3063 stays inside the same strip and disk and uses only the second angle.
The first angle can therefore stay in the inner rectangle at the periodic seam.
For a unit pair of cosine coefficient vectors the polynomial and first derivative bounds cost at most \(e^{Cn}\).
When the local \(L^2\) norm \(a\) of \(D^2P_1-Q_1\) is at most one, the propagation in C3063 (6) bounds both polynomials globally by \(e^{C'n}a^\gamma\) for some fixed \(\gamma>0\).
Their combined squared norm is at least \(1/2\) by cosine orthogonality, which forces the claimed exponential lower bound.

The variations of the two functions are \(b\,\delta H\) and \(-D^{-2}b\,\delta H\).
For \(W=(1-\cos\theta)/2\) the off-arc supremum divided by the rectangle minimum is strictly less than one.
Its \(L_0 n\)-th power absorbs the exponential losses with one \(L_0\) for every \(n\ge1\).
This gives a positive lower bound \(e^{-Cn}\) on the quadratic form for unit vectors, sufficient for invertibility of the square derivative even without symmetry.
The uniform real lower bound controls the Hessian of the reciprocal, and the holomorphic increment has at most exponential cost.
Hence the contraction in C3063 applies on exponentially small balls with summable increments bounded by \(\eta 2^{-n}\).
Rounding \(O(n^2)\) new moments on a sufficiently fine mesh \(2^{-C_7n}\) fits the image ball while holding all previous moments fixed.
Reality and simultaneous negation identify these cosine moments with the Fourier coefficients.
Uniform convergence and the lower bound on \(D\) preserve both lists, including their constant terms, in the limit.

### Regularity and scalar tests

Monotone summability implies \(j a_j\to0\) by taking the last half of the first \(j\) terms, so \(n!\le C^n M_n\).
Log-convexity of \(M\) then permits the analytic factors and the cutoff products in (9).
For the reciprocal, the geometric expansion on formal jets is valid because the constant term is bounded away from zero.
With \(m_j=M_j/j!\) log-convex, every product of the \(m_j\)'s of total order \(n\) is at most \(m_n\).
The multinomial factors and ordered choices of positive orders and their two coordinate indices cost at most exponentially in \(n\).
This gives the asserted reciprocal bound under its additional hypothesis.

At fixed first angle the jets of \(b,P\) are constants in the second angle.
A flat exponential polynomial test would give analytic identities in that angle after any number of derivatives in the first angle.
The loop of C3063 gives infinitely many \(z\) values with an interior accumulation point for each coefficient, hence a formal relation for every \(z\).
Some coefficient jet of the test survives at a second angle with \(\sin\phi\ne0\) and \(\sin\theta\sin\phi\ge0\), by analyticity.
There the constant jet varies with \(z\) since \(64+\partial_z H(\theta,\phi,0)>0\) by the disk bound, except possibly when \(b=\sin\theta=0\).
In that case \(b'=0\) and \(P\cos\theta\sin\phi\ne0\), so the linear jet varies.
Both cases contradict finiteness of the roots of a nonzero polynomial over the formal Laurent series field.

The common derivative bounds on \(b\) and holomorphic bound on \(H\) yield subsequential convergence of all jets on the real torus.
The limits retain nonnegativity and the common constant arc, which suffice for the same contradiction.
This verifies the uniform list hypothesis in C3062 for each fixed degree.
Grouping by character and applying the exterior power bounds there gives (2)–(3) of C3062 for every stated extension, including the zero matrix case, with no bound on frequencies.
The scalar estimate rules out finite Fourier support and gives injectivity and integrable negative logarithm for every nonzero polynomial over \(\mathbb C L\).
Boundedness controls the positive logarithm for each such polynomial.
Thus C3042 applies at \(k=1\) to \(\Gamma/L=\mathbb Z\), with either sign of the difference, whereas \(K/L\) fails its quotient hypothesis.

### Counts, moments and Fourier decay

Exactly one eigenvalue vanishes over \(E\), giving kernel traces \(\nu(E)/2\) and \(\nu(E)\).
Off \(E\), C3065 (4) at \(t+B\) and \(t-B\) applies with \(C_2 e^{-B}\le1<c_2 c_0 e^B\).
The other eigenvalue stays above threshold.
The fixed-factor comparison for the exterior neighborhoods absorbs \(c_0,C_0\) and the factor of two in the trace, with constants independent of \(U\) and a starting threshold allowed to depend on \(U\).
C3064 gives the fixed shifts for \(W_M\).
For a centered arc of length \(4\pi(1-r)\) with \(1/2<r\le1\), the exterior measure is \(w/\pi\) for small \(w\), including the singleton case.
The level integral \(q\int_0^\infty t^{q-1}b_T(e^{-t})\,dt\) and C3065 (6) with its series comparison prove (4) simultaneously for every \(q>0\).

For (5), \(A\) is fixed before \(U\) and the supremum defining \(U(t+B)\) includes \(p(t)\) after truncation for \(t\ge B\).
Eventually the truncation is inactive there, so the count dominates both \(p(t)\) and \(2/\log(e+t+B)\) without a monotonicity assumption on \(p\).
The bound \(J_q\ge t^q b_T(e^{-t})\) proves all the divergences for this one choice, including the omitted-zero logarithm at \(q=1\).
At \(r=1\) faithfulness gives injectivity.

For the Fourier refinement of (5) the proof chooses the displayed weight with ratios \(j\ell(j)\ell(\ell(j))^2\).
Their reciprocals are summable and the ratios divided by \(j\) increase.
Integration by parts for both signs costs at most \(C(C_1n\ell(n)\ell(\ell(n))^2/(N-1))^n\) at large \(N\).
The prescribed small multiple in the choice of \(n\) makes the base at most \(1/2\), yielding (7) and each \(\beta>1\).
At exponent one the C1393 Fourier equivalence places \(D\) and all minors of (8) in its quasianalytic class.
Every nonzero maximal minor has no flat point, so the finite-cover estimate in C3065 controls the positive count even with zero mass present.
C1393 applies to the torsion-free \(K\) with normal abelian subgroup \(L\) of index two, giving integer rank for \(T\), and the measure identity transfers this to \(Y\).

### Sources and limits

I found no missing mathematical input or source attribution in the new argument.
The weight convention is explicit in C3064, and the cited project results supply the other non-elementary steps at the scopes below.
I checked their use without reauditing the upstream proof chains or original literature.
Equation (7) is an existence assertion at each indicated rank and prescribed lower bound, using the specified weight choice.
The argument leaves the case of constant fiber rank one separate.
Both examples have infinite support, so this finding gives no integral group-ring counterexample or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3066 v1 statement](../../claims/Yin_C_A3066_v1.md#statement) | All hypotheses and conclusions, including uniformity, alternative choices and the Fourier endpoint. |
| [Finding](#finding) | [C3066 v1 argument](../../claims/Yin_C_A3066_v1.md#argument) | Whole proof and all new adaptations with the cited results as inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the integral finite-support scope only. |
| [Finding](#finding) | [C3065 v1 statement](../../claims/Yin_C_A3065_v1.md#statement) | Derivative and spectral conventions, prescribed set and uniform estimates. |
| [Finding](#finding) | [C3065 v1 argument](../../claims/Yin_C_A3065_v1.md#argument) | Exterior volumes, nonflat minors, integral comparison (6) and constant arc in (8). |
| [Finding](#finding) | [C3064 v1 distances](../../claims/Yin_C_A3064_v1.md#distances) | Weight convention, fixed shifts and smooth step in (1) and (3). |
| [Finding](#finding) | [C3063 v1 argument](../../claims/Yin_C_A3063_v1.md#argument) | Independent variable, continuation, local norm, rounding and the formal relation in (5)–(9). |
| [Finding](#finding) | [C3062 v1 commuting tests](../../claims/Yin_C_A3062_v1.md#commuting-tests) | Quantifiers and normalization in (2)–(3). |
| [Finding](#finding) | [C3062 v1 uniformity](../../claims/Yin_C_A3062_v1.md#the-uniformity-over-the-functions) | Compactness, character grouping and exterior powers on two coordinates. |
| [Finding](#finding) | [C3042 v1 fixed group](../../claims/Yin_C_A3042_v1.md#a-fixed-group) | Polynomial condition (1) and scalar conclusion of (3) for the infinite cyclic quotient. |
| [Finding](#finding) | [C1393 v1 integral range](../../claims/Yin_C_A1393_v1.md#the-integral-range) | Rank theorem (2) at index two. |
| [Finding](#finding) | [C1393 v1 argument](../../claims/Yin_C_A1393_v1.md#argument) | Fourier equivalence, stability and absence of flat points at exponent one. |
| [Finding](#finding) | [C399 v4 finite index](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Trace on spectral projections. |
| [Finding](#finding) | [C1382 v1 rank](../../claims/Yin_C_A1382_v1.md#the-norm-and-the-rank) | Coset matrix convention for the Klein bottle group. |
