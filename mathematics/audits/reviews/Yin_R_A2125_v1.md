---
author: Yin
---

# Singular distributions for products from two subgroups

## Finding

At 2026-12-27T22:55 UTC I independently reviewed for Yin the full statement and argument of [C2156 v1 as submitted at 22:53 UTC](../../claims/Yin_C_A2156_v1.md#decision-initial).
I had no part in proof development and received no development discussion, defense or earlier finding on this proposal.
I formed my judgment from the fixed text, the relevant Task contracts and the mathematics at each use before checking the selected dependency decisions and their review coverage.
The proof establishes (2)–(4), the moment and equality assertions and both geometric coloring statements.

### The two cuts

Fourier restriction from either subgroup to the other retains precisely the intersection.
Bimodularity therefore gives (5) with the middle expectations in the same \(r\)-by-\(r\) algebra in both realizations.
Within each \(Hz\), at most \(d\) images of red components can add, and images belonging to different \(Hz\) are orthogonal.
The squared norms of the individual images sum to the form of \(E_L(X^*X)\) on the red vector, since every diagonal \(Lz\) compression is Fourier restriction and this expectation preserves each \(Lz\).
Commuting the red projection through \(E_L(X^*X)^{1/2}\) and dropping the projection bounds the squared norm of \(XPY\) by \(d\|\Psi(I)\|\).
The blue estimate for the adjoint uses \(d\|\Phi(I)\|\), giving (6).

In (7) the composition of the two order reversals preserves order and sends zero above itself.
Both monotone sequences converge strongly, and normality gives monotone strong convergence of their images.
The operators being inverted dominate \(I\), so inversion preserves these strong limits by the resolvent identity.
The solutions are common to both groups.
In particular \(A^{1/2}\Phi(B)A^{1/2}=s^2(I-A)\), and tracing this and the corresponding right identity gives the same \(a\) with summed rectangular traces.

The singular values of \(S_G\) are at most \(2\sqrt d\,s\), so the truncated square dominates \(x^2/(4ds^2)\) on this interval.
For \(G'\) the two restricted inverses together cost a factor of two in the trace square norm and the discarded parts cost rank at most \(4a\).
Thus \(D_{T_G}(s)\ge a/(4d)\) and \(D_{T_{G'}}(s)\le4a+4a\).
For strict counts the mass of \(pS_G\) at or below \(s/2\) contributes at most \(s^2\mathrm t(p)/4\) to its squared norm in trace, while (8) requires at least \(s^2\mathrm t(p)/2\) in all.
The higher part contributes at most \(4ds^2 F_{T_G}(s/2)\) because multiplication by contractions decreases singular values.
This forces \(\mathrm t(p)\le16d F_{T_G}(s/2)\), and adjunction gives the same estimate for \(q\).
The remaining norm in the second colored group is at most \(4\sqrt{d'}s\), yielding (3) even at equality with this threshold.

The least discarded rank argument of C1867 applies after padding rectangular matrices by zeros.
Any discarded operator of smaller rank would have a nonzero kernel vector in a bounded spectral interval of the original modulus strictly above the threshold.
Consequently replacing both factors by bounded truncations changes every strict count by at most the sum of the discarded ranks, by expanding the difference of the products.
This bound tends to zero by the subgroup traces and also bounds the change in \(D\) by integration.
No continuity at an atom is required.

### Moments and ranks

For an increasing moment function \(h\) used here, the strict tail above \(R>0\) is
\[
 h(R)F_T(R)+\int_R^\infty h'(u)F_T(u)\,du .
\]
Thus (3) controls both terms by scaling, since \(h(Cx)\le C^p h(x)\) for either power of order \(p>0\) and \(C\ge1\).
Faithfulness detects boundedness by vanishing counts.
For (2) the integral of a single truncated square against \(s^{p-1}ds\) is \(x^p(1/p+1/(2-p))\) for \(0<p<2\), and \(s^2D_T(s)\) increases to the second moment.
For \(h(x)=\log^p(1+x)\), the count at \(\sqrt s\) in the one-sided estimate gives the tail of \(h(x^2)\) above \(x=\sqrt R\), bounded by \(2^p\) times the original tail there.
The error \(n/s\) contributes \(n(h(R)/R+\int_R^\infty h'(s)/s\,ds)\), vanishing uniformly for bounded input widths.

In the affiliated ring \(YY^\dagger=I-Q\) and \(X^\dagger X=P\), so restriction of \(X\) to the image module of \(Y\) loses exactly the dimension of \(\ker P\cap\ker Q\).
These identities follow by polar decomposition without rationality or countability assumptions.
In the amalgam, alternating centered group sums have no \(L\) coefficient by normal form.
Trace square approximation of one centered entry at a time with all other factors bounded gives the amplified freeness required in C1613.
Its (1) applies to the two projections as their own Grams over \(M_r(M_L)\) with trace mass \(r\).
Only the limit of the suprema is needed.
Each trial value is unchanged in the other group, where the intersection of the low subspaces inside \(W\) has at least that dimension and stack norm at most \(\sqrt2\,\epsilon\).
Taking the limit gives at least the free nullity there, hence at most the free product rank.
The other bound follows from (2) by increasing the truncated squares to the support as \(s\downarrow0\).

An embedding gives copies on right cosets.
For a nontrivial kernel word, propagation identifies the cyclic kernel with the fixed space of the return by a column of translations divided by \(\sqrt k\), an isometry.
Thus the dimension drops from one in \(G\) to zero or \(1/b<1\) in the amalgam.
Each signed term comes from one of the subgroups, and block multiplication assembles them even if two terms share a site.

### Colorings

Inverting the Bass–Serre cosets gives the stated right coset tree, in which every nonroot vertex receives one edge.
For the fixed pair, changing the orbit basepoint costs bounded Hausdorff distance, preserving quasiconvexity by slim quadrilaterals.
The nearest segment estimate and quasiconvexity of each orbit keep the initial portion of \([o,x]\) up to the corresponding projected point uniformly near that orbit.
The earlier point is therefore close to both orbits.
For each of the finitely many possible \(h^{-1}k\), simultaneous left translation by \(L\) acts transitively on the pairs, placing that point uniformly near \(Lo\).
Equivariance makes the color constant on \(Lz\), and freeness identifies the cosets counted on each side with distinct \(L\)-orbits meeting a fixed ball after translation.

For the conjugates, bounded valence and freeness give finitely many possible \(a=h^{-1}gk\) at each fixed overlap radius.
For each occurring pair \(a,a'\), the set \(H\cap aK(a')^{-1}\) containing \(h^{-1}h'\) is a coset of the finite group \(H\cap aKa^{-1}=h^{-1}L_g h\).
The set depends only on \(a,a'\), giving uniform overlap diameter.
By C1411 (3) and slimness, \(p\) is within a uniform \(C\) of one nearest segment.
On the \(D\) side this gives \(d(p,u(x))\le2C\).
On the \(E\) side it gives \(d(p,v(x))\le d(p,E)+2C\), and the nearest triangle at \(q\) bounds \(d(q,v(x))\) uniformly.
Translating the selected points by \(L_g\) reduces each count to a ball of uniformly bounded size.

### Sources and limits

I found no missing source at the uses checked.
The five selected decisions have independent coverage in [R1830](Yin_R_A1830_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R1573](Yin_R_A1573_v1.md#finding) and [R1367](Yin_R_A1367_v1.md#finding), respectively in the order below.
I used the recorded source checks at those scopes, including the Bass–Serre tree description, without repeating upstream source audits.
C1973 (9) is a comparison with an exact vanishing criterion.
The proof here derives its own expectations.
Transfer for a relative inverse requires the stated product representation of that inverse.
The result settles none of the full [determinant](../../tasks/Yin_T_A0006_v2.md#contract), [integrality](../../tasks/Yin_T_A0001_v1.md#contract) or [finite-rank criterion](../../tasks/Yin_T_A0003_v3.md#contract) questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2156 v1 statement](../../claims/Yin_C_A2156_v1.md#statement) | All matrix and group hypotheses, colorings, comparisons, moments, uniformity, ranks and the equality test. |
| [Finding](#finding) | [C2156 v1 argument](../../claims/Yin_C_A2156_v1.md#argument) | Whole proof including (5)–(9), truncation at atoms, moment integrals, rank maximality, cyclic test and both geometric cases. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Contractions and rank perturbations of strict counts for rectangular affiliated matrices. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Support modules and relative inverses in the rank loss calculation. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Normal form and coset tree for the single amalgam. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Limit in (1) for the free stack of two projections over an arbitrary tracial base. |
| [Finding](#finding) | [C1411](../../claims/Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Nearest segment estimates and (3) with the uniform overlap hypothesis checked for finite intersections. |
| [Finding](#finding) | [C1973](../../claims/Yin_C_A1973_v1.md#relations-on-one-double-coset) | Context only, the subgroup expectation test (9) for exact vanishing. |
