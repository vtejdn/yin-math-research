---
author: Yin
---
# Polynomial-size rectangular factorizations over every sufficiently large prime field

The main agent developed this variant for Yin on 13 December 2026 UTC for the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract).
The starting point is the punctured affine space construction of [Ope26a, §§2–5](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) and the [trace inequality before packing](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction).
The main agent and the delegate investigating the logarithmic lower bound identified the need for many primes and a large ratio of the two dimensions.
Here the field is the prime field itself, the puncture density is increased, and packing on the whole nontrivial central summand avoids adjoining roots of unity.

## Statement

There is an absolute integer \(B\ge100\) such that for every sufficiently large prime \(p\) there exist a finitely presented group \(G_p\), a central element \(z_p\) of prime order
\[
                       p^{99}<\ell_p<p^B ,
\]
positive integers \(m_p,r_p\), and matrices over \(\mathbb F_pG_p\)
\[
 \begin{split}
      &U_p\in M_{m_p,r_p},\qquad V_p\in M_{r_p,m_p},\qquad
                   r_p\le m_p/p^4,\qquad m_p\le p^B,\\
      &e_p=1-\ell_p^{-1}\sum_{a=0}^{\ell_p-1}z_p^a,\qquad
          U_p V_p=e_p I_{m_p},\qquad e_p U_p=U_p,\qquad V_p e_p=V_p .
 \end{split}                                                       \tag{1}
\]
The total number of nonzero group coefficients, summed over all entries of both matrices, is at most \(p^B\).
One can pad the intermediate dimension to \(\lfloor m_p/2\rfloor\) if desired.
All data have a terminating search prescription for each sufficiently large prime.
No word problem algorithm for the resulting groups is required.

## Argument

### Choice of field and directions

