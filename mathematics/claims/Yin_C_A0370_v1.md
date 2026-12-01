---
author: Yin
---

# Finite cyclic-coset primitives and the exact vertex intersection

## Statement

First use the actual group from [C121 v1](../claims/Yin_C_A0121_v1.md#statement):
\[
 V=\ker\bigl(\operatorname{SL}_3(\mathbb Z)\longrightarrow
                   \operatorname{SL}_3(\mathbb F_3)\bigr),\qquad
 b=I+3E_{12},\qquad C=\langle b\rangle,\qquad
 G=V_1*_C V_2.
 \tag{2}
\]
This group is torsion-free, the two vertices embed with intersection \(C\), and \(C\cong\mathbb Z\).
Write \(A=V_1\), \(B=V_2\), \(H_G=\ell^2(G)\), \(H_C=\ell^2(C)\),
\[
                  R_0=\mathbb CG,\qquad
                  \Lambda=\mathbb C[C]=\mathbb C[b^{\pm1}].
 \tag{3}
\]
The symbol \(R_0\) denotes the ordinary group ring, not the amalgam of regular closures appearing in SP25.

Define the two algebraic subspaces of \(H_G\)
\[
 \begin{split}
 X_C&=\left\{\sum_{\nu=1}^n f_\nu g_\nu:
                  f_\nu\in H_C,\ g_\nu\in G,\ n<\infty\right\},\\
 Y_C&=\left\{\sum_{\nu=1}^n g_\nu f_\nu:
                  f_\nu\in H_C,\ g_\nu\in G,\ n<\infty\right\}.
 \end{split}
 \tag{4}
\]
Products with group elements are their unitary regular translations.
Vectors of \(X_C\) have support in a finite union of right cosets \(Cg\); vectors of \(Y_C\) have support in a finite union of left cosets \(gC\).
The coefficients within a coset may have arbitrary square-summable Fourier series.

For \(x,y\in H_G\) put
\[
                \Theta(x\otimes y)\xi=x\,\tau_G(y\xi),
                 \qquad
                \mathcal F_C^{\mathrm{alg}}
                    =\Theta(X_C\otimes_{\mathbb C}Y_C).
 \tag{5}
\]
The scalar functional is well-defined by the \(L^2\)-\(L^2\) Cauchy--Schwarz inequality, and (5) is a bounded operator of rank at most one.
All sums and tensor products in (4)--(5) are algebraic.
Then
\[
       \mathcal F_C^{\mathrm{alg}} I_{\mathbb C[A]}
        \cap \mathcal F_C^{\mathrm{alg}} I_{\mathbb C[B]}
             =\mathcal F_C^{\mathrm{alg}} I_{\mathbb C[C]}.
 \tag{6}
\]
Equivalently, if one has actual finite decompositions
\[
   T=\sum_j S_j\cdot(1-a_j)
       =\sum_k T_k\cdot(1-b_k),
 \quad a_j\in A,\ b_k\in B,\quad
       S_j,T_k\in\mathcal F_C^{\mathrm{alg}},
 \tag{7}
\]
then there is \(S\in\mathcal F_C^{\mathrm{alg}}\) such that
\[
                          T=S-R_bSR_{b^{-1}}.
 \tag{8}
\]
The finite-rank solution in (8) is unique even among all finite-rank operators on \(H_G\).

The restriction in (7) concerns every primitive in both vertex decompositions.
It is not enough to assume only \(T\in\mathcal F_C^{\mathrm{alg}}\) while allowing arbitrary finite-rank primitives outside this subspace.
No claim of that larger scope is made.

The same intersection theorem holds for every discrete amalgam \(A*_C B\) with \(C\cong\mathbb Z\), without a torsion-freeness requirement on its vertices.
The concrete double fixes the intended torsion-free research setting.

Two limits are also explicit.
In that concrete double the entire Hilbert module is not flat over \(\mathbb CG\).
On the cyclic subgroup itself there is a rank-two operator with all translated cyclic coefficient sums zero but no Hilbert--Schmidt edge primitive; the finite-rank edge augmentation image is not closed in Hilbert--Schmidt norm.
The first central-edge amalgam calibration does not put that operator in either vertex augmentation subspace.
None of these assertions proves the unrestricted vertex intersection or nonvanishing of the Tor group in SP25.

## Argument

### Source interface and inspection limits

The local original [SP25, arXiv v2](../literature/pdf/SP25--arxiv-v2.pdf) was read at Lemma 3.2 and Proposition 3.3 on pages 14--17 and Conjecture 7.1 on pages 28--29.
The finite-edge lemma identifies
\[
       \mathcal F(\ell^2(G))I_{\mathbb C[A]}
         \cap\mathcal F(\ell^2(G))I_{\mathbb C[B]}
         =\mathcal F(\ell^2(G))I_{\mathbb C[C]}
 \tag{1}
\]
for \(G=A*_C B\) and finite \(C\).
Its operator action is \(T\cdot g=R_gTR_{g^{-1}}\), where \(R_g\) is right multiplication.
The source obtains the last membership by finite averaging over \(C\).
Proposition 3.3 uses the complete algebraic membership, through balanced tensor products and Ore localization, to prove the stated Tor vanishing.
These are selected-passage observations, not a complete audit of the source or its cited homological inputs.

For an infinite cyclic edge, the [explicit cyclic calculation](#there-is-no-finite-rank-edge-primitive) disproves the replacement of finite averaging by cyclic coefficient sums alone.
The module proof below does not depend on it.
The new test retains both actual vertex-boundary representations and restricts their primitive vectors to finitely many edge cosets.

### The induced modules are the stated subspaces

Choose representatives of the right cosets \(C\backslash G\).
As a left \(\Lambda\)-module,
\[
                         R_0=\bigoplus_{Cg}\Lambda g.
 \tag{9}
\]
The map
\[
                   H_C\otimes_\Lambda R_0\longrightarrow H_G,
                        \qquad f\otimes g\longmapsto fg
 \tag{10}
\]
therefore identifies its domain with the algebraic direct sum of the spaces \(H_Cg\).
These spaces have disjoint right-coset supports and are orthogonal in \(H_G\), so the map is injective and its image is exactly \(X_C\).
It is a right \(R_0\)-module map.
In particular \(X_C\) is stable under every right group translation.

Similarly, representatives of left cosets give
\[
                        R_0=\bigoplus_{gC}g\Lambda,
 \qquad
                        R_0\otimes_\Lambda H_C\cong Y_C
 \tag{11}
\]
as left \(R_0\)-modules.
This also verifies the left/right coset orientations in (4), without a normality assumption on \(C\).
Neither direct sum is the Hilbert-space completion.

### Flatness uses the cyclic edge

Fourier transformation identifies \(H_C\) with \(L^2(\mathbb T)\), with \(b\) acting as multiplication by \(z\).
A nonzero Laurent polynomial has only finitely many circle zeros, and hence acts injectively on \(H_C\).
Thus \(H_C\) is torsion-free on either side over the commutative principal ideal domain \(\Lambda\).
Every finitely generated submodule of such a torsion-free module is free, by the elementary structure theorem over the Euclidean polynomial ring and localization at \(z\).
The module is the directed union of its finitely generated submodules.
Tensor products commute with such directed unions, so a directed union of free modules is flat.
This proves flatness of \(H_C\) as both a left and a right \(\Lambda\)-module.

The induced module \(X_C=H_C\otimes_\Lambda R_0\) is flat as a right \(R_0\)-module.
Indeed, for any left \(R_0\)-module \(N\),
\[
                 X_C\otimes_{R_0}N
                    \cong H_C\otimes_\Lambda N,
 \tag{12}
\]
and an injective map of left \(R_0\)-modules remains injective after restriction to \(\Lambda\) and this flat tensor product.
Likewise \(Y_C\) is flat as a left \(R_0\)-module.
No flatness of \(H_G\) over \(R_0\) is assumed.

### A self-contained bimodule sequence from the tree

For \(K=C,A,B\), put \(M_K=R_0\otimes_{\mathbb C[K]}R_0\).
There is a sequence of \(R_0\)-bimodules
\[
 0\longrightarrow M_C
   \xrightarrow{d} M_A\oplus M_B
   \xrightarrow{\varepsilon}R_0\longrightarrow0,
 \tag{13}
\]
where
\[
 d(x\otimes y)=(x\otimes y,-x\otimes y),\qquad
 \varepsilon(x\otimes y,x'\otimes y')=xy+x'y'.
 \tag{14}
\]
These maps are well-defined and bimodule-linear by balancing.

Here is a direct exactness check.
A basis tensor with two group entries has a fixed total product \(xy=g\).
Balancing over \(K\) identifies \((xk,k^{-1}y)\) with \((x,y)\), so the basis of the product-\(g\) fiber of \(M_K\) is the set of left cosets \(G/K\), represented by \(xK\) with \(y=x^{-1}g\).
On this fiber (13) is
\[
 0\longrightarrow\mathbb C[G/C]
  \longrightarrow\mathbb C[G/A]\oplus\mathbb C[G/B]
  \longrightarrow\mathbb C\longrightarrow0.
 \tag{15}
\]
An edge \(xC\) joins the two vertices \(xA,xB\), with the signs in (14).
This is the augmented finite-chain complex of the Bass--Serre tree of the actual amalgam.
Connectivity follows by following a normal form of a group word.
A nontrivial reduced closed path would yield an alternating word of nonedge vertex elements lying in \(C\), contradicting the amalgam normal form.
Thus the graph is a tree.

A nonzero finite edge chain in a tree has a leaf in a finite component of its occupied edge set, so its boundary is nonzero.
Every finite vertex chain whose coefficient sum is zero is a sum of boundaries of paths from its vertices to one selected vertex.
These two facts prove exactness of (15); its last map is plainly onto.
Taking the algebraic direct sum over all products \(g\in G\) proves exactness of (13).
This argument supplies the group-ring sequence directly, without invoking the source's separate coproduct-ring Tor sequence.

Tensor (13) on the left over \(R_0\) with \(X_C\), and then on the right over \(R_0\) with \(Y_C\).
The two flatness statements preserve its initial injection.
Associativity of tensor products yields
\[
 X_C\otimes_{\mathbb C[C]}Y_C
 \ \longrightarrow\
 (X_C\otimes_{\mathbb C[A]}Y_C)
       \oplus(X_C\otimes_{\mathbb C[B]}Y_C)
 \tag{16}
\]
as an injective map, with components the natural quotient maps up to one harmless minus sign.

### The operator action and balanced quotients

The usual tensor-to-finite-rank isomorphism on \(H_G\otimes_{\mathbb C}H_G\) restricts to the injective map in (5).
For a group element \(g\), trace cyclicity gives
\[
 \begin{aligned}
 (R_g\Theta(x\otimes y)R_{g^{-1}})\xi
   &=xg\,\tau_G(y\xi g^{-1})\\
   &=xg\,\tau_G(g^{-1}y\xi)\\
   &=\Theta(xg\otimes g^{-1}y)\xi .
 \end{aligned}
 \tag{17}
\]
The cyclic trace step is legitimate because \(y\xi\in L^1(\mathcal N(G))\) and the other multiplier is a bounded unitary.
The two module invariances in (10)--(11) show that this action preserves \(\mathcal F_C^{\mathrm{alg}}\).

For \(k\in K\le G\), a balancing relation has the form
\[
                       xk\otimes y-x\otimes ky.
 \tag{18}
\]
Using (17), its image is exactly
\[
                     \Theta(xk\otimes y)\cdot(1-k^{-1}).
 \tag{19}
\]
Conversely every augmentation term has this form after changing \(x\) by a group translate.
Consequently
\[
 \mathcal F_C^{\mathrm{alg}}/
       \mathcal F_C^{\mathrm{alg}}I_{\mathbb C[K]}
                    \cong X_C\otimes_{\mathbb C[K]}Y_C
 \tag{20}
\]
for \(K=C,A,B\).
The injection (16) and these exact quotient identifications give (6).
This uses both memberships in (7), not merely a vanishing family of traces.

The augmentation ideal of the infinite cyclic group is generated by \(1-b\).
Explicitly every \(1-b^n\) is a finite Laurent multiple of \(1-b\), using a geometric sum for \(n>0\) and \(1-b^{-m}=-b^{-m}(1-b^m)\) for \(m>0\).
Since \(\mathcal F_C^{\mathrm{alg}}\) is a right group module, any finite sum of its edge augmentation terms is a single term \(S\cdot(1-b)\) with \(S\) still in that subspace.
This proves (8).

For uniqueness, a difference of two finite-rank primitives would commute with \(R_b\).
Its nonzero finite-dimensional range would then be invariant under this unitary and would contain an eigenvector.
Right translation by \(b\) on \(\ell^2(G)\) is a direct sum of bilateral shifts, on the left cosets \(gC\), and has no eigenvector in \(\ell^2(G)\).
The difference must therefore be zero.

### Scope beyond the concrete test group

The proof used only the amalgam normal form, the actual subgroup embeddings, and \(C\cong\mathbb Z\).
It therefore proves the same statement for every discrete amalgam \(A*_C B\) with an infinite cyclic edge.
It does not require torsion-freeness of the vertices for this module statement.
In (2) torsion-freeness is independently known and preserves the actual A0001 setting.
No assertion concerning the unknown ranks of arbitrary matrices over its property-(T) vertices has entered the argument.

### Why the full Hilbert-space replacement fails as a flatness argument

The restriction to \(X_C,Y_C\) cannot be discarded by asserting that all of \(H_G\) is a flat group-ring module.
This can be checked in the very group (2), without selecting an abstract projection.
Let \(a=I+9E_{13}\) and write \(a_1,a_2\) for its two copies.
The subgroup generated by \(a_j,b\) is \(\mathbb Z^2\), as follows from
\[
                       b^m a^n=I+3mE_{12}+9nE_{13}.
 \tag{21}
\]
Every nonzero power of \(a_j\) is outside the edge.
The amalgam normal form consequently makes \(a_1,a_2\) a free pair in \(G\).

The right \(R_0\)-module map
\[
 R_0^2\longrightarrow R_0,\qquad
                (r,s)\longmapsto(a_1-1)r+(a_2-1)s
 \tag{22}
\]
is injective.
A direct proof decomposes finite coefficient supports over right cosets of the free subgroup and regards the coefficients as an oriented finite edge chain on its Cayley tree.
The endpoint coefficients of each occupied edge are nonzero; a leaf prevents cancellation of its boundary.
Thus a vanishing output forces the two inputs to vanish.
This is also the adjoint form of the [retained free-pair row argument](../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination).

Tensoring (22) with \(H_G\) as a left \(R_0\)-module gives
\[
 H_G^2\longrightarrow H_G,\qquad
                   (\xi,\eta)\longmapsto
                      (a_1-1)\xi+(a_2-1)\eta.
 \tag{23}
\]
The first entry has zero kernel and dense range because \(a_1\) has infinite order.
The row therefore has regular rank one and kernel dimension one.
In particular (23) is not injective.
This proves that \(H_G\) is not flat as a left \(R_0\)-module; taking adjoints gives the corresponding right-module obstruction.

The nonflatness of this particular group-ring Hilbert module is not nonvanishing of the Tor group in SP25.
The latter uses the amalgam of regular closures and the module \(U(G)\), which are different objects.
The calculation instead identifies the exact failure of the proposed extension of the proof of (6).
It also explains how finite group-ring vectors can be insufficient even on a group whose relevant free-subgroup ranks are completely known.

### Density does not supply the missing memberships

The subspaces \(X_C,Y_C\) contain all finitely supported group vectors and are dense in \(H_G\).
Accordingly \(\mathcal F_C^{\mathrm{alg}}\) is dense in the finite-rank operators for the Hilbert--Schmidt norm.
Approximation of the two sets of primitives in (7), however, gives two generally different approximants to \(T\).
It does not preserve the exact equality of their vertex boundaries.

Nor can one pass to a limit of edge primitives without another argument.
For the upper-semicircle function \(f\) in the explicit cyclic example below, let \(f_n\) be finite Fourier approximations converging to \(f\) in \(L^2(C)\).
The rank-at-most-two kernels \(f_n(z)-f_n(w)\) converge in Hilbert--Schmidt norm to \(f(z)-f(w)\).
Each quotient
\[
                       \frac{f_n(z)-f_n(w)}{1-z/w}
 \tag{24}
\]
is a finite Laurent polynomial in \(z,w\), so it gives a finite-rank edge primitive.
For the limit, the lower bound by \(1/(x+y)\) across the jump gives no Hilbert--Schmidt primitive, as shown in [the explicit cyclic calculation below](#there-is-no-finite-rank-edge-primitive).
The same obstruction holds after embedding into any \(H_G\): compression of a putative finite-rank primitive to \(\ell^2(C)\) would give one on the cyclic subgroup, because that subspace reduces right translation by \(b\).
Thus the edge augmentation image is not closed in this topology.
The argument makes no assertion that the limiting operator has either required vertex membership in the property-(T) double.

The useful outcome of (6) is therefore exact and restricted.
A failure of the full cyclic-edge intersection identity, if one exists, cannot have two boundary representations all of whose primitive vectors use only finitely many right edge cosets.
At least one such representation must require genuinely infinite edge-coset spread.
This is a constraint on witnesses, not a finite-state approximation theorem for all finite-rank operators.

### An actual cyclic operator

Let \(C=\langle b\rangle\cong\mathbb Z\), identify its regular Hilbert space with \(L^2(\mathbb T)\), and let \(W\) be multiplication by \(z\).
Let \(f\) be the indicator of the open upper semicircle, and put
\[
 T\xi=f\int_{\mathbb T}\xi(w)\,dw
       -\int_{\mathbb T}f(w)\xi(w)\,dw.
 \tag{C1}
\]
Haar measure is normalized.
Thus \(T\) is a bounded rank-two operator, with Hilbert--Schmidt kernel
\[
                         K_T(z,w)=f(z)-f(w).
 \tag{C2}
\]
The two functions \(1,f\), and their corresponding linear functionals, are independent.
No noncanonical group trace or auxiliary representation is involved.

Write \(e_j(z)=z^j\) and \(\widehat f(k)=\int f(z)z^{-k}\,dz\).
The matrix entries of (C1) are
\[
 T_{ij}=\widehat f(i)\mathbf1_{\{j=0\}}
             -\mathbf1_{\{i=0\}}\widehat f(-j).
 \tag{C3}
\]
For every pair of integers \(i,j\), it follows that
\[
                         \sum_{n\in\mathbb Z}T_{i+n,j+n}=0.
 \tag{C4}
\]
Only the terms \(n=-j\) and \(n=-i\) can be nonzero, and they cancel.
This is an exact absolutely convergent coefficient sum, without selecting a topology for an infinite operator sum.
Replacing \(n\) by \(-n\) gives the same cancellation for all matrix coefficients of the formal sum of conjugates \(W^nTW^{-n}\).

### There is no finite-rank edge primitive

There is in fact no Hilbert--Schmidt operator \(S\) satisfying
\[
                              T=S-WSW^{-1}.
 \tag{C5}
\]
To see this, every such \(S\) has an \(L^2(\mathbb T^2)\) kernel \(K_S\).
Conjugation multiplies that kernel by \(z/w\), so (C2) and (C5) require
\[
                 K_S(z,w)=\frac{f(z)-f(w)}{1-z/w}
 \tag{C6}
\]
almost everywhere off the diagonal.
That diagonal has product Haar measure zero, so it leaves no freedom to add another \(L^2\) kernel.

Choose a sufficiently small \(\delta>0\), write \(z=e^{ix}\), \(w=e^{-iy}\), and restrict to \(0<x,y<\delta\).
The numerator in (C6) is one, while
\[
             |1-e^{i(x+y)}|\le x+y.
\]
Consequently its squared norm on this region is bounded below by a positive constant times
\[
                    \int_0^\delta\int_0^\delta
                           \frac{dx\,dy}{(x+y)^2}.
 \tag{C7}
\]
This integral diverges: on \(0<x<\delta/2\), restrict \(y\) to \(x<y<2x\), giving a lower bound proportional to \(\int_0^{\delta/2}dx/x\).
Thus (C6) is not in \(L^2\), contradicting the Hilbert--Schmidt hypothesis.
In particular (C5) has no finite-rank solution.

Let \(\mathcal F\) be the vector space of finite-rank operators and use the right action
\[
                         S\cdot b^n=W^nSW^{-n}.
\]
Every member of the algebraic augmentation subspace
\(\mathcal F I_{\mathbb C[C]}\) has the form
\[
                            S-WSW^{-1},\qquad S\in\mathcal F.
 \tag{C8}
\]
Indeed a finite sum of terms \(S_j\cdot(1-b^{n_j})\) telescopes to (C8).
For positive \(n\), use \(I-\mathcal A^n=(I-\mathcal A)\sum_{j=0}^{n-1}\mathcal A^j\), where \(\mathcal A(S)=WSW^{-1}\).
For negative \(n\), use the same identity after multiplying by the corresponding inverse power.
Every coefficient remains finite rank and only finitely many terms occur.
Conversely (C8) is an augmentation term.
Therefore
\[
          T\notin\mathcal F I_{\mathbb C[C]}
                 \quad\text{despite every cancellation in (C4)}.
 \tag{C9}
\]

### The first actual amalgam does not put this operator in the intersection

Take the concrete central-edge amalgam
\[
 A=C\times\langle a\rangle,\qquad
 B=C\times\langle c\rangle,\qquad
 G=A*_C B\cong C\times F(a,c).
\]
Extend the operator (C1) by its same rank-two formula on \(L^2(G)\), with \(1,f\in L^2(C)\subset L^2(G)\).
All translated cyclic coefficient sums still vanish: outside the two edge cosets containing the vectors in (C1), the corresponding matrix entries are zero; inside the edge they are the calculation (C3)--(C4).
Nevertheless this operator belongs to neither of the two vertex augmentation subspaces.

Here is an algebraic check of the additional membership, using the canonical inclusion \(L^2(G)\subset U(G)\).
Under the finite-rank tensor identification, the operator corresponds to
\[
                             f\otimes1-1\otimes f.
\]
If it belonged to \(\mathcal F I_{\mathbb C[A]}\), this tensor would vanish after balancing over \(\mathbb C[A]\), and hence after mapping to \(U(G)\otimes_{\mathbb C[A]}U(G)\).
All nonzero elements of the abelian group algebra \(\mathbb C[A]\) are actual affiliated units, so its fraction field \(K_A=\mathbb C(b,a)\) is embedded in \(U(G)\).
Balancing over \(\mathbb C[A]\) is then the same as balancing over \(K_A\) for these two \(U(G)\)-modules: the balancing identity for the inverse of a nonzero group-ring scalar follows by applying the original identity to the two factors multiplied by that inverse.
Thus the indicated tensor would vanish in \(U(G)\otimes_{K_A}U(G)\).

But \(f\) is a nontrivial idempotent, and no embedded division field contains such an element.
Hence \(1,f\) are right-linearly independent over \(K_A\).
Extend them to a right \(K_A\)-basis of \(U(G)\) and take a right-linear functional sending \(f\) to one and \(1\) to zero.
Its tensor product with the identity sends \(f\otimes1-1\otimes f\) to one, so this tensor is nonzero.
This contradiction excludes the first vertex membership.
The identical argument with \(K_B=\mathbb C(b,c)\) excludes the second.

This calibration checks the actual omitted hypothesis and rejects this particular candidate for the stronger intersection statement.
It does not replace an arbitrary vertex by an abelian one in the original problem.
The canonical \(L^2\)-to-affiliated inclusion uses the retained [finite-trace foundations](../audits/literature/MSY23/Yin_U004.md#msy23-u004); the tensor and fraction-field argument is given directly here.

### Remaining unrestricted interface

The exact intersection theorem applies when every primitive in both actual vertex-boundary representations has the specified finite edge-coset legs.
A failure of the full intersection identity, if it exists, must escape that condition in at least one representation.
The cyclic operator above shows why translated coefficient cancellations and norm approximation alone do not supply the missing algebraic primitive.
Its checked central-edge calibration lacks both vertex memberships, so it is not a counterexample to the full intersection statement.

The nonflatness calculation concerns \(\ell^2(G)\) over the ordinary group ring.
The Tor group in the source concerns \(U(G)\) over an amalgam of regular closures.
Those objects and conclusions are distinct.
The unrestricted algebraic tensor injection, the needed vertex-rank premises and the source's later regular-closure comparison remain open here.
Even a cyclic-edge permanence theorem would not cover every torsion-free group automatically.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:21 |
| status | open |
| reason | The restricted exact vertex intersection, its induced-module proof and the explicit nonextension controls await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact finite-coset-leg intersection, uniqueness of the finite-rank edge primitive, and the precise nonflatness and nonclosedness controls. |
| argument | [Argument](#argument) | Whole induced-module, Bass--Serre, balanced-operator and explicit cyclic argument, with the original vertex-membership and Tor boundaries retained. |

### Decision reviewed-cyclic-coset-intersection

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:39 |
| status | proved |
| reason | Independent review verifies the exact restricted intersection and uniqueness, both module embeddings and tensor directions, and all stated nonextension controls. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire finite-coset-primitive intersection and uniqueness theorem, cyclic-edge generality, nonflatness and explicit cyclic and central-edge controls. |
| argument | [Argument](#argument) | Complete induced-module and tree proof, operator quotient, cyclic obstruction and source comparison at the stated restricted scope. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0270_v1.md#exact-intersection-with-finite-cyclic-coset-legs) | Whole statement and argument, exact original source passages and both primitive-decomposition requirements; no unrestricted intersection or Tor conclusion. |

## Current assessment

[Selected decision](#decision-reviewed-cyclic-coset-intersection)
