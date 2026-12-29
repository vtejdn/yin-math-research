---
author: Yin
---

# Independent review of the one-sided test on an intersection of subgroups

## Finding

At 2026-12-29T10:48 UTC I found the full statement of [C2308](../../claims/Yin_C_A2308_v1.md#statement) proved under its stated hypotheses.
I reviewed the proposal through its initial decision, Git blob `f373331d842cef0844012d409e5f7f79d72a6f8c`, as an isolated agent with no role in developing the proof.
I read the statement and argument, then checked the relevant fixed inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior review findings, development discussion or author defenses.
C2308 gives a conditional restriction result and supplies no pair satisfying the test on a torsion-free group.

**Inputs.**
Equality of laws transfers endpoint injectivity and nontriviality in the two tests of C2173.
I checked its tail argument at \(x=e^{-t}\), including the use of symmetry and strict positivity in the logarithmic comparison and the summable losses in both iterations.
The first test bounds \(\tau(Ap(t))\) by \(e^{-2t}R\), while the second permits dropping the factor \(F(t)\le1\).
C2215 uses exactly these bounds, discarding the opposite endpoint of trace \(F(3t/2)\) for either sign.
I found the source identifications sufficient for the uses here, including the field construction in C2094.
The other conclusions of those materials are outside this review.

**The corner.**
A kernel vector in \(B\) has zero quadratic form for \(1-U\), hence vanishes.
The discarded projection \((1-B)q(s)\) has trace at most \(hF(s)\) by commutation and symmetry.
The dimension formula therefore gives the stated lower bound for \(\tau r\).
Since \((1-B)r=(1-B)(1-q(s))r\) and \(r\le p(t)\), the bound \(A\ge e^{-s}(1-q(s))\) gives \(\|(1-B)r\|_2^2\le e^s\tau(Ap(t))\).
Splitting \(Br=r-(1-B)r\) costs the factors \(2,4\) because \(1-U\le2\).
On the upper spectral projection in \(B\), testing against \(r\) costs \(e^{w/2}\tau(rD_Br)\).
The remaining trace in \(B\) is at most \(G(w/2)\) on the original scale, and \(0<w<t\) gives the uniform error in (6).

**The scales.**
For \(0\le h<1\), (6) at \(s=3t/2\) gives \(\liminf vG(v)\ge (1-h)c/4\).
Otherwise failure of the first alternative gives \(G(v)=o(1/v)\).
Fix \(h<\sigma<2\) and take the error coefficient below \(c(1-h/\sigma)/2\) on a whole tail before starting the first iteration.
The geometric sum then leaves at least \(c/(2t_0)\) in \(h^jF(\sigma^jt_0)\).
At \(h=1\) this contradicts absence of an atom at \(1\).
For \(h>1\) interpolation gives the asserted exponent \(\alpha\), with a fixed positive constant before choosing the new \(t_0\).
At the second scale the sum of relative losses is at most \(t_0^{\theta-1}/(2(1-(3/2)^{\theta-1}))\), so the lower product bound holds uniformly.
The weighted errors sum to \(O(t_0^{-\theta})\) since \(h<2^\theta\).
For \(t_j\le t\le t_{j+1}\) the resulting lower bound for \(t^\beta F(t)\) is \(c_1t_0^{\beta-\alpha}/(2h^2)>0\).
In the first alternative disjoint intervals \([v/2,v]\) each contribute a fixed positive amount to the negative logarithm along a subsequence, and boundedness controls the positive part.

**The subgroup and column.**
Inversion of the labels gives the undirected graph, and the neighbors of \(K\) are exactly the stated \(Ksh\).
On each right coset \(\langle K,H\rangle g\), the sign of \(x\) is well defined on \(Kxg\) because the character is trivial on \(K\), and it changes across every edge.
Translations permute components and may swap their colors, preserving the independent fair choices.
The strict minimum rule has probability \(1/(1+b)\), including \(b=0\).
The action on indicators satisfies C2094 covariance since the value at \(g\) after acting by \(h\) is \(y(Kgh)\).
Invariance permits the change of variables in the field trace, and evaluation at the identity after division by \(k\) gives \(\tau(BP)=\gamma\tau(P)\) for every convolution projection.
Commutation with \(K\) covers \(q(s)\) through \(T^2\), and the independent set condition gives \(y(Kg)y(Ksg)=0\) for each discarded label \(s\).
Thus \(D_B=BD\) with commuting factors, and the spectral masses, including the kernel mass, scale by \(\gamma>0\) in the corner.
Restriction to \(J\) preserves the law by right coset decomposition.

Testing \(1-U\) against \(r_v\) uses only its \(J\)-coefficients.
The bounds \((1-U)^2\le2(1-U)\) and \(1-p(v/2)\le e^{v/2}(1-U)\) give the two squared norm estimates.
The contribution of \(Ap(v/2)\) is \(O((1+v)^d e^{-v})\) in squared norm.
Right multiplication by \(r_v\) preserves each left coset support, so orthogonality before translation and summation over block rows give \(\tau(r_v Z^*Zr_v)=O(e^{-v/2})\).
The squared threshold \(e^{-v/4}\) leaves an \(O(e^{-v/4})\) loss, preserving both asserted tail bounds after rescaling by eight.
Reconstruction of \(1-U\) gives injectivity, and a scalar singleton would bound \(|Z|\) below by its nonzero coefficient modulus.
Squaring, clearing positive denominators and passing to the summed trace preserve divergence at the original width \(k\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2308_v1.md#statement) | All density regimes, subgroup and column alternatives, integral and scalar consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2308_v1.md#argument) | Full proof including the corner estimate, both iterations, invariant cuts, trace scales and all coset rows. |
| [Finding](#finding) | [C2215](../../claims/Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Estimates (1) from either endpoint test and the two sign cuts. |
| [Finding](#finding) | [C2173](../../claims/Yin_C_A2173_v1.md#decision-reviewed-one-sided-tests) | The two tests and their lower tail estimate used by C2215. |
| [Finding](#finding) | [C2094](../../claims/Yin_C_A2094_v1.md#decision-reviewed-measurable-cuts) | Covariant fields on a probability space, trace and dimension formula for the countable group action. |