Put \(q=p\), \(Q=\mathbb F_p\).
Let \(\ell=\ell_p\) be the least prime congruent to \(-1\) modulo \(q^{100}\).
It is distinct from \(p\), exceeds \(p^{99}\) for large \(p\), and satisfies \(\ell\le c q^{100L}\) for absolute \(c,L\) by [Xyl11, Theorem 1.1, pp. 65–66](../literature/pdf/Xyl11.pdf#page=1), since the residue is coprime to the modulus.
As in [Ope26a, (5.1)–(5.3), p. 15](../literature/pdf/Ope26a.pdf#page=15), set
\[
    D=\ell+1,\quad s=\lfloor\log_q D\rfloor,\quad b=s+20,\quad
    n=10b,\quad \mathcal A=Q^n,\quad N=q^n .
\]
Thus \(q\mid D\), \(100\le s\), \(q^s\le D<q^{s+1}\) and \(n\) is bounded by an absolute constant.
Choose any enumeration \(a_0,\dots,a_{q-1}\) of the field and put
\[
       d_0=\lfloor(q-2)/2\rfloor,\qquad
       S=\{(a_{i_1},\dots,a_{i_n}):\textstyle\sum i_j\le d_0\}.
\]
In particular \(2d_0\le q-2\) for the odd primes used here.

Partition \(D\) labels \(j\) into \(D/q\) bundles \(r\) of size \(q\), writing \(\rho(j)\) for the bundle.
We recall the direction choice in Ope26a, Lemma 5.2.
Choose planes \(W_r\) and spaces \(E_j\) of dimension \(b-1\) in \(\mathcal A\), any at most ten of them in direct sum.
Indeed over \(Q'=\mathbb F_{q^b}\), the vectors \((1,\xi,\ldots,\xi^9)\) for distinct \(\xi\) are independent in sublists of size at most ten.
There are enough vectors since \(D+D/q<q^{s+2}\le q^b\).
Identify \(\mathcal A\) with \((Q')^{10}\) over \(Q\), and take the required \(Q\)-spaces in distinct corresponding \(Q'\)-lines.
In \(W_r\) reserve a direction \(e_r'\), assigning its other \(q\) directions \(d_j\) to the labels in the bundle.
Write \(U_j'=d_j\oplus E_j\).
Two distinct \(U_j'\) intersect trivially, each intersects every \(e_r'\) trivially, and \(U_j'\cap W_r\) equals \(d_j\) for \(r=\rho(j)\) and zero otherwise.

### Increasing the number of holes

Use the following scale in place of the one in [Ope26a, Lemma 5.3](../literature/pdf/Ope26a.pdf#page=17).
\[
                            M=q^5 N/D^2 .                           \tag{2}
\]
We need \(O\subset S\) with \(3M\le |O|\le6M\), at most one hole per translate of each \(W_r\), and at most 100 holes in \(C+W_r\) for every \(U_j'\)-coset \(C\) and every \(r\).
We also exclude a rectangle with sides in \(e_r',e_{r'}'\), \(r\ne r'\), admitting four distinct holes, one for each side, in the translate of the corresponding plane containing the side but off its line.

Since \(d_0\ge q/3\) for large \(q\), \(|S|=\binom{d_0+n}{n}\ge c_0 N\) for an absolute \(c_0>0\).
Choose points of \(S\) independently with probability \(\theta=5M/|S|=O(q^5/D^2)\).
The count is in \([4M,6M]\) with probability tending to one by the variance bound \(5M\) and \(M>q^{8s+203}\).
There are at most \(D^2 N\) sets in the test on \(C+W_r\), each of size at most \(q^{b+2}\).
The union bound for 100 selected points in one such set is at most
\[
             D^2 N(\theta q^{b+2})^{100}
                     =O(q^{2902-88s})=o(1).
\]
Mark all selected points in pairs sharing a plane translate, and all four witnesses in each prohibited tuple.
For pairs there are at most \(N(D/q)q^2\) choices.
For rectangles, choose the initial point, both bundles and both edge vectors in at most \(ND^2\) ways and the witnesses in at most \(q^8\) ways.
The expected number marked, divided by \(M\), is at most
\[
       \frac{2N Dq\theta^2+4ND^2q^8\theta^4}{M}
             =O(q^6/D+q^{23}/D^4)=o(1).
\]
An outcome with the stated count and occupancy and at most \(M\) marked points therefore exists.
Deleting the marked points gives all the required properties.

For each bundle let \(T_r=\bigcup_{o\in O}(o+W_r)\).
The replacement lines in \(o+W_r\) are those parallel to \(e_r'\) other than \(o+e_r'\).
They avoid the holes and are disjoint for fixed \(r\).
Four of them cannot form the excluded rectangle.
The holes on opposite sides belong to disjoint plane translates since the separating vector is outside that plane direction.
Two adjacent planes meet only at the corner, and a witness lies off its side.
Thus the four holes would have to be distinct.

### Slabs and short polygons

We verify that the remaining estimates of [Ope26a, §§5.3–5.5, pp. 18–22](../literature/pdf/Ope26a.pdf#page=18) apply to this change of characteristic and density.
Independently for each \(j,C\), choose a uniform plane \(P_{j,C}\) in \(E_j\).
A fixed nonzero vector lies in this plane with probability
\[
                     p_*=(q^2-1)/(q^{b-1}-1)\le 2q^{3-b}.
\]
Partition \(C\) into translates of \(d_j\oplus P_{j,C}\).
Declare it bad for a given pair of holes in \(C\) to lie in the same translate.
Their difference has nonzero \(E_j\)-component by the plane occupancy condition, so this event has probability \(p_*\).

Also consider closed sequences of three to five nonzero steps, with cyclically adjacent labels distinct, and with at least one generic step.
A generic step of label \(j\) lies in \(U_j'\) and has nonzero \(E_j\)-component.
A replacement step of label \(r\) lies in \(e_r'\) with both endpoints in \(T_r\), using disjoint alphabets for the two sorts of labels.
For each such sequence forbid the event that every generic step has its \(E_j\)-component in the chosen plane of its coset.
Here are the classification and counts needed for the probability estimate.

* The at most ten direction spaces involved are in direct sum.
  Thus each generic label occurs at least twice, and cyclic nonadjacency allows at most twice.
  With one generic label, its one direction \(d_j\) and all the distinct replacement directions are independent, so each replacement label must occur twice as well.
  This gives an alternating rectangle.
  With two generic labels and four steps the result is again an alternating rectangle, with opposite steps cancelling by \(U_j'\cap U_{j'}'=0\).
  In a pentagon the remaining replacement direction must be cancelled by both generic directions in its bundle, since neither alone spans it.
  The two generic labels therefore belong to that bundle.
  Once the replacement vector and one step of each generic label are specified, the other two are determined by the direct sum \(U_j'\oplus U_{j'}'\).
* The two occurrences of a generic label are separated in one cyclic direction by a single step outside \(U_j'\).
  They use different cosets, and different generic labels also use different variables.
  Hence the mixed rectangle probability is \(p_*^2\), and those with two generic labels have probability \(p_*^4\).
* Fix a variable \(P_{j,C}\) and start the sequence with its step, allowing a bounded factor for ordering.
  There are at most \(100^2\) hole pairs in \(C\).
  A rectangle with two generic labels has at most \(D q^{3b}\) choices up to that factor, from the second label, the starting point and the two step vectors.
  In a mixed rectangle both endpoints of the first step belong to \(C\cap T_r\).
  At most 100 holes contribute to this intersection, since each lies in \(C+W_r\).
  Each contributes at most \(q\) points if \(r=\rho(j)\), and at most one otherwise.
  Choosing the endpoints and the replacement step and summing over \(r\) costs \(O(q^3+D)\).
  For pentagons the second generic label has at most \(q\) choices, and the starting point and three specified vectors at most \(q^{3b+1}\).

The sum of event probabilities at any variable is consequently at most
\[
        100^2p_*+
        O\big(Dq^{3b}p_*^4+(q^3+D)p_*^2+q^{3b+2}p_*^4\big)
                 =O(q^{-7}).
\]
Every event uses at most four independent variables.
For large \(q\) this sum is at most \(1/16\), so [Ope26a, Lemma 5.7, pp. 20–21](../literature/pdf/Ope26a.pdf#page=20) gives simultaneous avoidance.
Indeed twice each event probability can be used as its local lemma weight, since the total weight of neighbors is at most \(1/2\).

In a slab with no hole, partition into lines parallel to a fixed direction in its plane \(P=P_{j,C}\).
With a unique hole \(o\), take the axis \(o+d_j\).
Choose a nonzero \(\delta\in d_j\) and a linear \(J:P\to P\) without an eigenvector over \(Q\), using multiplication by an element of a quadratic extension outside \(Q\).
For each nonzero linear functional \(\gamma\) on \(P\), use the line
\[
                    \{o+x+\gamma(Jx)\delta:\gamma(x)=1\}.
\]
For \(x\ne0\), \(x,Jx\) form a basis, so a specified coefficient at \(\delta\) selects exactly one functional.
These lines partition the rest of the slab and have nonzero projection to \(E_j\).

For each hole and each bundle remove the \(q\) axes of that bundle through the hole and insert the \(q-1\) replacement lines in its plane.
Every point off \(o+e_r'\) in the plane loses and gains one incidence.
The hole loses \(q\) and every other point on \(o+e_r'\) is unaffected.
No axis is removed twice by slab avoidance.
Different surviving labels have disjoint direction sets and lines of a fixed label form a disjoint family.
This gives a family of full lines in \(V=\mathcal A\setminus O\) of degree exactly \(D\).
Two distinct lines meet in at most one point.
Any incidence cycle of length less than twelve would therefore give one of the polygons with three to five steps just considered, or a polygon of replacement lines alone.
In the latter case independence of the directions in distinct bundles and cyclic nonadjacency force an alternating rectangle, already excluded.
The incidence girth is at least twelve.

### Interpolation and local groups

Let \(m=m_p=|O|\) and \(t=|V|\).
On \(S\), evaluation of polynomials of total degree at most \(d_0\) is bijective by [Ope26a, Lemma 2.1, pp. 4–5](../literature/pdf/Ope26a.pdf#page=4).
Indeed the products of the coordinate Newton polynomials indexed by the simplex give a triangular matrix with nonzero diagonal.
Take \(x_v\in Q^m\) to be the values at \(v\) of the \(m\) interpolation polynomials for the holes.
For every full line the sum of \(x_v x_v^{\mathsf T}\) on it is zero, since each entry has degree at most \(q-2\) along the line and \(\sum_{a\in Q} a^i=0\) for \(0\le i\le q-2\), counting the constant term as \(q\).
The same sum over \(\mathcal A\) is zero by any line partition.
The values at the holes are the standard basis vectors, so
\[
         \sum_{v\in V} x_vx_v^{\mathsf T}=-I_m .
\]
In particular the sign is retained in odd characteristic.

Use the [local group construction in Ope26a, §3.1 and Lemma 3.2, pp. 7–9](../literature/pdf/Ope26a.pdf#page=7).
It gives a finitely presented group \(N_0\) containing copies \(K_v\) of the additive group of \(\mathbb F_\ell^2\).
At \(v\) assign the incident lines bijectively to the \(\ell+1\) one-dimensional subgroups.
The additive copy \(L_f\) of \(\mathbb F_\ell\) for a line \(f\) is identified with its assigned subgroup at each incident point by chosen linear identifications.
The local multiplication tables are finite, and Lemma 3.2 guarantees the embeddings using exactly the girth condition proved above.
This lemma concerns the group presentation, independently of the characteristic of the coefficient field.

Write \(P_K=|K|^{-1}\sum_{u\in K}u\) for the average over a finite subgroup of order prime to \(p\).
Form \(P=\operatorname{diag}(P_{K_v})\) and set \(\kappa=\ell^2\).
With the rectangular matrices \(X,Y\) given by
\[
            X_{-,v}=-\kappa x_vP_{K_v},\qquad
            Y_{v,-}=P_{K_v}x_v^{\mathsf T},
\]
we have \(XP=X\), \(PY=Y\), \(XY=I_m\).
For the product, expand
\(\kappa P_{K_v}=1+\sum_{f\ni v}(\ell P_{L_f}-1)\)
using the partition of the nonidentity elements.
The line terms vanish by the full-line sums and the identity terms give \(I_m\).

### Packing without a splitting field

Put \(r=r_p=\lceil t/\kappa\rceil\).
We have
\[
          \frac rm\le\frac{D^2}{3q^5\ell^2}+\frac1m
                         \le q^{-4}
\]
for large \(q\) by (2) and the lower bound on \(M\).
Assign distinct pairs \((s_v,\alpha_v)\) to the \(t\) points, where \(1\le s_v\le r\) and \(\alpha_v:K_*\to\mathbb F_\ell\) is linear on one fixed \(K_*\) among the \(K_v\).
There are \(r\ell^2\) available pairs.
Adjoin a central element \(z=z_p\) of order \(\ell\) by direct product with \(N_0\).
For each \(v\), fix an isomorphism \(\phi_v:K_v\to K_*\) and introduce a stable letter \(h_v\) with
\[
       h_v (u z^a) h_v^{-1}
                  =\phi_v(u) z^{a+\alpha_v(\phi_v(u))}
                    \qquad(u\in K_v,\ a\in\mathbb F_\ell).
\]
This gives \(G_p\) by the [HNN construction of Ope26a, (4.5), pp. 10–11](../literature/pdf/Ope26a.pdf#page=10).
Each letter identifies two isomorphic finite subgroups of the base.
For example the two free actions of these subgroups by left multiplication on the base have the same number of orbits and are intertwined by a bijection respecting the given isomorphism.
Choosing one such permutation for each letter extends the faithful left action of the base.
Thus the base embeds, the presentation is finite and \(z\) remains central of order \(\ell\).

Put \(e=1-P_{\langle z\rangle}\).
In \(K_*\times\langle z\rangle\) let \(B_\alpha=\{u z^{\alpha(u)}:u\in K_*\}\).
Distinct \(B_\alpha,B_{\alpha'}\) generate the full product because the difference of the functionals maps onto \(\mathbb F_\ell\).
Consequently \(eP_{B_\alpha}P_{B_{\alpha'}}=0\) for distinct functionals, since the product of those two averages is the average over the full abelian group.
We have \(h_vP_{K_v}h_v^{-1}=P_{B_{\alpha_v}}\).
Define an \(r\)-by-\(t\) matrix \(F\) with \(F_{s_v,v}=h_v e P_{K_v}\) and zeros elsewhere, and let \(F^*\) use inversion of group elements and transposition.
Columns in distinct rows are orthogonal, and columns in the same row are orthogonal by the product of averages just computed.
Thus \(F^*F=eP\).
Taking \(U_p=XF^*\) and \(V_p=FY\) gives (1).

Both matrix sizes and the support bound are polynomial in \(p\).
Indeed \(m,t\le q^n\) with \(n\) bounded, and the total term count is at most \(2mt(\ell+1)\ell^4\), by the displayed formulas even before collecting equal group elements.
Choose \(B\) large enough for these bounds and the least-prime estimate.
One can enumerate the finite choices of the hole set and lines and check the degree and girth, then use the specified finite presentations and uncollected expressions.
The existence proof guarantees termination for sufficiently large \(p\).

## Current assessment

[Selected decision](#decision-reviewed-large-prime-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:04 |
| status | open |
| reason | The density increase, odd-characteristic argument and packing on all nontrivial central characters await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform polynomial support and a ratio at least the fourth power of the prime for the rectangular factorization. |
| argument | [Argument](#argument) | Sampling, direction spaces, local lemma, interpolation, embedded local groups and the packing over the prime field. |
| dependency | [Xyl11](../literature/pdf/Xyl11.pdf#page=1) | Theorem 1.1, pp. 65–66, for the least prime in a coprime residue class. |
| dependency | [Ope26a, local groups](../literature/pdf/Ope26a.pdf#page=7) | Section 3.1 and Lemma 3.2, pp. 7–9, for the finite presentation and local embeddings at girth twelve. |
| dependency | [Ope26a, avoidance](../literature/pdf/Ope26a.pdf#page=20) | Lemma 5.7, pp. 20–21, with the displayed estimates for this event family. |
| support | [Ope26a construction](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Lemma 2.1, Sections 3–4 and Theorem 5.1 with its proof in Section 5, adapted in the argument to new density and fields. |
| support | [C464](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) | Starting trace comparison using the local averages. |

### Decision reviewed-large-prime-compression

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:17 |
| status | proved |
| reason | The denser puncture set preserves the occupancy and polygon estimates. Packing on the nontrivial central summand gives the fourth-power ratio and the uniform polynomial size bound over the prime field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform polynomial support and a ratio at least the fourth power of the prime for the rectangular factorization. |
| argument | [Argument](#argument) | Sampling, direction spaces, local lemma, interpolation, embedded local groups and the packing over the prime field. |
| dependency | [Xyl11](../literature/pdf/Xyl11.pdf#page=1) | Theorem 1.1, pp. 65–66, for the least prime in a coprime residue class. |
| dependency | [Ope26a, local groups](../literature/pdf/Ope26a.pdf#page=7) | Section 3.1 and Lemma 3.2, pp. 7–9, for the finite presentation and local embeddings at girth twelve. |
| dependency | [Ope26a, avoidance](../literature/pdf/Ope26a.pdf#page=20) | Lemma 5.7, pp. 20–21, with the displayed estimates for this event family. |
| support | [Ope26a construction](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Lemma 2.1, Sections 3–4 and Theorem 5.1 with its proof in Section 5, adapted in the argument to new density and fields. |
| support | [C464](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) | Starting trace comparison using the local averages. |
| review | [Independent finding R419](../audits/reviews/Yin_R_A0419_v1.md#finding) | Full proof including the change of characteristic, local embeddings and avoidance, with the least-prime theorem used at statement level. |
