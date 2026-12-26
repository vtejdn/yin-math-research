---
author: Yin
---

# Finite joins of translates in an extension with amenable quotient

A delegated researcher for Yin tested the [original group question in S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for [A0003](../tasks/Yin_T_A0003_v3.md#contract) on 26 December 2026 UTC.
The question is whether every nonzero projection in the division closure of a finitely generated torsion-free group has finitely many group conjugates with join one.
The starting point is the [finite systems argument in C1896](Yin_C_A1896_v1.md#finite-systems-over-an-amenable-quotient).

## Statement

For a countable discrete group \(J\), use left convolution, the group trace \(\tau\), \(M_J=\mathcal N(J)\) and \(U_J=L^0(M_J)\) with affiliated operations.
Write \(D_J\) and \(R_J\) for the actual division and \(*\)-regular closures of \(\mathbb CJ\) in \(U_J\).
In particular inverses in \(D_J\) require an actual affiliated unit.
Write \(\operatorname{lp}(x)\) for the projection onto the closure of the range of \(x\).
Call \(x\) covered in \(J\) when some finite \(V\subseteq J\) satisfies
\[
                 \bigvee_{g\in V}g\operatorname{lp}(x)g^{-1}=1.           \tag{1}
\]
There is no lower spectral bound in this condition.
For \(A_J=D_J\) or \(R_J\) and \(x\in A_J\),
\[
             (1)\quad\Longleftrightarrow\quad
                  1\in\mathbb CJ\,x A_J,                                \tag{2}
\]
where products of additive spaces allow finite sums.
Indeed the row with entries \(gx\) has full left support exactly when its Gram matrix \(d=\sum_{g\in V}gxx^*g^{-1}\) is an affiliated unit.
The identity \(1=dd^{-1}\) proves the forward direction by inverse closure, and every such sum factors through the corresponding row.
The same row argument applies to unbounded entries, using the polar decomposition in the affiliated matrix algebra.
Thus coverage implies fullness in \(A_J\), meaning \(A_JxA_J=A_J\).
The converse in general is left open.
For \(R_J\) the assertion for all nonzero scalars is equivalent to that for all nonzero projections, by taking range supports in the ring.
For \(D_J\) the scalar hypothesis below includes elements whose support is not known to be rational.

Let \(B\triangleleft G\), put \(Q=G/B\), and assume \(Q\) amenable.
No splitting is assumed.

1. If \(Q\) is finite, take either \(A_J=D_J\) throughout or \(A_J=R_J\) throughout.
   Assume every nonzero scalar in \(A_B\) is covered in \(B\).
   For every \(x\in A_G\), the least central projection of \(M_G\) supporting \(x\) belongs to \(\mathbb CG\,x A_G\).
   It is a join of finitely many group conjugates of \(\operatorname{lp}(x)\).
   Thus \(x\) is covered if and only if it is full, and the following are equivalent.
   * All nonzero projections in \(A_G\) are covered.
   * All nonzero scalars in \(A_G\) are covered.
   * \(A_G\) is simple.
   * \(A_G\) has no central projections other than zero and one.

2. Suppose every nonzero scalar in \(R_B\) is covered in \(B\).
   If each nonidentity coset induces an outer automorphism of \(R_B\), every nonzero scalar in \(R_G\) is covered in \(G\).
   Here inner means conjugation by a unit of the ring.
   Neither part 1 nor this assertion requires torsion-freeness.

3. Keep the hypothesis on \(R_B\), now assume \(G\) torsion-free and allow arbitrary actions.
   Define
   \[
   \begin{split}
     H&=\{g\in G:\{bgb^{-1}:b\in B\}\text{ is finite}\},\qquad
     \Delta=H\cap B=\operatorname{FC}(B),\\
     C&=\operatorname{FC}(H),\qquad
     L=\{\ell\in C:\ell^n\in\Delta\text{ for some }n\ge1\},
   \end{split}                                                          \tag{3}
   \]
   where \(\operatorname{FC}(J)\) denotes the subgroup of elements with finite conjugacy class in \(J\).
   The group \(H\) is amenable, \(\Delta\subseteq Z(H)\) and \(C\) is torsion-free abelian.
   For any nonzero \(x\in R_G\) failing (1), at least one of the following holds.

   * There is \(0\ne c\in\mathbb CH\) such that **every** finite \(V\subseteq H\) has a common \(0\ne v\in\mathbb CH\) with \(chv=0\) for all \(h\in V\).
   * There is a group \(E=\langle B,\ell_1,\ldots,\ell_k\rangle\) with \(\ell_i\in L\) and \(E/B\) finite abelian, and a nonzero central projection
     \[
                      p\in R_E\cap U_{E\cap L}\cap\mathbb CG\,xR_G
     \]
     which is not covered even in \(G\).
     In particular \(p\ne1\).

   Thus when \(\mathbb CH\) is right strongly prime, coverage for \(R_G\) is equivalent to coverage **in \(G\)** for all nonzero central projections of the indicated \(R_E\) lying in \(U_{E\cap L}\).
   In this equivalence it also suffices to test all nonzero projections in \(R_G\cap U_L\).
   If \(Q\) is torsion-free then \(L=\Delta\), so the second alternative is impossible.
   The same holds for any \(Q\) here if \(\Delta=1\), in particular when \(B\) has infinite conjugacy classes off the identity.
   In that case \(H\) is the centralizer of \(B\) in \(G\), since for \(b\in B\) and \(h\in H\) the commutator \(bhb^{-1}h^{-1}\) lies in \(H\cap B\).
   Right strong primeness holds in particular when \(\mathbb CH\) has no zero divisors, for instance when \(H\) is elementary amenable by [Kropholler, Linnell and Moody, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001).
   This use concerns the ordinary group ring over \(\mathbb C\).
   In particular an elementary amenable \(Q\) suffices for this group ring hypothesis since \(H/\Delta\le Q\) and \(\Delta\) is abelian.

The second alternative forces [an extra root on the original subgroup](#a-root-in-the-subgroup) and [one divergent integral determinant](#consequences-for-the-two-tasks) in the torsion-free class.
In part 1 for a torsion-free group, failure of (1) for a nonzero scalar in \(D_G\) forces the root to lie in \(D_B\) under the stated coverage hypothesis on \(D_B\).
There is no bound on rank denominators or on nilpotence indices in these assertions.

## Argument

### A minimal set of cosets

Take a section \(q\mapsto u_q\in G\) with \(u_1=1\).
For \(A=D\) or \(R\), let
\[
             T_A=\bigoplus_{q\in Q}A_B u_q\subseteq A_G,\qquad
             N_x=\mathbb CG\,x A_G.
\]
The sum is direct by the [coset separation in C1896](Yin_C_A1896_v1.md#finite-systems-over-an-amenable-quotient).
The same proof uses a common left multiplier in \(U_B\) to make all coefficients bounded, and then the supports of their trace vectors are disjoint.
Conjugation preserves \(A_B\) and \(u_q u_r u_{qr}^{-1}\in B\), so this is a subring.
In particular \(N_x\) is stable under left multiplication by group elements and right multiplication by \(A_G\).
We do not assume stability under left multiplication by \(A_G\).

For \(Q\) finite we have \(T_D=D_G\) and \(T_R=R_G\).
We give the [first block column argument of L73](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) for both assertions.
Identify \(\ell^2(G)\) with the sum of copies of \(\ell^2(B)\) by the bases \(\delta_{u_q b}\), \(b\in B\).
All left translations become permutation matrices with entries in \(B\) at the occupied positions.
This normal unital inclusion of von Neumann algebras extends to the affiliated algebras preserving inverses and relative inverses by polar decomposition and spectral calculus.
Matrix inverses over \(D_B\) stay over it by [Gram elimination in C1896](Yin_C_A1896_v1.md#consequences-in-the-two-closures).
The [matrix regularity in C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) gives the analogous assertion for relative inverses over \(R_B\).
Thus the first column blocks \(a_q\) for any \(x\in A_G\) belong to \(A_B\).
The element \(\sum_q u_q a_q\in T_A\) has exactly this first column.
An affiliated element with zero first column vanishes, since its kernel contains the first copy and is invariant under every right group translation.
This proves the two equalities.

For any amenable \(Q\), if \(0\ne x\in R_G\), we have \(N_x\cap T_R\ne0\).
In fact the [argument for (2) in C1896](Yin_C_A1896_v1.md#finite-systems-over-an-amenable-quotient) gives \(xv=w\ne0\) with \(v,w\in T_R\).
To see why that argument passes to an arbitrary section, take its finite group-ring system \(T\) for the graph of \(x\) and \(T_0\) obtained by forcing the output to vanish.
Write \(\nu\) for kernel dimension with the sum of the group traces on the diagonal, and \(\operatorname{rk}\) for the analogous range dimension.
The graph gives \(\nu_G(T)-\nu_G(T_0)=\operatorname{rk}_G x>0\).
Restrict all inputs to the cosets \(u_fB\) for \(f\) in a nonempty finite set \(F_0\subseteq Q\).
For a label \(g\) mapping to \(s\) the block from \(f\) to \(sf\) is \(u_{sf}^{-1}g u_f\in B\).
With \(S\) containing the identity and the finitely many label images, the same compression estimates give
\[
 \nu_B(T_{F_0})-\nu_B((T_0)_{F_0})
    \ge |F_0|\operatorname{rk}_G x-|SF_0\setminus F_0|\operatorname{rk}_G T.
\]
Choose \(F_0\) Følner so that this is positive.
Some column of the restricted kernel projection has nonzero output, and its entries are in \(R_B\).
Putting back the representatives \(u_f\) gives the desired input \(v\) and output \(w\).
This is the only use of amenability of the quotient in the reduction to \(T_R\).

Assume now \(N_x\cap T_A\ne0\) and all nonzero scalars of \(A_B\) are covered in \(B\).
Adapt the [minimal support argument in C1896](Yin_C_A1896_v1.md#simplicity-under-a-general-outer-action) to the restricted left multipliers.
Choose \(y\ne0\) in this intersection with as few nonzero coset coefficients as possible.
Right multiplication by a representative inverse permits its identity coefficient \(a\) to be nonzero.
By (2) choose \(b_i\in B\), \(v_i\in A_B\) with \(\sum_i b_i a v_i=1\).
Replacing \(y\) by \(\sum_i b_i y v_i\) introduces no new cosets, and the new identity coefficient is one.
For every \(b\in B\) the commutator \(by-yb\) has smaller support and belongs to the same intersection, so vanishes.
Each nonzero term \(c_q u_q\) of \(y\) therefore commutes with \(B\).
The two support projections of \(c_q\) commute with \(B\), since \(b c_q=c_q(u_q b u_q^{-1})\) and conjugation by \(u_q\) permutes \(B\).
Coverage gives \(\operatorname{lp}(c_q)=1\), hence both supports are one by equality of their traces.
Thus \(c_q\) is a unit of \(A_B\).
The intertwining identity extends from \(B\) to \(A_B\) as an identity implementing the automorphism by \(c_q^{-1}\).
For \(R_B\), one can first take the unitary polar part of \(c_q\) in \(M_B\), which implements the group automorphism in the indicated direction after inversion.
The positive part commutes with \(M_B\) and the unitary conjugation preserves relative inverses.
Consequently outerness off the identity gives \(y=1\), proving part 2.

### The finite quotient

The center \(F=Z(A_B)\) is a field.
Indeed every nonzero member has \(B\)-invariant range support, so coverage gives an affiliated unit, whose inverse still belongs to \(F\).
In \(T_A\) let \(P\) consist of all elements commuting with \(B\).
An affiliated operator commuting with the group unitaries commutes with the von Neumann algebra they generate and its affiliated operators, as is seen by taking polar parts and spectral projections.
Thus \(P\) commutes with \(A_B\), so is an algebra over \(F\).
For any nonzero homogeneous term \(v=c_q u_q\) commuting with \(B\), the same support argument as above makes \(v\) a unit.
The quotient \(v'v^{-1}\) for another such term in the same coset belongs to \(F\).
Consequently for finite \(Q\),
\[
                            \dim_F P\le |Q|.                             \tag{4}
\]

Take \(0\ne y\in P\cap N_x\) as above.
The positive affiliated operator \(a=yy^*\) belongs to this intersection.
Its support also belongs to this intersection.
Indeed (4) gives an annihilating polynomial \(T^k f(T)\) over \(F\) with \(f(0)\ne0\).
If \(k=0\) the relation makes \(a\) invertible in \(P\).
Otherwise multiply \(a^k f(a)=0\) in the ambient algebra by the relative inverse of \(a^k\).
This gives \(s(a)f(a)=0\), where \(s(a)\) denotes the support of \(a\).
On the complementary projection \(f(a)\) agrees with \(f(0)\), so in either case
\[
                    s(a)=1-f(a)f(0)^{-1}.
\]
The polynomial on the right has zero constant coefficient and can be evaluated with all coefficients on the right.
Thus it belongs to \(N_x\) without any closure under left multiplication by \(F\).

Since \(s(a)\) commutes with \(B\), its \(G\)-orbit is finite and contained in \(P\cap N_x\).
Apply the same positive operator argument to the sum of that orbit.
Its support \(e\) is a nonzero central projection of \(M_G\) in \(P\cap N_x\).
If \(x(1-e)\ne0\), repeat with \(x(1-e)\).
All new sums belong to \(N_x(1-e)\) since \(e\) is central, so the resulting projection is orthogonal to \(e\).
Continue on the complement of the sum so far.
Nonzero orthogonal projections in \(P\) are linearly independent over \(F\), by multiplication by each of them and invertibility of nonzero scalars in \(F\).
The procedure therefore stops within \(|Q|\) steps.
The sum \(z\in N_x\) is central and satisfies \(zx=x\).
Every central projection supporting \(x\) supports all of \(N_x\), hence dominates \(z\).
This proves minimality and, by expressing \(z\) as a finite sum in \(N_x\), gives the claimed finite join since all conjugates of \(\operatorname{lp}(x)\) lie below \(z\).
For \(x=0\) the projection is zero and one can use the empty join.

If \(z\ne1\), the nonzero projection \(1-z\) annihilates \(A_G x A_G\).
If \(z=1\), (2) gives both coverage and fullness.
Thus failure for any nonzero \(x\) supplies a nontrivial central projection in \(A_G\), and such a projection itself fails both tests.
This proves all equivalences of part 1.

### Reducing to a group ring

Assume the hypotheses of part 3.
The finite orbit condition defining \(H\) is preserved by products and inverses, and also by conjugation by \(G\) since \(B\) is normal.
The same normality in \(G\) holds for \(\Delta,C,L\).
For \(\Delta\) and \(C\) we use that the subgroup of finite conjugacy classes in a torsion-free group is abelian.
Indeed a finitely generated subgroup of it has center of finite index by intersecting the centralizers of its generators.
The [coset determinant in C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) then makes each commutator torsion, by the finite-index center argument there alone.
For \(h\in H\), \(\delta\in\Delta\), some positive power of \(\delta\) commutes with \(h\).
Since \(h\delta h^{-1}\in\Delta\), injectivity of powering in \(\Delta\) gives \(h\delta h^{-1}=\delta\).
In particular \(\Delta\subseteq Z(H)\).
Also \(H\) is amenable because it is an extension of \(H/\Delta\le Q\) by the abelian \(\Delta\).

Use the element \(y\in N_x\) obtained from the minimal set of cosets with \(A=R\), and write \(F=Z(R_B)\).
Then \(F\subseteq U_\Delta\).
For a bounded central element the Fourier coefficients are constant on conjugacy classes in \(B\) and square summable, so vanish outside \(\Delta\).
For an unbounded one use the bounded transform \(a(1+a^*a)^{-1/2}\) in the ambient algebra and recover \(a\) by spectral calculus.
In particular \(F\) commutes with \(U_H\).

For each nonzero term \(c_qu_q\) of \(y\), its unitary polar part is supported on the coset \(Bu_q\) and commutes with \(B\).
Its Fourier vector is nonzero and constant on \(B\)-conjugacy orbits, so some finite orbit is contained in this coset.
Let \(z_q\in\mathbb CH\) be the sum of the elements in that orbit.
It commutes with \(B\), and \(z_q u_q^{-1}\in\mathbb CB\) is a unit of \(R_B\) by the support argument for intertwiners.
Hence \((c_q u_q)z_q^{-1}\in F\).
We have obtained
\[
                   0\ne y\in N_x\cap F\,\mathbb CH.                     \tag{5}
\]
Here and below \(F\,\mathbb CH\) means finite sums of products inside \(U_H\), with no linear disjointness assumption.

For a unital ring \(T\), we use [right strong primeness in the terminology of Handelman and Lawrence](../audits/literature/HL76/readme.md#unaudited-discovery-overview).
For each \(0\ne c\in T\) there is a finite right insulator \(S\subseteq T\), meaning that \(csv=0\) for all \(s\in S\) implies \(v=0\) in \(T\).
For \(T=\mathbb CH\) one can take \(S\subseteq H\), by replacing a finite set of group-ring elements by the union of their supports.
Thus the first alternative of part 3 is precisely failure of this condition.
No structure theorem on right strong primeness is needed for this equivalence.

For amenable \(H\) right strong primeness is also equivalent to coverage in \(H\) for every nonzero scalar in \(\mathbb CH\).
Indeed a common nonzero right annihilator of \(cV\) in \(\mathbb CH\) gives a nonzero common kernel in \(U_H\).
Conversely, if the column with entries \(ch\), \(h\in V\), has nonzero kernel projection, that projection lies in \(R_H\).
Apply the finite system argument above to the projection with trivial base and quotient \(H\).
It gives \(0\ne v\in\mathbb CH\) in its range, so \(chv=0\) for all \(h\in V\).
The common kernel is zero exactly when the range supports of \(h^{-1}c^*\), \(h\in V\), have join one.
Varying \(c\) and using adjoints proves the equivalence.
Equivalently every nonzero scalar in \(R_H\) is covered, since the finite system argument also gives \(0\ne xv\in\mathbb CH\) for \(0\ne x\in R_H\), and \(\operatorname{lp}(xv)\le\operatorname{lp}(x)\).
In particular failure forces zero divisors already over \(\mathbb C\), by taking \(V=\{1\}\).

Suppose henceforth the first alternative fails.
Choose \(0\ne z=\sum_{i=1}^r f_i a_i\in N_x\cap F\,\mathbb CH\) with \(r\) least, where \(f_i\in F\), \(a_i\in\mathbb CH\).
Some \(z a_i^*\) is nonzero, since \(zz^*=\sum_i z a_i^* f_i^*\ne0\).
Relabel so that \(z a_1^*\ne0\).
By coverage of \(a_1\) in \(H\) there are \(h_j\in H\) such that for any positive real \(\lambda_j\),
\[
                         d=\sum_j \lambda_j h_j a_1 a_1^* h_j^{-1}
\]
is a unit in \(U_H\).
Choose the weights so that \(z'=\sum_j\lambda_j h_j z a_1^*h_j^{-1}\ne0\).
Indeed varying any one weight changes this sum by a nonzero multiple of a conjugate of \(za_1^*\).
We have \(z'\in N_x\) with first term \(f_1d\), still using only the \(r\) indicated coefficients in \(F\).
For any \(t\in H\),
\[
                    d t z'-z' t d\in N_x\cap F\,\mathbb CH .
\]
The \(f_1\) term cancels, so minimality forces the difference to vanish.
Taking \(t=1\) gives \(dz'=z'd\).
Multiplying the general identity on both sides by \(d^{-1}\) now shows that \(w=z'd^{-1}\) commutes with \(H\).
It belongs to \(N_x\) since \(d^{-1}\in D_H\).
The central Fourier support argument gives \(w\in U_C\).

Finally compare \(wd=z'\) on right cosets of \(C\) in \(H\).
Coefficients of \(d\) lie in \(\mathbb CC\) and those of \(z'\) in \(F\,\mathbb CC\), since \(F\subseteq U_\Delta\subseteq U_C\).
The coefficient comparison is valid in \(U_C\) by the same separation of finite sums as before.
Choose any nonzero coefficient \(a\in\mathbb CC\) of \(d\).
It is a unit in \(U_C\), since a nonzero Laurent polynomial on a finite torus vanishes only on a Haar null set, by induction in the variables.
Thus
\[
                      0\ne wa\in N_x\cap F\,\mathbb CC .                 \tag{6}
\]
This step uses no fraction ring of \(\mathbb CH\).

### Extracting a projection on an abelian subgroup

The quotient \(C/L\) is torsion-free abelian by the definition of \(L\).
The finitely many cosets needed to express (6) generate a free abelian subgroup of finite rank there.
Lifting a basis to \(C\) splits its inverse image as \(L\times\mathbb Z^s\).
In this product (6) is a Laurent polynomial in \(s\) variables with coefficients in \(F\,\mathbb CL\subseteq R_G\cap U_L\).
By the product Haar measure and the preceding Laurent polynomial observation its support is the join of the supports of the coefficients.
This also covers \(s=0\).
The support lies in \(N_x\) by right multiplication by the relative inverse of (6).
Every coefficient support lies in \(R_G\), and multiplying on the right by it shows it too belongs to \(N_x\).

Take the support \(r\ne0\) of one such coefficient \(\sum_i f_i\ell_i\), \(f_i\in F\), \(\ell_i\in L\), and put \(E=\langle B,\ell_1,\ldots,\ell_k\rangle\).
Here \(E/B\) is a finitely generated subgroup of the torsion abelian group \(L/\Delta\), so finite.
The coefficient and \(r\) lie in \(R_E\cap U_{E\cap L}\) since \(F\subseteq R_B\cap U_\Delta\).
The \(B\)-orbit of \(r\) is finite, because \(B\) fixes \(F\) and each \(\ell_i\) has finite \(B\)-orbit.
Its join \(p\) still belongs to \(R_E\cap U_{E\cap L}\) by taking the support of the sum.
It belongs to \(N_x\) by the same right multiplication, and commutes with \(B\) and with all \(\ell_i\).
Thus it is central in \(M_E\).
If \(x\) fails (1), so does every element of \(N_x\), by (2) and the two multiplication actions on \(N_x\).
In particular \(p\ne1\), proving part 3.
When \(Q\) is torsion-free the only such \(E\) is \(B\), where \(p\) would already be covered.

### A root in the subgroup

Take the projection \(p\) just obtained, and put \(K=E\cap L\), \(A=R\).
The following argument also applies in the finite quotient case of part 1, for torsion-free \(G\) and either choice of \(A\).
In that case take \(E=G\), any nontrivial central projection \(p\in A_G\), and \(K=\operatorname{FC}(G)\).
Such a projection belongs to \(U_K\) by the central Fourier support argument.
Here \(H=\operatorname{FC}(G)\), since a \(G\)-orbit is a finite union of translates of a \(B\)-orbit.
In particular \(C=L=H\) in this finite quotient case, since \(H\) is abelian and \(H/\Delta\) finite.
In both cases \(K\) is torsion-free abelian, \(K\cap B=\Delta\), and \(K/\Delta\) is finite.

Write \(V=K/\Delta\) and choose representatives \(h_v\in K\) with \(h_1=1\).
There is a finite expansion
\[
               p=\sum_{v\in V}a_v h_v,\qquad
               a_v\in A_B\cap M_\Delta.                                \tag{7}
\]
Indeed the finite coset expansion over \(B\) has bounded coefficients by the block representation of the bounded \(p\).
Its Fourier vector is supported in \(K\), so only cosets meeting \(K\) occur, with coefficients in \(M_\Delta\) for the indicated representatives.
Since each coset of \(B\) is preserved by conjugation by \(B\), each \(a_v h_v\) commutes with \(B\).

On \(M_K\) twist by each character \(\chi\) of \(V\), multiplying a group element \(h\) by \(\chi(h\Delta)\).
These trace-preserving automorphisms are implemented by diagonal unitaries on \(\ell^2 K\).
Character orthogonality yields
\[
              a_v h_v=|V|^{-1}\sum_\chi\overline{\chi(v)}\,\chi(p).
\]
The projections \(\chi(p)\) commute in \(M_K\), so each component takes only finitely many complex values.
In particular \(a_1\in Z(A_B)\) is a scalar, since a finite-valued element of a field containing \(\mathbb C\) is a scalar by factorization of its annihilating polynomial.
This also gives \(\tau(p)=a_1\in |V|^{-1}\mathbb Z\).
The nontriviality of \(p\) forces \(a_v\ne0\) for some \(v\ne1\).
Put \(h=h_v\) and \(m=\operatorname{ord}(v)>1\).
Now \((a_v h)^m=a_v^m h^m\in Z(A_B)\) is finite-valued and nonzero, hence equals \(\mu^m\) for some nonzero \(\mu\in\mathbb C\).
It follows that \(a_v\) is invertible in \(A_B\) and
\[
         u=\mu a_v^{-1}\in A_B\cap U_\Delta,\qquad u^m=h^m,\qquad
               \xi=h u^{-1}\ \text{ commutes with }B.                   \tag{8}
\]
The unitary \(h^m\) does not belong to \(\Delta^m\), since powering is injective on \(K\) and \(h\notin\Delta\).
The root \(u\) is unitary as a measurable function whose \(m\)-th power has modulus one.
In particular (8) imposes an equivariance condition under conjugation by \(B\), in addition to the root equation.

Conversely suppose (8) holds with any \(h\in L\) of order \(m>1\) modulo \(\Delta\), and put \(J=\langle B,h\rangle\).
Then \(\xi\) commutes with \(h\) as well, so it is a central unitary of \(M_J\) satisfying \(\xi^m=1\).
The elements \(\xi^j\) for \(0<j<m\) have trace zero since their supports in the group basis lie in distinct nonidentity cosets of \(B\).
Consequently
\[
                    p_0=\frac1m\sum_{j=0}^{m-1}\xi^j                    \tag{9}
\]
is a central projection of trace \(1/m\) in \(A_J\).
In particular it is not full there.
For \(A=R\) the exact rationality criterion is
\[
                         p_0\in D_J\quad\Longleftrightarrow\quad u\in D_B.
\]
The forward direction reads the coefficient \(u^{-1}/m\) at \(h\) by the finite coset expansion, and the reverse direction evaluates (9).
If \(m\) is even one may replace \(h,u\) by \(h^{m/2},u^{m/2}\) in (8), obtaining a central projection of trace \(1/2\) in the corresponding index two extension.
The converse constructs a nonfull symbol on that subgroup, with no assertion of nonfullness after passing to \(G\).

### Consequences for the two Tasks

For the [individual lower bound of A0006](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions), consider either occurrence of \(p\) in (7).
The group \(E\) is torsion-free and \(p\in R_E\cap M_K\) is a nontrivial projection.
Some nonidentity \(k\in K\) has \(\tau(k^{-1}p)\ne0\), since otherwise the Fourier vector of \(p\) would be scalar.
It has infinite order and commutes with \(p\).
By [C694, (1)–(2)](Yin_C_A0694_v1.md#statement) there are a finitely generated torsion-free group \(J'\), an injective positive integral Gram matrix \(T\) over it and \(c>0\) such that
\[
     (\operatorname{Tr}\otimes\tau_{J'})(\mathbf1_{(0,2^{-j}]}(|T|))
                           \ge c/j\qquad(j\ge1).
\]
The matrix trace here is unnormalized.
The omitted-zero logarithm of this one matrix is \(-\infty\), by summing the lower bounds on the successive dyadic intervals in the integral of the distribution function against \(ds/s\).
The output group may differ from \(E\).
The same conclusion follows from an actual root as in (8) by applying this argument to (9).

The single-group nonnegative logarithm bound for all integral matrices on \(B\) excludes (8) by [C711, part 3](Yin_C_A0711_v1.md#statement) applied to \(\Delta\le B\).
The same exclusion follows from [C1374, (1)–(2)](Yin_C_A1374_v1.md#statement) if \((B,\langle\delta\rangle)\) fails relative property (T) for every nonidentity \(\delta\in\Delta\).
Indeed a root as in (8) would then belong to \(\operatorname{Frac}(\mathbb C\Delta)\).
In a finitely generated free abelian subgroup containing its numerator and denominator supports and \(h^m\), the least monomial in a translation-invariant order in the identity of \(m\)-th powers forces \(h^m\in\Delta^m\).

For [A0003](../tasks/Yin_T_A0003_v3.md#contract), whenever the hypotheses above imply coverage for all nonzero projections in \(D_G\), both symbols of any nontrivial projection are full there.
Then [C1897, part 2](Yin_C_A1897_v1.md#statement) recovers the two-run projections in the larger division closure on \(G\wr\mathbb Z\).
If an actual root from (8) belongs to \(R_B\setminus D_B\), (9) instead gives a projection in \(R_J\setminus D_J\).
Even for countable \(J\), one can restrict to the finitely generated subgroup supporting a finite regular expression for that projection.
It remains outside the smaller division closure by subgroup inclusion, so the [unrestricted criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) would fail there.
For \(u\in D_B\), (9) itself gives a nonfull rational projection, which obstructs the prescribed block operations of C1897 but does not disprove deletion.

We have no example satisfying (8) or the first alternative of part 3.
The [half-circle example of L93](../ledger/Yin_L_A0093_v1.md#canonical-torsion-free-trace-alone-does-not-give-finite-conjugate-coverage) is outside the actual regular closure.
The argument does not extract (8) or failure of coverage from the half-trace assumption alone.
These transfers leave open the original question for groups without a suitable normal subgroup and do not infer regularity from simplicity.

## Current assessment

[Selected decision](#decision-reviewed-finite-joins)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:43 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite quotient criterion, transfer for outer actions and the two obstructions for a general amenable quotient. |
| argument | [Argument](#argument) | Equations (1)–(9), extraction of central supports, the finite right annihilator test, the root and its consequences. |
| dependency | [C1896](Yin_C_A1896_v1.md#decision-reviewed-compressions) | The coset and finite system proofs extended to nonsplit extensions, Gram elimination and minimal support. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Rectangular relative inverses over the regular closure. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite-index center argument for torsion-free groups with finite conjugacy classes. |
| dependency | [KLM88](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 with field of coefficients and torsion-free elementary amenable group. |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | An infinite-order commuting label with nonzero trace pairing forces a divergent positive integral Gram test, allowing a different torsion-free group. |
| dependency | [C711](Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Exclusion of extra roots under the nonnegative logarithm bound on the base. |
| dependency | [C1374](Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Algebraic elements over the abelian subgroup when each nontrivial cyclic pair fails relative property (T). |
| dependency | [C1897](Yin_C_A1897_v1.md#decision-reviewed-full-symbols) | Fullness as a sufficient condition for the two-run projections and the equivalence for the specified block operations. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted criterion and the regular closure on the finitely generated subgroup. |

### Decision reviewed-finite-joins

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:55 |
| status | proved |
| reason | I accept the transfer with R1864 after checking the restricted left multipliers, coefficient extraction, finite central support, root calculation and both Task consequences. The converse from a root is on the indicated subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite quotient criterion, transfer for outer actions and the two obstructions for a general amenable quotient. |
| argument | [Argument](#argument) | Equations (1)–(9), extraction of central supports, the finite right annihilator test, the root and its consequences. |
| dependency | [C1896](Yin_C_A1896_v1.md#decision-reviewed-compressions) | The coset and finite system proofs extended to nonsplit extensions, Gram elimination and minimal support. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Rectangular relative inverses over the regular closure. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite-index center argument for torsion-free groups with finite conjugacy classes. |
| dependency | [KLM88](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 with field of coefficients and torsion-free elementary amenable group. |
| dependency | [C694](Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | An infinite-order commuting label with nonzero trace pairing forces a divergent positive integral Gram test, allowing a different torsion-free group. |
| dependency | [C711](Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Exclusion of extra roots under the nonnegative logarithm bound on the base. |
| dependency | [C1374](Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Algebraic elements over the abelian subgroup when each nontrivial cyclic pair fails relative property (T). |
| dependency | [C1897](Yin_C_A1897_v1.md#decision-reviewed-full-symbols) | Fullness as a sufficient condition for the two-run projections and the equivalence for the specified block operations. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted criterion and the regular closure on the finitely generated subgroup. |
| review | [R1864](../audits/reviews/Yin_R_A1864_v1.md#finding) | Independent verification of the full statement and argument, including the required direction of C131 v1. |
