---
author: Yin
---

# A positive equation on two subgroup intersections

On 26 December 2026 UTC a delegated researcher for Yin investigated the following exclusions for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I checked the arguments and used [C1928](Yin_C_A1928_v1.md#statement) to isolate a single class or even one pair of positions without conditions on the rest of the two lists.
The positive equation follows by [C1926 (6)](Yin_C_A1926_v1.md#the-group-ring-numerator) from the identities for the multiplier of [C1922](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group).
The test in [C1925 v2](Yin_C_A1925_v2.md#statement) for six translates of one locally indicable normal subgroup does not assume this equation.

## Statement

Let \(\Gamma\) be a discrete group with automorphisms \(\alpha^2=\beta^3=\mathrm{id}\).
Let \(H\le\Gamma\) be \(\alpha\)-invariant and set
\[
        J=H\cap\beta^2(H),\qquad K=\beta(J)=H\cap\beta(H),
        \qquad D=J\cap K.
\]
Write \(U_L=L^0(\mathcal N(L))\) for the affiliated algebra of a subgroup \(L\) with its regular tracial state \(\tau\), using left convolution and affiliated closures throughout.
Use the [actual subgroup inclusions of C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), which preserve spectral laws.
Write \(E_L\) for trace-preserving conditional expectation onto \(\mathcal N(L)\), given on Fourier coefficients by restriction to \(L\).
For an injective \(u\in\mathbb Z H\) and a positive invertible \(P\in U_J\), consider
\[
                       uPu^*=4\alpha(u)\beta(P)\alpha(u)^*.                 \tag{1}
\]
We ask which arrangements of the supports and intersections exclude (1).
The two tests below recover information on \(P\) from the coefficients of the common operator on subgroup cosets.
The first uses finite intersections between the conjugates on the two sides.
The second allows an infinite triple intersection when the conjugation action on it has finite image.

### The two lists

Suppose \(J\) is locally indicable, \(D=\{e\}\) and either \(J\) or \(K\) is normal in \(H\).
Then (1) is impossible.
In particular there is no condition on the quotient by that normal subgroup.
The following test also treats nonnormal subgroups.

Write the common side of (1) as
\[
                  Y=aRa^*=bSb^*,\qquad R\in U_L,\quad S\in U_M,
\]
where \((a,R,L),(b,S,M)\) are \((u,P,J),(2\alpha(u),\beta(P),K)\) in either order.
Use the distinct left cosets occurring in the two finite supports to write
\[
              a=\sum_{i=1}^m g_i a_i,\qquad b=\sum_{j=1}^n h_j b_j,
         \qquad 0\ne a_i\in\mathbb C L,\quad 0\ne b_j\in\mathbb C M.
\]
Set \(L_i=g_i L g_i^{-1}\) and \(M_j=h_j M h_j^{-1}\).
The following two hypotheses together exclude (1).

* The division closure \(F_L\) of \(\mathbb C L\) in \(U_L\) is a division ring whose nonzero elements have integrable absolute logarithm of their modulus.
  This holds when \(J\) is locally indicable by [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), since \(K=\beta(J)\).
* Partition the first list into nonempty classes \(I_c\), and for each class choose a representative \(i_c\in I_c\) and put \(N_c=L_{i_c}\).
  Require \([L_i:L_i\cap N_c]<\infty\) for \(i\in I_c\), \(N_c\cap N_d\) finite for \(c\ne d\), and \(N_c\cap M_j\) finite for every \(c,j\).

The second list requires no condition on its internal intersections.
In particular, one may take the commensurability classes on the first list when all other pairs on that list have finite intersection and all intersections across lists are finite.
One may also take singleton classes for a malnormal \(L\) if the intersections across lists are finite.
Indeed distinct left cosets give \(g_{i'}^{-1}g_i\notin L\) for \(i\ne i'\), so \(L_i\cap L_{i'}=\{e\}\).
For the normal subgroup assertion use the normal subgroup as \(L\), giving one class and \(L\cap M_j=h_j D h_j^{-1}\).

### One class or one pair suffices

Retain the division ring and logarithm hypothesis on \(F_L\).
Define the sets
\[
             A_{ii'}=g_i L g_{i'}^{-1},\qquad
             B_{jj'}=h_j M h_{j'}^{-1}.
\]
Either of the following conditions already excludes (1).

* Suppose a nonempty subset \(I_c\) with representative \(i_c\) satisfies \([L_i:L_i\cap N_c]<\infty\) for \(i\in I_c\) with \(N_c=L_{i_c}\).
  Require the intersection
  \[
     \left(\bigcup_{i\in I_c,\, i'} A_{ii'}\right)
       \cap\left(\bigcup_{i\notin I_c,\, i'} A_{ii'}
                     \ \cup\ \bigcup_{j,j'} B_{jj'}\right)
                         \quad\text{to be finite}.                    \tag{A}
  \]
  The second list and the remaining first-list positions need no mutual separation.
* For one pair \((i,i')\), the set \(A_{ii'}\) meets the union of all the \(B_{jj'}\) and of the other \(A\)-sets in a finite set.

Both conditions concern the actual cosets.
Even an infinite intersection of the subgroups causes no problem when the cosets are disjoint.

### A normal case allowing infinite intersections

If \(J,K\) are normal in \(H\), \(J\) is locally indicable and \(H\) acts by conjugation on \(D\) through a finite group, then (1) is impossible.
It suffices that normality and the finite action hold in the smaller group specified at the end of the proof.
There is no need for \(J/D\) to be locally indicable.
These exclusions are conditional only on the positive equation and the stated hypotheses.
They do not require the associated unitary product to be the identity.

## Argument

### Why logarithmic integrability gives a contradiction

Set \(X=\alpha(u)^{-1}u\), using injectivity and finiteness of the trace.
Then \(\alpha(X)=X^{-1}\) and \(XPX^*=4\beta(P)\).
Thus \(W=\beta(P)^{-1/2}XP^{1/2}/2\) is a unitary, since it is an affiliated unit with \(WW^*=1\).
We obtain
\[
             \beta^2(X)\beta(X)X
                 =8 P^{1/2}\beta^2(W)\beta(W)W P^{-1/2}
\]
by multiplying the three translates of \(X=2\beta(P)^{1/2}WP^{-1/2}\) in this order.

It suffices to prove that \(X\) has integrable positive logarithm.
Then its inverse has the same property by \(\alpha\), so \(\tau\log|X|=0\) by trace invariance and polar decomposition.
By [Haagerup and Schultz, Lemma 2.3 and Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) the left side belongs to the ring with integrable positive logarithm and has logarithmic determinant zero.
But [C1504 (1)](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) at scalar shift zero gives it the logarithmic determinant of eight times a unitary, namely \(3\log 2\).
This use of similarity needs no integrability of \(P\).
In particular, it suffices to recover \(P\) and its inverse in the logarithmic ring, since the formula for \(X\) then puts \(X\) in that ring.
We never take a difference of logarithms of \(u\) and \(\alpha(u)\).

### Isolating one class

For any \(i,i'\) the term \(g_i a_i R a_{i'}^*g_{i'}^{-1}\) is an affiliated coefficient on the coset \(A_{ii'}\).
Indeed the term is
\[
           (g_i g_{i'}^{-1})\,\big(g_{i'} a_i R a_{i'}^* g_{i'}^{-1}\big)
                         \in (g_i g_{i'}^{-1})U_{L_{i'}} .
\]
There is the analogous description for the \(B\)-sets.
Under (A), put \(a^{(c)}=\sum_{i\in I_c}g_i a_i\), \(Y_c=a^{(c)}R a^*\).
The equation writes \(Y_c\) also as \(b S b^*-(a-a^{(c)})R a^*\).
These are the two lists of (A).
By [C1928 (2)](Yin_C_A1928_v1.md#statement), \(Y_c\) belongs to \(\mathbb C H\).
The same reasoning on an isolated pair gives \(g_i a_i R a_{i'}^*g_{i'}^{-1}\in\mathbb C H\).
After undoing the two translates, the coefficient belongs to \(\mathbb C L\), by restriction to \(L\).
Inverting \(a_i,a_{i'}^*\) in \(F_L\) yields \(R\in F_L\), impossible by the logarithmic argument, since \(R\) is \(P\) or \(\beta(P)\).

For the partition hypothesis in the statement, (A) holds for each class.
In fact \(A_{ii'}=L_i g_i g_{i'}^{-1}\) lies on finitely many right cosets of \(N_c\) if \(i\in I_c\).
Any such coset meets one for another class or for \(M_j\) in a finite set.
Thus \(Y_c\) belongs to \(\mathbb C H\) for each class.
In the next calculation we retain an independent spectral estimate for the partition hypothesis, since it controls the normalized positive inputs directly even without applying the two-list theorem.
The argument under (A) alone resumes at [recovery by right multiplication](#recovery-by-right-multiplication).

### Controlling the high spectral projections

For this calculation assume the full partition hypothesis and the division ring hypothesis.
We adapt the [column normalization and join estimate of C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces).
The point of using the positive equation is to obtain a quadratic tail bound from the first list and a linear bound in the reverse direction, even when the second list does not satisfy the hypotheses for sums in C581.

Put \(A_0=(\sum_i a_i^*a_i)^{1/2}\), an affiliated unit since each \(a_i\ne0\) is invertible in \(F_L\).
Use \(B_0\) analogously for \(b\), since \(M\) is isomorphic to \(L\).
Write
\[
 \begin{split}
      c_i&=a_i A_0^{-1},\qquad V=\sum_i g_i c_i,\qquad T=A_0 R A_0,\\
      d_j&=b_j B_0^{-1},\qquad Z=\sum_j h_j d_j,\qquad U=B_0 S B_0.
 \end{split}
\]
Since \(\sum_i c_i^* c_i=\sum_j d_j^* d_j=1\), the two coefficient columns are isometries.
Hence all their entries are bounded, \(\|V\|^2\le m\), \(\|Z\|^2\le n\), and \(Y=V T V^*=Z U Z^*\).
For projections \(p\in\mathcal N(L)\), \(q\in\mathcal N(M)\), orthogonality on the distinct left cosets gives
\[
             \|V p\|_2^2=\sum_i\|c_i p\|_2^2=\tau(p),
                 \qquad \|Z q\|_2^2=\tau(q).                         \tag{2}
\]
Denote the spectral projections of \(T,U\) on \((t,\infty)\) by \(p_t,q_t\), with traces \(f(t),k(t)\), respectively.

For each \(i\in I_c\), let \(r_i\) be the range projection of \(g_i c_i p_t\).
It belongs to \(\mathcal N(L_i)\) and has trace at most \(f(t)\).
There is a projection \(s_i\) in \(\mathcal N(L_i\cap N_c)\) dominating \(r_i\) with trace at most \([L_i:L_i\cap N_c] f(t)\).
Indeed take the support of the trace-preserving conditional expectation of \(r_i\) onto that algebra.
Trace preservation on the compression by \(1-s_i\) gives domination.
In the [finite-index representation used in C581](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients) this expectation is the first diagonal block.
Its range dimension is at most that of the whole projection by polar decomposition, with the summed matrix trace equal to the original trace times the index.

Write \(E_c=\bigvee_{i\in I_c}s_i\in\mathcal N(N_c)\), \(G=\sum_c E_c\), and \(E=\bigvee_c E_c\).
Let \(d\) be the sum of the above indices and \(l\ge1\) bound the orders of the required finite intersections.
Then \(\tau(G)\le d f(t)\).
For positive bounded operators \(A,B\) on two of the indicated subgroups of finite intersection, \(\tau(AB)\le l\tau(A)\tau(B)\).
Indeed only the common Fourier labels can contribute, and each coefficient of a positive operator is at most its trace in modulus, by inserting the two square roots around the corresponding group unitary in the trace.
Using \(EG=GE=G\) and \(\tau(E)\le\tau(G)\) gives
\[
          \tau((G-E)^2)\le\tau(G^2)-\tau(G)\le l d^2 f(t)^2,
                       \qquad E\le 2G+(G-E)^2.                         \tag{3}
\]
For \(q=q_w\) with \(w>0\), the operator \(ZqZ^*\) is bounded by \(n\sum_j h_j d_j q d_j^* h_j^{-1}\) by the inequality for the square of a sum.
The summands belong to \(\mathcal N(M_j)\) and their traces sum to \(k(w)\).
Consequently
\[
      \tau(E Z q Z^*)\le 2n l d f(t) k(w)+n l d^2 f(t)^2,              \tag{4}
\]
where the second term uses \(ZqZ^*\le n\) in (3).

On the other hand \((1-E)V p_t=0\).
The inequalities \(w Z q Z^*\le Y\) and \((1-E)Y(1-E)\le mt\) therefore give
\[
              \|(1-E)Z q\|_2^2\le (mt/w) k(w),
\]
using right support at most \(q\).
Take \(w=2mt\).
By (2) and (4), for all sufficiently large \(t\) so that \(2n l d f(t)\le1/4\), we have
\[
                    k(2mt)\le 4n l d^2 f(t)^2.                       \tag{5}
\]
For the reverse comparison use just the range projection of \(Zq_t\), of trace at most \(k(t)\).
The compression of \(Y\) to its complement has norm at most \(nt\).
Splitting \(V p_{2nt}\) by this projection as above gives
\[
                f(2nt)\le m k(t)+\tfrac12 f(2nt).
\]
In particular \(f(4mnt)\le 8mn l d^2 f(t)^2\) for large \(t\).
Since \(f(t)\) tends to zero, for large \(t\) the right side is at most \((4mn)^{-3}f(t)\).
Iteration on this geometric progression and monotonicity give \(f(t)=O(t^{-3})\), and (5) gives the same bound for \(k\).
Both \(T\) and \(U\) are square integrable by integrating their positive spectral tails.

### Recovery by right multiplication

Under the full partition hypothesis the preceding proof also gives finite support as follows.
For a class \(I_c\), let \(a^{(c)}=\sum_{i\in I_c}g_i a_i\) and \(Y_c=a^{(c)}R a^*\).
Each \(Y_c\) is square integrable since its terms have the form \(g_i c_i T c_{i'}^*g_{i'}^{-1}\).
Their Fourier supports lie in \(g_i L g_{i'}^{-1}\), hence in finitely many right cosets of \(N_c\) by the index hypotheses.
The identity \(Y=Z U Z^*\) gives Fourier support in \(\bigcup_{j,j'} h_j M h_{j'}^{-1}\), a finite union of right cosets of the \(M_j\).
Thus \(Y_c=Y-\sum_{d'\ne c}Y_{d'}\) also has support on finitely many right cosets of the \(M_j\) and the other \(N_{d'}\).
Any pair from the two covers meets in a finite set, since a nonempty intersection of right cosets is a right coset of the subgroup intersection.
It follows that \(Y_c\in\mathbb C H\).

Now use just one class as in (A), with the established finite support of \(Y_c\).
Set \(g=g_{i_c}\) and put \(a'=g^{-1}a^{(c)}\).
Write \(a'R=\sum_{i=1}^r x_i z_i\) on distinct right cosets \(Lz_i\) with \(x_i\in U_L\), including \(z_1=e\) by inserting a zero coefficient if necessary.
Such a finite expansion holds because for \(i\in I_c\) the subgroup \((g^{-1}g_i)L(g^{-1}g_i)^{-1}\) meets \(L\) in finite index in that conjugate.
Expand the conjugate of \(a_iR\) over that intersection by the [finite-index expansion of C581](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients) and take adjoints to use right cosets.

Expand \(z_i a^*=\sum_j B_{ij}t_j\) on a common finite list of distinct right cosets \(L t_j\) with coefficients \(B_{ij}\in\mathbb C L\).
By [independence of affiliated coefficients on right cosets](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings), the row \(xB\) consists of the corresponding group-ring coefficients of \(g^{-1}Y_c\).
This is the right multiplication calculation of [C763 (4)](Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) with affiliated inputs.
If \(yB=0\) over \(F_L\), then \((\sum_i y_i z_i)a^*=0\), hence \(y=0\) by invertibility and the same independence.
Thus \(B\) has a right inverse over the division ring \(F_L\) by row reduction and each \(x_i\) belongs to \(F_L\).

We have \(x_1=a_{i_c}R\).
Indeed use a common bounded left cutoff from \(\mathcal N(L)\) for the \(x_i\) and a bounded right cutoff there for \(R\), both affiliated units as in C373 v3.
Apply the trace-preserving conditional expectation onto \(\mathcal N(L)\) to the resulting bounded equality.
On the right-coset expansion only the identity coset remains, and on \(a'R\) the right cutoff makes \(R\) bounded after multiplication, giving precisely the cutoff of \(a_{i_c} R\) by the distinct left cosets of \(a\).
Cancel both cutoffs.
Therefore \(R=a_{i_c}^{-1}x_1\in F_L\), proving the required integrability of \(P\) and \(P^{-1}\) in either ordering.

### Normal subgroups with finite conjugation action on the triple intersection

Suppose \(J,K\) are both normal in \(H\).
If \(J\) is locally indicable and the conjugation action of \(H\) on \(D\) has finite image, then (1) is impossible.
There is no need for \(\alpha(D)=D\), for \(\beta\) to act trivially on \(D\), or for \(J,K\) to be abelian.
The proof first recovers a finite list of coefficients over the full affiliated algebra \(U_D\).
That step uses only normality.
Under the two extra assumptions, linear algebra over the invariant coefficients then gives a positive pair of determinant class, even if the original pair has two divergent logarithmic tails.

### Intersection of the two spaces of finite sums

For this step assume only normality of \(J,K\) in \(H\).
An element of \(U_H\) given both by a finite sum over right \(J\)-cosets with coefficients in \(U_J\) and by a finite sum over left \(K\)-cosets with coefficients in \(U_K\) is a finite sum over \(D\)-cosets with coefficients in \(U_D\).
Its possible cosets are contained in the pairwise intersections of the original cosets.

To see this, separate the two expressions by double cosets \(JgK\).
Indeed a common left cutoff in \(\mathcal N(J)\) for the first coefficients and a common right cutoff in \(\mathcal N(K)\) for the second coefficients, both affiliated units as in [C373 v3](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings), give bounded sums on disjoint double cosets.
Multiplication by bounded subgroup operators preserves these Fourier subspaces by invariance under the subgroup unitaries.
Separate the bounded equality by orthogonality and cancel the cutoffs.
Multiplication on the right by \(g^{-1}\) reduces the chosen double coset to \(JK\), using normality of \(K\).
On this piece the equality has the form
\[
                 \sum_i A_i k_i=\sum_j y_j B_j,
             \qquad A_i\in U_J,\quad B_j\in U_K,                    \tag{6}
\]
with \(k_i\in K\) on distinct right cosets \(Dk_i\) and \(y_j\in J\) on distinct left cosets \(y_jD\).
An empty side gives the zero piece.
Write \(l,r\) for the same types of left and right cutoffs now applied to these finite lists.
In the bounded equality after cutting down, multiply on the right by \((k_h r)^*\) and apply \(E_J\).
Since \(E_J\) restricts to \(E_D\) on \(\mathcal N(K)\), canceling \(l\) gives
\[
    \sum_i A_i C_{ih}=\sum_j y_j E_D\big((B_j r)(k_h r)^*\big),
       \qquad C_{ih}=E_D\big((k_i r)(k_h r)^*\big).
\]
The positive square matrix \(C\) is invertible over \(U_D\).
Indeed a bounded row \(z\) over \(\mathcal N(D)\) with \(z C z^*=0\) gives \(\sum_i z_i k_i r=0\) by faithfulness of the expectation.
Cancel \(r\) and use the distinct right \(D\)-cosets to obtain \(z=0\).
Applying this to rows of the kernel projection proves the assertion.
Thus each \(A_i\) is a sum of the \(y_j\) with coefficients on the right in \(U_D\).
The cosets \(y_j D k_i\) equal \(Jk_i\cap y_j K\), proving the claim after undoing the translation.

With \(a=u\), \(b=2\alpha(u)\), the two expressions for \(Y\) satisfy these hypotheses.
For example each \(g R h^{-1}\) with \(R\in U_J\) is in \(U_J gh^{-1}\) by normality.
The same calculation applies to any \(a R a^*=b S b^*\) with \(R\in U_J,\ S\in U_K\), without positivity.
In particular there is one finite list of possible \(D\)-cosets depending only on \(a,b,J,K\).

### Separating coefficients fixed by the conjugation action

Now assume \(J\) is locally indicable and the image \(\Phi\) of \(H\) acting by conjugation on \(D\) is finite.
Both \(J\) and \(K=\beta(J)\) are locally indicable and hence torsion-free.
Then \(D\) is abelian, since its center has finite index and every commutator has finite order by [the finite-index center argument of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
No hypothesis on \(J/D\) is needed.

Write \(F_B\) for the actual division closure of \(\mathbb C B\) in \(U_B\) for locally indicable \(B\).
Use the notation
\[
           F=F_D=\operatorname{Frac}\mathbb C D,\qquad
           F_0=F^\Phi,\qquad C=U_D^\Phi.
\]
Only the invariant coefficients in \(C\) will be moved past arbitrary elements of \(U_H\).
The invariants commute with \(U_H\) since their bounded transforms commute with every group element of \(H\).

The extension \(F/F_0\) is finite and multiplication gives a bijection
\[
                          F\otimes_{F_0} C\ \longrightarrow\ U_D.
\]
Here is a direct argument in this setting.
Choose \(w\in F\) with all \(\sigma(w)\), \(\sigma\in\Phi\), distinct by avoiding the finitely many proper linear subspaces where two actions coincide.
Such a choice is possible over the infinite field \(\mathbb C\), by restricting to the span of a witness for each pair and using the product of nonzero linear forms vanishing on the respective subspaces.
For \(y\in U_D\) solve
\[
             \sigma(y)=\sum_{j=0}^{|\Phi|-1}\sigma(w)^j z_j
                             \qquad(\sigma\in\Phi).
\]
The Vandermonde matrix is invertible over \(F\), so the solution is unique in \(U_D\).
Permuting the equations by any member of \(\Phi\) shows \(z_j\in C\), as in [the fixed-ring argument of C1277](Yin_C_A1277_v1.md#commensurated-subgroups).
For \(y\in F\) the coefficients lie in \(F_0\).
Uniqueness after applying every \(\sigma\) also proves independence of the powers over \(C\), giving the bijection.

We need injectivity of multiplication in
\[
       F_J\otimes_{F_0} C\ \simeq\ F_J\otimes_F U_D
                    \ \longrightarrow\ U_J .                             \tag{7}
\]
The first isomorphism of vector spaces uses the preceding bijection, with \(F_J\) a right \(F\)-space.
To prove injectivity put \(J_0=\ker(J\rightarrow\Phi)\), which contains \(D\) in its center.
First treat \(J_0\).
Suppose there is a relation \(\sum_i x_i f_i=0\) with \(x_i\in F_{J_0}\) nonzero and \(f_i\in U_D\) linearly independent over \(F\).
Take one of shortest length and multiply on the left to make \(x_1=1\).
Taking commutators with each group element in \(J_0\) gives shorter relations, so all \(x_i\) commute with \(J_0\).
Their bounded transforms have square-summable Fourier coefficients constant on conjugacy classes, hence supported on the subgroup \(B\) of elements with finite conjugacy class in \(J_0\).
Thus \(x_i\in U_B\), by recovering them from their bounded transforms as in [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
By [C158 v3 (1)](Yin_C_A0158_v3.md#statement) for the locally indicable group \(J_0\), it follows that \(x_i\in F_B\).
The subgroup \(B\) is torsion-free abelian by the same C412 argument and contains \(D\).
Clear a common denominator in \(\mathbb C B\) and expand over the left \(D\)-cosets there.
Independence of these cosets over \(U_D\) by C373 v3 gives a relation over \(\mathbb C D\) in every coset, impossible by the original independence.

Finally \(F_J=\bigoplus_t t F_{J_0}\) on representatives of the finitely many left \(J_0\)-cosets in \(J\).
Indeed the sum is direct by C373 v3 and is a ring by normality, and left multiplication by any nonzero member is injective and hence surjective on this finite right \(F_{J_0}\)-space inside the division ring \(F_J\).
It contains \(\mathbb C J\), so gives the whole division closure.
Separating these cosets in a relation over \(U_D\) now proves (7).
The same argument applies to \(K\).

Let \(\mathcal S\) be the \(F_0\)-vector space of pairs \((r,s)\in F_J\times F_K\) satisfying \(a r a^*=b s b^*\).
We claim that \(\mathcal S\) is finite dimensional and that every pair \((R,S)\in U_J\times U_K\) satisfying that equality is a finite linear combination of elements of \(\mathcal S\) with coefficients in \(C\).

For the second assertion expand the common value over the fixed finite list of \(D\)-cosets just obtained.
Use the Vandermonde expansion on its coefficients and take an \(F_0\)-basis \(f_1,\ldots,f_v\in C\) of the span of the resulting invariant coefficients together with \(1\), choosing \(f_1=1\).
Thus
\[
                a R a^*=b S b^*=\sum_{\nu=1}^v f_\nu Y_\nu
\]
where \(Y_\nu\) is a finite sum of coset representatives with coefficients in \(F\).
In the [right multiplication argument](#recovery-by-right-multiplication) use the single class for \(L=J\).
The coefficients of \(g^{-1}Y_\nu\) on the \(J\)-cosets lie in \(F_J\), since \(F\subset F_J\) and conjugation by \(H\) preserves \(F\).
The right inverse used there has entries in \(F_J\).
The last step recovering \(R\) by left multiplication by the inverse of a nonzero coefficient in \(\mathbb C J\) also preserves \(\sum_\nu f_\nu F_J\).
Repeating with \(b,K\) yields
\[
                      R=\sum_\nu f_\nu r_\nu,\qquad
                      S=\sum_\nu f_\nu s_\nu,
             \qquad r_\nu\in F_J,\quad s_\nu\in F_K.
\]
Each \(a r_\nu a^*-Y_\nu\) is a finite sum over right \(J\)-cosets with coefficients in \(F_J\), since conjugation preserves the division closure under normality.
In the zero sum with multipliers \(f_\nu\), separate the \(J\)-cosets by C373 v3 and then the \(f_\nu\) by (7).
Hence \(a r_\nu a^*=Y_\nu\), and the same proof gives \(b s_\nu b^*=Y_\nu\).
This proves the asserted expansion in \(\mathcal S\).

If \(R\in F_J\) already, then by (7) all \(r_\nu\) except the first one vanish.
Hence the common value uses only \(F\) as coefficients on the fixed finite list of \(D\)-cosets.
The map \((r,s)\mapsto a r a^*\) on \(\mathcal S\) is injective by invertibility of \(a,b\).
This proves finite dimensionality over \(F_0\).

### A positive pair with integrable logarithms

Put \(Z=b^{-1}a\) and
\[
           A=\{x\in F_J:Z x Z^{-1}\in F_K\},\qquad \theta(x)=Z x Z^{-1}.
\]
This is a division subring of \(F_J\) containing \(F_0\).
The positive solution gives a nonzero pair in \(\mathcal S\) by the preceding expansion.
Take a nonzero selfadjoint pair \((r,s)\) by keeping a nonzero real or imaginary part, since the solution space is closed under adjoints.
Both components are invertible and \(Z r Z^*=s\).
For \(x\in A\) the pair \((x r,\theta(x)s)\) lies in \(\mathcal S\).
Conversely every pair \((r',s')\in\mathcal S\) satisfies \(Z r'r^{-1} Z^{-1}=s's^{-1}\).
Thus \(A\) is finite dimensional over \(F_0\), and the expansion over \(C\) gives
\[
                 P=c r,\qquad \beta(P)=\theta(c)s,
                       \qquad c\in A_C:=A\otimes_{F_0}C\subset U_J .
\]
Here (7) gives the inclusion, and \(\theta\) acts on \(A_C\) by the same conjugation, fixing \(C\).
Also \(x^\sharp=r x^*r^{-1}\) lies in \(A\) for \(x\in A\), since \(\theta(x^\sharp)=s\theta(x)^*s^{-1}\).

Choose a basis \(a_1,\ldots,a_N\) of \(A\) over \(F_0\), with \(a_1=1\).
First replace the positive coefficient by
\[
          P_0=\sum_i a_i P a_i^*=c_0 r,\qquad
                   c_0=\sum_i a_i c a_i^\sharp\in A_C.
\]
It is a positive affiliated unit since \(P_0\ge P\).
This operation controls all basis elements in the new metric.
Indeed let \(M_i\in M_N(F_0)\) represent left multiplication by \(a_i\) in the chosen basis and put
\[
              L=1+\sum_{i,j,k}|(M_i)_{jk}|^2\in F_0 .
\]
For the row \(V=(a_j P^{1/2})_j\) we have \(VV^*=P_0\) and \(a_i V=V M_i\).
As \(M_i M_i^*\le L I\), this gives \(a_i P_0 a_i^*\le L P_0\).

Consider the \(C\)-linear embedding \(\iota(x)=P_0^{-1/2} x P_0^{1/2}\) on \(A_C\).
Its image \(\mathcal B\) has bounded \(C\)-basis \(b_i=\iota(a_i)/L\), each of norm at most one by the last inequality.
Both \(A_C\) and \(\mathcal B\) contain the inverses of their elements invertible in \(U_H\).
In fact left multiplication by such an element acts on the finite free \(C\)-module by an injective square matrix.
Here \(C\) is the affiliated algebra of the abelian von Neumann algebra \(\mathcal N(D)^\Phi\), by the bounded transform.
An injective square matrix over \(C\) has zero kernel projection and hence an affiliated inverse.
Applying the inverse matrix to the coordinates of the identity gives the required inverse in the subalgebra.
In particular
\[
                      T=P_0^{-1/2} r P_0^{-1/2}
                          =\iota(c_0^{-1})\in\mathcal B
\]
is an invertible selfadjoint affiliated operator.

We show that its sign belongs to \(\mathcal B\), and control the coefficients of that sign.
Let \(E\) be the trace-preserving conditional expectation onto \(\mathcal N(D)^\Phi\), obtained by averaging \(E_D\) over \(\Phi\).
The positive matrix \(G=(E(b_i^* b_j))_{ij}\) is invertible over \(C\).
Indeed each column in its kernel projection would give a zero linear combination of the \(b_i\) by faithfulness of \(E\), contrary to independence for a nonzero column.
For a bounded \(y=\sum_j b_j z_j\in\mathcal B\), its coefficient column satisfies
\[
                        G z=(E(b_i^* y))_i .
\]
For unbounded coefficients in \(C\) one first cuts by increasing central projections making the finite list bounded and then removes the cuts.
Consequently any bounded \(L^2\)-limit of bounded elements of \(\mathcal B\) belongs to \(\mathcal B\).
Indeed the right sides converge in \(L^2\), so the coefficient columns converge in measure by multiplication by \(G^{-1}\), and the finite sums converge in measure to the same limit by [continuity of affiliated operations](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
Now \(T(1+T^2)^{-1}\) is bounded selfadjoint in \(\mathcal B\) with the same sign as \(T\).
For this contraction \(B\), the polynomials \(q_0(B)=B,\ q_{n+1}(B)=(3q_n(B)-q_n(B)^3)/2\) converge in \(L^2\) to its sign.
Indeed the scalar iterates stay in \([-1,1]\) and increase in absolute value to one at every nonzero input by the fixed point equation.
Thus \(\operatorname{sgn}(T)=\iota(x)\) for some \(x\in A_C\) with \(x^2=1\).

For bounded \(y\in\mathcal B\), let \(N_y\in M_N(C)\) be the matrix of left multiplication in the basis \(b_i\).
Then
\[
                  N_y^* G N_y\le\|y\|^2 G,\qquad
                   |\operatorname{Tr} N_y|\le N\|y\|.                \tag{8}
\]
Indeed the left matrix in the first inequality has entries \(E((y b_i)^*y b_j)\), by cutting the coefficients as above.
The second inequality follows by taking the ordinary matrix trace of \(G^{1/2}N_yG^{-1/2}\), whose pointwise norm is at most \(\|y\|\) over the abelian algebra.
The matrix \(B_0=(\operatorname{Tr}N_{b_i b_j})_{ij}\) is invertible over \(F_0\).
It represents the trace pairing for left multiplication on \(A\) in the rescaled basis \(a_i/L\), unchanged by scalar extension and the embedding.
This pairing is nondegenerate since any nonzero member of the division algebra pairs with its inverse to give \(N\ne0\).

Apply (8) with \(y=b_i\iota(x)\), a contraction.
Writing \(\iota(x)=\sum_j b_j z_j\), we find that every entry of \(B_0 z\) is bounded by \(N\).
Since the entries of \(B_0^{-1}\) belong to \(F_0\subset F_J\), C513 and the logarithmic ring property in HS07 show that the \(z_j\) have integrable positive logarithm.
Both \(x=\sum_j a_j z_j/L\) and \(\theta(x)=\sum_j\theta(a_j) z_j/L\) have integrable positive logarithm by the same argument over \(J\) and \(K\).
Both are their own inverses.

Finally
\[
                 R_1=x r=P_0^{1/2}|T|P_0^{1/2},\qquad
                 S_1=\theta(x)s=Z R_1 Z^*
\]
are positive units, and each of them and its inverse has integrable positive logarithm by the rationality of \(r,s\) and the estimates just proved.
Hence \(Z=S_1^{1/2} W R_1^{-1/2}\) for a unitary \(W\) by the same calculation as for \(X\) above.
It follows that \(X=2Z\) and \(X^{-1}\) have integrable positive logarithm.
The proof does not require the new pair \(R_1,S_1\) to satisfy \(S_1=\beta(R_1)\).
Integrability of \(X\) already contradicts [the logarithmic obstruction](#why-logarithmic-integrability-gives-a-contradiction) for the original pair \(P,\beta(P)\).

### Scope

In the second test, both normality assumptions and the finite action on \(D\) need hold only in the subgroup
\[
       H_*=\left\langle J,K,\ t\operatorname{supp}u,\ t\operatorname{supp}\alpha(u)\right\rangle
\]
for some \(t\in H\).
Indeed replace \(a,b\) by \(tu,2t\alpha(u)\), conjugating their common output by \(t\) and preserving \(Z=b^{-1}a=X/2\).
The recovery and sign calculations then take place in \(U_{H_*}\).
The final logarithmic contradiction still uses the original actions in \(U_\Gamma\), so neither action has to preserve \(H_*\).

The conclusions here concern the assumed positive equation only.
In the normal case with infinite conjugation image on \(D\) even after this restriction, the finite list of \(U_D\)-coefficients still exists, but the expansion over invariant scalars is not justified by the finite Vandermonde argument above.
No conclusion for arbitrary locally indicable \(J\) alone follows from these tests.

## Current assessment

[Selected decision](#decision-reviewed-positive-congruence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:06 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusions for a positive congruence by one class, one pair, a full partition or a finite action on the triple intersection. |
| argument | [Argument](#argument) | Logarithmic contradiction, two recovery arguments, the explicit tail comparisons (2)–(5), (6)–(8), the sign construction and the smaller group. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | The implication to the positive equation for the periodic input. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Finite common support for the single class and single pair. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, simultaneous cutoffs and coset independence. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division closures and integrable logarithms for locally indicable groups. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity through an arbitrary affiliated unit for the logarithmic obstruction and continuity in measure. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Finite-index expansion and method of estimating joins of projections. |
| dependency | [C763](Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) | Right multiplication on subgroup cosets, proved here on the needed list. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Torsion-free subgroups of finite conjugacy elements are abelian. |
| dependency | [C1277](Yin_C_A1277_v1.md#decision-reviewed-central-values) | Fixed ring calculation using a finite automorphism group, verified here. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Intersection of the division closure with subgroups of a locally indicable group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for its units. |
| support | [C1922](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group) | Origin of the periodic test. |
| support | [C1925 v2](Yin_C_A1925_v2.md#statement) | Separate rank test on six translated supports. |

### Decision reviewed-positive-congruence

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:13 |
| status | proved |
| reason | I accept the recovery tests, the conditional estimates and the exclusion under finite conjugation action on the triple intersection, including the restricted group. Infinite action and general locally indicable intersections are not covered by the finite-dimensional argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusions for a positive congruence by one class, one pair, a full partition or a finite action on the triple intersection. |
| argument | [Argument](#argument) | Logarithmic contradiction, two recovery arguments, the explicit tail comparisons (2)–(5), (6)–(8), the sign construction and the smaller group. |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | The implication to the positive equation for the periodic input. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Finite common support for the single class and single pair. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, simultaneous cutoffs and coset independence. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division closures and integrable logarithms for locally indicable groups. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity through an arbitrary affiliated unit for the logarithmic obstruction and continuity in measure. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Finite-index expansion and method of estimating joins of projections. |
| dependency | [C763](Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) | Right multiplication on subgroup cosets, proved here on the needed list. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Torsion-free subgroups of finite conjugacy elements are abelian. |
| dependency | [C1277](Yin_C_A1277_v1.md#decision-reviewed-central-values) | Fixed ring calculation using a finite automorphism group, verified here. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Intersection of the division closure with subgroups of a locally indicable group. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for its units. |
| support | [C1922](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group) | Origin of the periodic test. |
| support | [C1925 v2](Yin_C_A1925_v2.md#statement) | Separate rank test on six translated supports. |
| review | [R1896](../audits/reviews/Yin_R_A1896_v1.md#finding) | Independent review of the entire positive equation argument and the direct inputs. |
