---
author: Yin
---

# Character selection on finite commutators without a subgroup lifting the quotient

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0008](../tasks/Yin_T_A0008_v2.md#contract).
It uses the [compatible ranks of C663](Yin_C_A0663_v1.md#statement) at all precisions and the [character selection of C601 (5)](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group).
One cannot in general represent all the quotient labels of a test in a subgroup with bounded finite subgroup orders.
We first discard the labels moving infinitely many elements of an abelian normal subgroup by distinct commutators.
This requires a test on the whole coefficient family in the completion.
An obstruction to the test after discarding labels would pull back to one before discarding them.
For stable finiteness the same obstruction can be pulled back across a locally finite quotient kernel.

## Statement

Let \(G\) be a discrete group with \(D(G)\), and let \(U\) be \(G\) or the intersection \(S\) of kernels of maps from \(G\) to sofic groups.
As in [A0008](../tasks/Yin_T_A0008_v2.md#original-question), \(D(G)\) uses left convolution, regular trace summed on matrix diagonals and zero singular values omitted.
Let \(R\triangleleft U\) be locally finite and suppose every finitely generated subgroup of \(U/R\) is finitely presented, elementary amenable and has bounded finite subgroup orders.

1. If \(R\) is abelian and \(U/R\) torsion-free, then \(\mathrm{EF}_p(G)\) holds at every prime and hence \(\mathrm{SF}_+(G)\) holds.
2. At a fixed prime \(p\), suppose the largest normal \(p\)-subgroup \(P=O_p(R)\) has a continuous increasing series
   \[
        1=P_0\le P_1\le\cdots\le P_\lambda=P,\qquad
        P_\alpha\triangleleft U,\qquad P_{\alpha+1}/P_\alpha
                              \ \text{abelian}.                        \tag{1}
   \]
   Continuity means taking the union at each limit ordinal.
   Then \(k'G\) is stably finite for every field \(k'\) of characteristic \(p\).
   This includes \(P\) solvable by using its derived series in reverse order.
   If the condition holds at each prime, for example when \(R\) is solvable, then \(\mathrm{SF}_+(G)\) follows.

No splitting or subgroup mapping onto \(U/R\) with bounded finite subgroup orders is assumed.
The argument uses finite presentability for subgroups of the quotient, with no bound on the sizes of their presentations.

## Argument

### Finite coefficients and a test at a prescribed precision

Use \(k=\mathbb F_p\) and a family at \(p\) on \(U\) as in C663, with \(f_n\) denoting \(n\) times the rank at height \(n\), \(\rho=f_1\).
Write
\[
  \mathcal B_O(V)=\varprojlim_j (O/p^j O)V
\]
for a group \(V\) and a finite coefficient ring extension \(O\) of \(\mathbb Z_p\) specified below.
Such families have finite support modulo every \(p^j\).
Restriction to a subgroup keeps the corresponding coefficients, and passage to a quotient sums within cosets, both defined at every finite height.
We use families \(x\in\mathcal B_{\mathbb Z_p}(U)\) satisfying
\[
       f_n(x)=0\quad(n\ge1),\qquad
          |\operatorname{supp}(x\bmod p^j)|\le C^j\quad(j\ge1)          \tag{2}
\]
for some \(C\) depending on \(x\).
These form an additive group stable under both left and right multiplication by group elements, by the rank axioms and the support bound.
The support estimate persists under both operations on coefficients just described.

We may work with the integers \(O\) in a finite extension obtained by adjoining roots of unity of prescribed orders to \(\mathbb Q_p\).
For clarity, roots of order prime to \(p\) can be taken in an unramified extension constructed by lifting the minimal polynomial of a generator of a finite splitting field over \(k\) to a monic polynomial over \(\mathbb Z_p\).
The finite field has a generator since its multiplicative group is cyclic, by the bound on roots of \(X^d-1\) and the decomposition of a finite abelian group into cyclic factors.
The resulting ring is finite free and complete, with residue field \(k_1\) this splitting field.
Everything nonzero in the ring is \(p\) to a power times a unit, since an inverse modulo \(p\) lifts by a geometric series.
Simple roots lift uniquely by successively correcting modulo \(p^j\) using the invertible derivative.
In particular the roots of orders prime to \(p\) multiply as in the residue field.

One can then adjoin \(\zeta_{p^s}\) with \(\varpi=1-\zeta_{p^s}\).
For \(s>0\) the degree is \(e=(p-1)p^{s-1}\), with \(\varpi^e\) a unit times \(p\) and \(O/\varpi O=k_1\).
Indeed the cyclotomic polynomial after this shift has constant term \(p\) and modulo \(p\) is a unit times \(X^e\).
In the free quotient by this polynomial the reduction modulo \(p\) is local with nilpotent parameter \(\varpi\), so any element of nonzero residue modulo \(\varpi\) is a unit, again by lifting an inverse.
The relation gives the stated unit times \(p\), and every nonzero element is a power of \(\varpi\) times a unit by separatedness.
This also gives the domain property, since \(p\) is a non-zero-divisor.
For \(s=0\) take \(\varpi=p,\ e=1\).
Use \(v(p)=1\) and \(v(0)=+\infty\), as in [C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros).
We work in common finite extensions in an algebraic closure, enlarging the unramified and cyclotomic levels as needed.
For example to include an earlier unramified ring one can lift its chosen residue generator in the larger one using the same monic polynomial and the invertible derivative.
The resulting maps are injective by the descriptions of powers of the uniformizer.

Use a \(\mathbb Z_p\)-basis for multiplication matrices of elements of \(O\), and replace coefficients in \(\mathcal B_O(U)\) by these matrices for the ranks \(f_n\).
A square coefficient matrix over \(O U\) whose reduction on the residue field \(k_1\) has full \(\rho\) after expansion in a \(k\)-basis has full first rank on expansion over \(\mathbb Z_p\).
Indeed the layers of \(O/pO\) by powers of \(\varpi\) are copies of \(k_1\), so the triangular rank axiom applies.
This remains true after any further extension of these coefficient rings by using a basis of the enlarged residue field over the earlier one.
We use the same observations for a completed matrix when only its residues are being tested.
By [C680 (3)](Yin_C_A0680_v1.md#ranks-on-the-larger-ring), full first rank implies full rank at every height, using integral lifts at each height.
In particular right multiplication by that square matrix preserves the ranks.

For \(b\in\mathcal B_{\mathbb Z_p}(V)\) and \(s\in O V\), consider whether for some nonnegative integer \(d\) there exist
\[
       0\ne Y\in O D,\quad D\le V\text{ finite},\qquad W\in O V,\qquad
       b W-p^d s=\alpha+p^{d+1}r,\qquad Y\alpha=0,                     \tag{3}
\]
where \(\alpha,r\in\mathcal B_O(V)\).
Equivalently \(Y b W=p^d Y(s+p r)\) for some such \(r\).
In the first form we can require \(\alpha\in O V\).
Indeed split \(\alpha\) on cosets \(Dg\), each part killed separately, and keep only those meeting its finite support modulo \(p^{d+1}\).
The second form with the error on the right of \(Y\) is stronger than an unrestricted congruence after multiplication by \(Y\).

For \(V=U,\ b=x\) in (2), the data (3) are impossible if the residue of \(s\) on \(k_1\) has full first rank as above.
Use \(s+p r\) on the right, with full rank at every height.
The equality in (3) gives \(f_1(Y)=0\) by the shift of precision since \(f_{d+1}(x)=0\).
For \(n\ge1\) the [product bound of C673](Yin_C_A0673_v1.md#statement) gives
\[
   f_{n+1}(Y)
       = f_{n+d+1}(Y x W)
       \le f_n(Y)+f_{d+1}(x W)=f_n(Y).
\]
Here \(x\) acts by a scalar diagonal of the size of the coefficient module.
Thus \(Y\) has all ranks zero.
A nonzero entry of its multiplication matrix is a finite polynomial over \(\mathbb Z_p\).
Divide this entry by its common power of \(p\), retaining rank zero at every height by compatibility.
This contradicts the [finite support bound of C680 (4)](Yin_C_A0680_v1.md#ranks-on-the-larger-ring).

### Pulling the test back from a subgroup

Let \(A\triangleleft V\) be locally finite abelian, and put \(H=C_V^{\rm f}(A)\) as in [C684](Yin_C_A0684_v1.md#statement).
Let \(b\in\mathcal B_{\mathbb Z_p}(V)\) have the exponential support bound in (2).
Suppose (3) holds in \(H\) for \(b|_H\) with \(s\in OH\).
We prove that (3) then holds for \(b\) in \(V\) with the same \(s\), allowing a larger \(d\) and a finite extension of \(O\).

Set \(l=d+1\).
For an integral nondecreasing exponential envelope \(N(j)\) of the support counts of \(b\), use \(c=D(l)\) in [C601 (5)](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group).
Its required series of reciprocal logarithms diverges by the exponential bound.
Take \(j=l+c\) and let \(B\) be the finite set of labels visible in \(b\bmod p^j\).
Write \(\beta_g(t)=g t g^{-1}\) for the action on \(A\).

The subgroup \(A_0\) of \(A\) centralizing \(D\) and \(B\cap H\) has finite index.
The intersection \(A_1=A_0\cap\bigcap_{g\in B}\beta_g^{-1}(A_0)\) still has finite index.
For \(g\in B\setminus H\), the map \(t\mapsto\beta_g(t)t^{-1}\) has infinite image on \(A_1\) since it is a homomorphism with infinite-index kernel there.
Choose one finite subgroup \(T\le A_1\) so that each of these images on \(T\) has order greater than \((1+|B|)|D|\), by taking finitely many distinct values for each.
Put \(F=\langle T,\beta_g(T):g\in B\rangle\le A_0\).
In particular \(F\) is finite abelian and centralizes \(D\).

Choose a character \(\chi\) of \(F\) into the roots of unity such that
\[
      X=\sum_{f\in F}\chi(f)^{-1}f,\qquad YX\ne0,\qquad
      u(g):t\mapsto\chi(\beta_g(t)t^{-1})\ \text{is nontrivial on }T
                                                  \quad(g\in B\setminus H).
                                                                         \tag{4}
\]
To see this first prescribe its restriction to \(F\cap D\).
For at least one such character the product of \(Y\) with the corresponding character sum on \(F\cap D\) is nonzero, since the sums of all characters add to the group order times the identity in characteristic zero.
Every extension then gives \(YX\ne0\) by expanding \(X\) on representatives of \(F/(F\cap D)\), which occupy distinct \(D\)-cosets.
Extensions exist and form a translate of the dual group of \(F/(F\cap D)\), by [extension into the divisible group of roots](../audits/literature/Hun74/Yin_U003.md#proof-audit).
For a uniform such extension, the probability of being trivial on any prescribed subgroup is either zero or the reciprocal of the order of its image in this quotient.
Indeed the characters of a finite abelian group separate points and their number equals its order by cyclic decomposition.
Thus for each unwanted \(g\) the failure probability is less than \(1/(1+|B|)\), and a choice satisfies all conditions.
For \(g\in B\cap H\) the character \(u(g)\) is trivial by construction.

Apply C601 (5) with coefficients \(b_g\) for \(g\in B\) and with the map to the \(p\)-primary part of the dual group of \(T\) given by projecting \(u(g)\).
Multiply the resulting function by the indicator of the identity on the prime-to-\(p\) part of that dual.
This indicator is the average of all characters there, of denominator prime to \(p\).
By the finite double dual identification, the resulting function has the form
\[
             L(\psi)=\sum_{t\in T} a_t\psi(t),\qquad
             v(a_t)\ge-c,\qquad L(1)=1,\qquad
             v\big(b_g L(u(g))\big)\ge l\quad(g\in B\setminus H).
\]
Set \(Z=p^c\sum_{t\in T}a_t\chi(t)^{-1}t\in O T\), enlarging the coefficient ring if necessary.
For each \(g\in B\) we have \(X g t=X\beta_g(t)g=\chi(\beta_g(t))Xg\), so
\[
                            X b Z=p^c X\big(b|_H+p^l r_0\big)           \tag{5}
\]
with \(r_0\in\mathcal B_O(V)\).
Indeed the indicated formula holds on \(B\) by the bounds for \(L\), and the omitted terms of \(b\) are already divisible by \(p^{c+l}\) before left multiplication by \(X\).

Now \(Y X=X Y\) lies on the finite subgroup \(DF\) and is nonzero by (4).
Multiply (5) on the left by \(Y\) and on the right by \(W\).
Using \(Y(b|_H)W=p^dY(s+p r)\) and \(l=d+1\) gives
\[
                        (YX)b(ZW)=p^{d+c}(YX)(s+p r')
\]
with \(r'\in\mathcal B_O(V)\).
This is (3) in \(V\).
The finite set \(B\) was chosen only after fixing the uniform character cost.

### Pulling the test back from a quotient

Let \(N\triangleleft V\) be locally finite and \(\pi:V\to V/N\).
Suppose (3) holds in \(V/N\) for \(\pi(b)\).
It holds in \(V\) for \(b\) and for **any prescribed lift** \(s'\in O V\) of \(s\), with the same \(d\).
Take finite lifts \(Y',W',\alpha'\) of \(Y,W,\alpha\), using the truncation following (3).
Choose \(r'\) lifting \(r\), for example by taking one representative of each coset.
The element
\[
                       b W'-p^d s'-\alpha'-p^{d+1}r'
\]
has zero projection, hence is congruent modulo \(p^{d+1}\) to some \(z\in O V\) with \(\pi(z)=0\).
Indeed truncate on finitely many labels and correct each remaining coset sum by a multiple of \(p^{d+1}\) on one label.

Both \(Y'\alpha'\) and \(Y'z\) are finite and project to zero.
As in the [finite norm calculation of C684](Yin_C_A0684_v1.md#finite-idempotents-after-a-quotient), some finite \(F\le N\) gives \(X_F Y'\alpha'=X_F Y'z=0\) for \(X_F=\sum_{f\in F} f\).
Then (3) holds with \(X_F Y',W',s'\) in place of \(Y,W,s\), taking \(\alpha'+z\) in place of \(\alpha\).
Here \(X_F Y'\ne0\) since it projects to \(|F|Y\) in characteristic zero.
Its support is in a finite subgroup, since the preimage of \(D\) is locally finite by the finite index argument of C684.
This proves the assertion.

### Passing through an increasing series

For (1) start with \(L_0=U,\ N_0=1,\ V_0=U\).
Inductively put \(N_\alpha=L_\alpha\cap P_\alpha,\ V_\alpha=L_\alpha/N_\alpha\).
Take \(L_{\alpha+1}\) to be the preimage in \(L_\alpha\) of
\[
       C_{V_\alpha}^{\rm f}(A_\alpha),\qquad
       A_\alpha=(L_\alpha\cap P_{\alpha+1})/N_\alpha .
\]
This is a restriction as above since \(A_\alpha\) is an abelian locally finite normal subgroup.
It contains \(A_\alpha\), so the next group \(V_{\alpha+1}\) is obtained from the restricted group by projecting away \(A_\alpha\).
At limits take intersections of the \(L_\alpha\)'s.
All \(L_\alpha,N_\alpha\) are normal in \(U\), by induction since the indicated finite-index condition is invariant under the conjugations by \(U\).
The \(N_\alpha\)'s increase and are contained in all subsequent \(L\)'s, and at a limit their union is the new \(N_\alpha\) by continuity of (1).

For \(x\) in (2) put \(b_\alpha\) equal to \(x|_{L_\alpha}\) projected to \(V_\alpha\).
At a successor this is precisely restriction followed by quotient on \(b_\alpha\), since the subgroup used for restriction has preimage containing \(N_\alpha\).
Fix any \(s_0\in O L_\lambda\) whose residue has full first rank on \(U\) after coefficient expansion, and let \(s_\alpha\) denote its image in \(O V_\alpha\).
We use the inclusion \(L_\lambda\le L_\alpha\) and then projection to \(V_\alpha\).
Then (3) is impossible for \(b_\alpha,s_\alpha\) at every stage, by transfinite induction.
The start is (2), and at a successor the two pullbacks just proved give the result, prescribing the image of \(s_0\) as the lift from the quotient.
All assertions allow the coefficient enlargements described above.

At a limit \(\gamma\), data (3) use only the finite group \(D\), the finitely many labels of \(Y,W,s_\gamma,\alpha\) with \(\alpha\) truncated as above, and the support of \(x\) modulo \(p^{d+1}\).
Choose representatives in \(L_\gamma\) for the labels of \(D,W,\alpha\).
The multiplication table of \(D\) on these representatives holds modulo \(N_\eta\) for some \(\eta<\gamma\), since there are finitely many relations and \(N_\gamma=\bigcup_{\eta<\gamma}N_\eta\).
Distinct labels at the limit remain distinct at all earlier stages.
All labels of \(x\) at this precision outside \(L_\gamma\) are discarded by a sufficiently late stage below \(\gamma\).
For the remaining labels, the representatives just chosen and the actual labels of \(s_0\), every equality of products needed in (3) at the limit likewise already holds sufficiently late below \(\gamma\).
Here one compares \(Y\alpha=0\) exactly on finite sums and \(b_\gamma W-p^d s_\gamma-\alpha=0\) only modulo \(p^{d+1}\).
Thus data (3) would exist at that earlier stage, a contradiction.

### From the series to stable finiteness

Put \(V=V_\lambda\) and write \(\pi:L_\lambda\to V\).
Let \(I\) consist of all reductions modulo \(p\) of the \(b_\lambda\) just obtained from (2).
It is a two-sided ideal of \(kV\), by multiplication by labels in \(L_\lambda\) before restriction and projection.
It satisfies [C684 (2)](Yin_C_A0684_v1.md#an-exclusion-preserved-by-coefficient-restriction) with
\[
              \Sigma=\{\pi(s):s\in kL_\lambda,\ \rho(s)=1\}.
\]
Indeed if \(\bar b_\lambda=e\,\pi(s)\) with \(e\ne0\) an idempotent on a finite subgroup of \(V\), lift \(e\) to an idempotent \(E\) on that subgroup over \(\mathbb Z_p\) by [C684](Yin_C_A0684_v1.md#finite-idempotents-after-a-quotient).
For an integral lift \(s_0\) of \(s\), write \(b_\lambda=E\pi(s_0)+p r\).
Multiplying on the left by \(E\) gives (3) with \(Y=E,\ W=1,\ d=0\), a contradiction.

The image \(M=\pi(L_\lambda\cap R)\) is a normal subgroup of \(R/P\) under the natural inclusion \(V\hookrightarrow U/P\).
Hence \(O_p(M)=1\) since it is characteristic in \(M\) and \(O_p(R/P)=1\).
Apply the [three restrictions of C684](Yin_C_A0684_v1.md#three-normal-subgroups-of-a-locally-finite-group) to \(M\triangleleft V\), obtaining \(H\le V\) with the same exclusion for \(I_H=\{a|_H:a\in I\}\).
Each finitely generated \(B\le H\) has finite orbits on \(M\) by conjugation.
This is the [finite orbit argument of C684](Yin_C_A0684_v1.md#finite-orbits-after-the-restrictions) applied with \(q_i=h_i\) and \(m_i=1\) there.
Indeed the argument only uses finite generation and the finite-index centralizer conditions on the three subgroups up to that conclusion.

Choose lifts of generators of \(B\) in \(L_\lambda\) and let \(B^+\) be the subgroup they generate.
We verify that \(B^+\) has finite orbits on \(R\cap L_\lambda\).
First it has finite orbits on each \(N_\alpha\).
On \(N_{\alpha+1}/N_\alpha=A_\alpha\), generators centralize a common subgroup of finite index by construction of \(L_{\alpha+1}\).
The induced action has finite image by the [finite index argument of C684](Yin_C_A0684_v1.md#finite-orbits-after-the-restrictions) with a pointwise fixed subgroup of finite index.
At a limit each element belongs to an earlier \(N_\alpha\).

For the successor step use the following elementary observation.
If a finitely generated group acts on a locally finite group with finite orbits on a normal invariant subgroup and on the quotient, then it has finite orbits on the group.
For a given element \(u\), the stabilizer of its coset is of finite index, hence finitely generated.
For a finite symmetric set of generators \(g\) of that stabilizer take \(u^{-1}g(u)\) in the invariant subgroup.
The orbits of these finitely many differences generate a finite invariant subgroup by local finiteness.
The stabilizer sends \(u\) into the product of \(u\) with this finite subgroup, by induction on words.
This proves the observation.
It completes the induction on \(N_\alpha\) and then applies to \(R\cap L_\lambda\) with quotient \(M\).

The projection of \(B^+\) to \(U/R\) is finitely presented by assumption.
Consequently \(B^+\cap R\) is normally generated in \(B^+\) by finitely many elements.
Indeed write a finite presentation on the images of the chosen generators by adding the new generators and their expressions in the original ones, expressing the old generators in the new ones and eliminating the old generators.
The finitely many resulting relators evaluated in \(B^+\) normally generate the kernel.
Each of these elements has finite orbit by what was just proved.
Their conjugates therefore generate a finite subgroup of \(R\).
This proves that \(B^+\) is elementary amenable with bounded finite subgroup orders, by taking the finite extension kernel and the assumed bound in its image.
The same is true of \(B\) since the kernel of \(B^+\to B\) is finite.

Every regular element of \(kB\) lifts to a regular element of \(kB^+\) by [C591 v2](Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) on both sides, since the kernel lies in \(P\) and is a finite \(p\)-group.
By [C683](Yin_C_A0683_v1.md#statement) these lifts have rank one.
Thus \(I_H\) meets the [fixed column criterion of C684](Yin_C_A0684_v1.md#passing-from-the-exclusion-to-fixed-columns) with \(B_0=B\).
No finite square matrix over \(I\) fixes a nonzero column over \(kV\).

Write \(I_0\) for the reductions in \(kU\) of (2).
Then \(I\) is the projected ideal of the coefficient restriction of \(I_0\) to \(L_\lambda\).
The kernel \(N_\lambda\) is locally finite of \(p\)-power orders, so [C591 v2](Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) gives the same fixed column exclusion for the restricted ideal on \(L_\lambda\).
Compressing a putative fixed column over \(kU\) to its finitely many occupied positions on the cosets of \(L_\lambda\) as in C684 gives the exclusion for \(I_0\).
This last argument needs only one compression, even for an infinite series.

### The families supplied by rational evaluation

Use the compatible ranks of [C680](Yin_C_A0680_v1.md#ranks-on-the-larger-ring) factoring at \(p\) through \(\mathcal A_U/p^n\mathcal A_U\) with the larger ring of [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups).
For every \(x\) in the kernel of the [evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) and every \(t\in G\), the restriction \(b=(t^{-1}x)|_U\) satisfies (2).
Indeed each integral lift at height \(n\) of this restriction lies in \(p^n\mathcal A_U\) by C604 (1), and the required support bound is [C597 (7)](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup).
This also applies after multiplying by an arbitrary group label on the right, since the evaluation kernel is a two-sided ideal.

For part 2 now apply the [fixed column argument of C683](Yin_C_A0683_v1.md#the-fixed-column-over-the-sofic-radical) on \(U\) using \(I_0\).
Its required coefficients \((u^{-1}zv)|_U\) for entries \(z\) of a modular idempotent defect all lie in \(I_0\) by the preceding paragraph.
A nonzero defect would give a nonzero fixed column, which was excluded.
The [field specialization of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) proves the stated conclusion.

### A character of the kernel in a finitely generated subgroup

We prove part 1 in a form that isolates exactly the full ranks needed.
Let \(R\triangleleft U\) be locally finite abelian with torsion-free elementary amenable quotient and write \(C=C_U^{\rm f}(R)\).
For the moment suppose that for each finitely generated \(H\le C\) and each finite extension \(k_1/k\) every element of \(k_1H\) acting injectively on finite columns has full \(\rho\) on expansion in a \(k\)-basis of \(k_1\).
Here and below acting injectively refers to multiplication from the left.

This hypothesis follows under the finite presentation assumption.
Indeed \(H\) has finite image in the automorphisms of \(R\) by [C684](Yin_C_A0684_v1.md#finite-orbits-after-the-restrictions), since a common subgroup of finite index is fixed pointwise by its generators.
As in the preceding finite presentation argument, \(H\cap R\) is finite.
Thus \(H\) is elementary amenable with bounded finite subgroup orders, so [C683](Yin_C_A0683_v1.md#statement) extends the rank to its right Artinian ring of fractions.
The expanded matrix over \(kH\) is injective on finite columns by hypothesis on the element.
Clearing a common right denominator proves it remains injective on columns over that ring of fractions.
It is then invertible, by the descending chain condition on the finite free right module, so it has full rank.

We will use that a crossed product over a field with a torsion-free elementary amenable group is a domain.
This is the case \(H=G\) torsion-free and \(R\) a field in [Kropholler, Linnell and Moody, Lemma 4.1(i),(ii), pp. 679–680](../literature/pdf/KLM88.pdf#page=5).
Indeed the finite-index condition has index one, the finite normal subgroup and all finite subgroups are trivial, and a field is simple Artinian.
The right quotient ring is simple Artinian and its Grothendieck group of finitely generated right modules is generated by the regular module, since the only induction in (ii) is from the field.
For a matrix ring of size \(m\) over a division ring the regular module is the sum of \(m\) copies of the simple row module, whose multiplicity gives the Grothendieck group \(\mathbb Z\).
Hence \(m=1\) and the original crossed product embeds in a division ring.
Only scalar twisting of the products of group representatives will be needed.

Take \(b\) from (2) and fix \(j\ge2\).
Let \(H\le C\) be generated by the labels of \(b|_C\) visible modulo \(p^j\) and put \(T=H\cap R\).
The action of \(H\) on \(T\) has finite image, and each individual automorphism \(\beta\) in the image has finite commutator set
\[
                            \{\beta(t)t^{-1}:t\in T\} .
\]
In fact the map is a homomorphism with kernel of finite index since \(T\le R\) and \(H\le C\).
Choose representatives \(h_q\) for the finitely many occupied degrees \(q\) in \(H/T\), taking \(h_1=1\) for the identity degree, including it even if unoccupied.
Choose a finite \(H\)-invariant subgroup \(F\le T\) containing all differences \(g h_q^{-1}\) for visible \(g\) of degree \(q\).
Also include in \(F\) one preimage in \(T\) for each value of each of the finitely many commutator maps above.
These requirements are possible by finiteness of the action and local finiteness.
In particular the commutator sets themselves are contained in \(F\).

Take \(a\in\mathbb Z_p H\) retaining just the visible terms of \(b|_C\), so \(b|_C\equiv a\bmod p^j\).
We claim for every character \(\chi\) of \(F\) into the roots of unity that
\[
                     v\left(\sum_{f\in F}a_f\chi(f)\right)>j-1 .        \tag{6}
\]
As usual the valuation of zero is infinite.
Write \(F=F_p\times F'\) for the \(p\)-primary and prime-to-\(p\) factors and denote by \(\chi'\) the restriction to \(F'\).
Use a coefficient ring \(O\) containing the values, uniformizer \(\varpi\) and residue field \(k_1\) as above.
Put
\[
       Y=\sum_{f\in F}\chi(f)^{-1}f,\qquad
       e'=\frac{1}{|F'|}\sum_{f\in F'}\chi'(f)^{-1}f .
\]
The second sum is an idempotent and \(Y e'=Y\).
Let \(H'\le H\) be the stabilizer of \(\chi'\).
It contains \(T\) and has finite index in \(H\), so it too is finitely generated.
For \(h\notin H'\), \(Y h e'=0\), since right multiplication on \(Y\) by \(h e' h^{-1}\) evaluates a nontrivial character average.
For \(h\in H'\) this gives \(Y h e'=Y h\).
Consequently
\[
               Y a e'=Y\sum_{q:\,h_q\in H'}\lambda_q h_q,\qquad
               \lambda_q=\sum_{f\in F}a_{f h_q}\chi(f).
\]
The coefficient \(\lambda_1\) is the sum in (6).

Suppose (6) fails.
The minimum of the valuations of the displayed \(\lambda_q\)'s is then \(v(\mu)\le j-1\) for some \(\mu\) a power of \(\varpi\).
Set
\[
            s=e'\sum_{q:\,h_q\in H'}(\lambda_q/\mu)h_q+1-e'
                       \ \in O H'.
\]
This choice gives (3) for \(b|_C\), with \(d=j-1\) and \(W=(p^{j-1}/\mu)e'\).
Indeed \(W\) is integral in \(O F\), \(Y a W=p^{j-1} Y s\), and replacing \(a\) by \(b|_C\) only adds \(p^j\) times a right multiple of \(Y\).

### Nonvanishing of the residue on the character component

We check that the reduction of \(s\) in \(k_1 H'\) acts injectively.
Write \(T_p\) for the \(p\)-primary part of \(T\) and \(T'\) for the prime-to-\(p\) part.
The image of \(e'\) modulo \(\varpi\), denoted by \(e_0\), is central in \(k_1 H'\) by the choice of \(H'\).
In the quotient by \(T_p\) the complementary component of \(s\) is the identity.
On the \(e_0\)-component it suffices to check injectivity of
\[
             \sum_{q:\,h_q\in H'}\overline{\lambda_q/\mu}\ e_0 h_q
                     \quad\text{in }e_0 k_1[H'/T_p].
\]
Bars here mean reduction modulo \(\varpi\) and labels are read in this quotient.

The coefficient algebra \(e_0 k_1 T'\) is central in this component.
Indeed for \(h\in H'\) the character \(\chi'\) is trivial on all commutators \(h t h^{-1}t^{-1}\) with \(t\in T'\).
These values lie in \(F'\), and every such value is realized on \(F'\) since one preimage was chosen in \(F\) and its prime-to-\(p\) part suffices.
Now use invariance of \(\chi'\) on \(F'\).
This proves the centrality since multiplication by that commutator on \(e_0\) gives the identity of the component.

Use coset representatives of \(H'/T\) starting with the indicated \(h_q\)'s.
They give a basis over \(e_0 k_1 T'\) on this component, with unit products twisted by elements of \(T'\).
For any nonzero potential kernel polynomial, take a finite subgroup of \(T'\) containing \(F'\), all the labels in its coefficients and all twisting elements for products of the two finite degree sets in question.
Its algebra over \(k_1\) is a product of fields by the [cyclic decomposition in C680](Yin_C_A0680_v1.md#a-single-left-character-sum).
Some finite field component detects a nonzero coefficient of the putative kernel polynomial and sends \(e_0\) to one.
Equivalently it gives a character on that finite group into the multiplicative group of an algebraic closure of \(k_1\).
Extend it to \(T'\) by [divisibility](../audits/literature/Hun74/Yin_U003.md#proof-audit).
The entire coefficient algebra therefore maps to that algebraic closure, and the crossed product maps to the scalar twisted group algebra on \(H'/T\) by specializing all its unit twisting factors.
Associativity is preserved since the original coefficient algebra was central.
Our displayed multiplier remains nonzero under this map because at least one normalized coefficient has nonzero residue and the degrees are distinct.
Its product with the detected polynomial is nonzero by the crossed product domain result for the torsion-free elementary amenable group \(H'/T\).
This contradiction proves injectivity in the quotient by \(T_p\).

The [injectivity criterion of C591 v2](Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) for the locally finite \(p\)-group \(T_p\) lifts injectivity to \(k_1 H'\), by expanding over \(k\) for this finite field.
Our full rank hypothesis for \(H'\) now applies.
Pulling (3) back from \(C\) gives impossible data on \(U\) by (2).
This proves (6).

### Recovering the individual coefficient

Take the families \(b=(t^{-1}x)|_U\) supplied by rational evaluation above.
For any \(l\ge1\) use the character cost \(D(l)\) of [C601 (5)](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) for the support envelope of \(b\).
Choose \(j\ge l+D(l)+1\) and use (6) for the corresponding \(F\).
The same bound holds on replacing \(a_f\) by \(b_f\), since all differences are divisible by \(p^j\).
Average over the characters on \(F'\) with a character of \(F_p\) fixed.
The averaging denominator has valuation zero, giving
\[
                         v\left(\sum_{f\in F_p}b_f\chi(f)\right)
                                     \ge l+D(l)
\]
for each character of \(F_p\).
By the character combination of C601 (5) for the identity map on \(F_p\), a linear combination of these sums of cost at most \(D(l)\) isolates the identity term modulo \(p^l\).
In detail the resulting weight is one at the identity, and every other weighted term has valuation at least \(l\).
The whole combination has valuation at least \(l\), whence \(v(b_1)\ge l\).
The finite group may change with \(j\) since the cost is uniform.
Thus \(x_t=b_1=0\) for all \(t\in G\).
The [other direction of the zero test and the pivot assertion of C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) give part 1.

### Scope and checked sources for the character argument

In this argument the first rank is used on the residue of the particular right multiplier in (3).
The vanishing assumption (2) concerns every precision and exponential support growth.
The first rank alone need not supply those hypotheses.
For part 2 the ascending series is used on \(O_p(R)\), while the other parts of the locally finite group enter through C684.
The argument supplies no ascending series as in (1) for an arbitrary locally finite \(p\)-group.

The delegated researcher checked [Kropholler, Linnell and Moody](../literature/pdf/KLM88.pdf#page=5) in the publisher original on 15 December 2026 UTC, pp. 675–680 and 683–684, for the crossed product convention, the right quotient convention and Lemma 4.1(i),(ii).
The field and index-one specialization above uses the two assertions of this lemma on crossed products, since the statement of Theorem 1.4 alone concerns ordinary group algebras.
This comparison checks the statements and substitutions without a new proof audit of the paper.

## Current assessment

[Selected decision](#decision-reviewed-character-selection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:44 |
| status | open |
| reason | The character argument is designed to avoid a subgroup lifting the quotient. The proof at one group, including the transfinite series for the second assertion and its reliance on finite presentations, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Evaluation faithfulness under the first hypothesis on the locally finite kernel and stable finiteness under the indicated increasing series at a prime. Both require the stated conditions on finitely generated subgroups of the quotient. |
| argument | [Argument](#argument) | Coefficient rings, the precision test, both ways to pull it back, the limit stages, finite presentations and lifting regular elements, the character argument and the two conclusions for one group. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Compatible rank hypotheses. |
| dependency | [C597](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Valuation convention and exponential support envelope. |
| dependency | [C601](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform cost in selecting a linear combination of characters at a prescribed precision. |
| dependency | [C680](Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Full first rank, the fixed support inequality, factorization through the overring and the finite field decomposition. |
| dependency | [C673](Yin_C_A0673_v1.md#statement) | Multiplication at two precisions. |
| dependency | [Hungerford](../audits/literature/Hun74/Yin_U003.md#proof-audit) | Extension of a character on a subgroup of a finite abelian group. |
| dependency | [C684](Yin_C_A0684_v1.md#an-exclusion-preserved-by-coefficient-restriction) | The exclusion, three restrictions, their finite-orbit conclusion, norm on a quotient and fixed column argument. |
| dependency | [C683](Yin_C_A0683_v1.md#statement) | Regular elements of the chosen subgroup and passage to a fixed column. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) | Lifting injectivity for a locally finite normal group of prime power torsion. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Division after restriction to the indicated subgroup. |
| dependency | [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Evaluation homomorphism, zero test and field specialization. |
| dependency | [Kropholler, Linnell and Moody](../audits/literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) | Lemma 4.1(i)–(ii) for the twisted group algebra over a field with torsion-free elementary amenable group. |

### Decision reviewed-character-selection

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:05 |
| status | proved |
| reason | The two assertions follow under the stated local hypotheses on the quotient and the respective normal subgroups. The review verifies the position of the error after taking the character sum, the limit stages and the passage to the larger group. Its example also exhibits the issue with lifting all quotient labels into a subgroup of bounded finite subgroup orders. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Evaluation faithfulness under the first hypothesis on the locally finite kernel and stable finiteness under the indicated increasing series at a prime. Both require the stated conditions on finitely generated subgroups of the quotient. |
| argument | [Argument](#argument) | Coefficient rings, the precision test, both ways to pull it back, the limit stages, finite presentations and lifting regular elements, the character argument and the two conclusions for one group. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Compatible rank hypotheses. |
| dependency | [C597](Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Valuation convention and exponential support envelope. |
| dependency | [C601](Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform cost in selecting a linear combination of characters at a prescribed precision. |
| dependency | [C680](Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Full first rank, the fixed support inequality, factorization through the overring and the finite field decomposition. |
| dependency | [C673](Yin_C_A0673_v1.md#statement) | Multiplication at two precisions. |
| dependency | [Hungerford](../audits/literature/Hun74/Yin_U003.md#proof-audit) | Extension of characters to the finite abelian group and to the possibly infinite abelian group in the character component argument. |
| dependency | [C684](Yin_C_A0684_v1.md#an-exclusion-preserved-by-coefficient-restriction) | The exclusion, three restrictions, their finite-orbit conclusion, norm on a quotient and fixed column argument. |
| dependency | [C683](Yin_C_A0683_v1.md#statement) | Regular elements of the chosen subgroup and passage to a fixed column. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) | Lifting injectivity for a locally finite normal group of prime power torsion. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Division after restriction to the indicated subgroup. |
| dependency | [C587](Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Evaluation homomorphism, zero test and field specialization. |
| dependency | [Kropholler, Linnell and Moody](../audits/literature/KLM88/Yin_U001.md#crossed-products-and-the-finite-orbits-of-simple-factors) | Lemma 4.1(i)–(ii) for the twisted group algebra over a field with torsion-free elementary amenable group. |
| review | [R637](../audits/reviews/Yin_R_A0637_v1.md#finding) | Independent verification of the full statement and argument including all uses of finite presentations, the two types of kernel and the example for the scope of the introduction. |
| support | [R637, source checks](../audits/reviews/Yin_R_A0637_v1.md#reused-findings-and-source-checks) | Robinson 2.2.3 and 14.1.3 for change of generating set and normal generation of the kernel, Hungerford V.5 and Stacks Tags 04GF, 06RR and 04GM for the coefficient extension and root lifts. |
