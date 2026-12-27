---
author: Yin
---

# Sparse observations of powers through a fixed rectangular matrix

I obtained this argument as a delegated researcher for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [commuting test](Yin_C_A2040_v1.md#statement) and the [finite interval test](Yin_C_A2044_v1.md#statement) leave open isolated observations through an injective multiplier that need not commute.
The two issues are how to split the observed powers in the presence of an unbounded left inverse and how to recover group-ring coefficients after using that inverse.

## Statement

Let \(G\) be any discrete group, \(X\in M_k(\mathbb CG)\) and \(A\in M_{l,k}(\mathbb CG)\), with \(k,l\ge1\).
Use the left regular representation, its group trace and the sum of the traces of diagonal entries on matrices.
Suppose
\[
           Y_j=AX^{n_j},\qquad 1\le n_1<n_2<\cdots,\qquad
                  |\operatorname{supp}Y_j|\le b,                     \tag{1}
\]
counting distinct group labels after collecting over all entries.
If \(A\) is injective, then
\[
                   \boxed{\ \sup_{n\ge0}|\operatorname{supp}AX^n|
                                        <\infty.\ }                  \tag{2}
\]
In fact (2) holds if the spaces \(\bigcap_{i=0}^d\ker AX^i\) stabilize as \(d\) increases.
There is an eventual expansion on every residue of some period \(p>0\),
\[
                  AX^{pm+r}=\sum_i g_i^m C_i(m),\qquad 0\le r<p,     \tag{3}
\]
where the lists are finite and may depend on \(r\).
Each \(C_i(m)\) is supported on a fixed finite set with coefficients that are exponential polynomials, sums of \(f(m)\alpha^m\) with \(f\) polynomial and \(\alpha\in\mathbb C^\times\).
In particular (1) implies (2) for every \(A\) if complex group-ring matrices over \(G\) have integral kernel dimensions, as explained [below](#kernel-intersections).

For integral \(X\) and injective \(A\) this gives all the conclusions of [C2043](Yin_C_A2043_v1.md#statement) with the original \(b\).
In particular, when \(X\) too is injective,
\[
           \boxed{\ \mathcal P_G(X)\ge
                           -k(b-1)\log\max(1,\|X\|).\ }              \tag{4}
\]
Here \(\mathcal P_G\) is the omitted-zero logarithm and the norm is the regular operator norm.
For this application choose a residue in (3) containing infinitely many of the original observations.
It satisfies the second alternative of C2043, whose [lattice argument](Yin_C_A2043_v1.md#keeping-only-the-selected-labels) uses the bound in (1) on those observations.
No bound in terms of \(b\) alone for the intervening support sizes is used.

## Argument

Write \(U_D=L^0(\mathcal N(D))\) for the affiliated algebra of a discrete group \(D\), using affiliated sums and products.
Use the [subgroup inclusions and finite coset independence of C373 v3](Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings).
In particular, the coefficients of a finite sum \(\sum_s s V_s\) on distinct left cosets \(sH\) of \(H\le D\), with \(V_s\) over \(U_H\), are unique.
One can multiply the finite list of entries \(v\) on the right by the common affiliated unit \((1+\sum_v v^*v)^{-1/2}\in\mathcal N(H)\) to obtain bounded coefficients and use orthogonality of Fourier supports.

### Separating translates on a finite union of cosets

First, if \(t_{a,j}\in D\) are a finite list of moving labels with \(t_{a,j}^{-1}t_{a',j}\) leaving every finite set for \(a\ne a'\), then
\[
                        \sum_a t_{a,j}V_{a,j}=0
                  \ \Longrightarrow\ V_{a,j}=0\ \text{for all }a    \tag{5}
\]
for all sufficiently late \(j\), provided the \(V_{a,j}\) range in a fixed finite-dimensional complex space of matrices over \(U_D\).
Indeed apply a common right cutoff as above to a basis.
The resulting bounded matrices lie in the Hilbert space for the trace square norm.
The translates of the finitely many basis vectors have cross inner products tending to zero by approximation with finite Fourier sums.
Taking orthonormal bases gives a squared norm of the sum at least half the sum of squared norms for all late indices.
Cancel the cutoff.
This is the [fixed translate argument in C2029](Yin_C_A2029_v1.md#fixed-translates-in-varying-groups).
Taking adjoints gives the version with moving labels on the right, using \(t_{a,j}t_{a',j}^{-1}\).

Let \(S\) be a finite subset of \(D/H\) and write
\[
                    V(S)=\sum_{sH\in S}sU_H
\]
entrywise for matrices.
For each \(a\) and \(p\in S\), suppose \(t_{a,j}^{-1}p\) is constant or takes pairwise distinct values.
Let \(S_a\) be the set of its constant values as \(p\) varies.
We claim that for all sufficiently late indices
\[
       \sum_a t_{a,j}V_{a,j}\in V(S)
                   \ \Longrightarrow\quad V_{a,j}\in V(S_a)
                                      \quad\text{for every }a.        \tag{6}
\]
For \(S=\varnothing\) this is (5).

For each \(p\in S\) take a separate copy of the direct sum of groups of order two indexed by \(D/H\), with \(D\) acting by left translation.
Work in the semidirect product of all these copies by \(D\).
In copy \(p\) write \(u_p,v_p\) for the lamps at \(p,H\) respectively.
The commuting differences \(1-T_p\), where \(T_p W=u_p W v_p^{-1}\), have
\[
       \ker\left(\prod_{p\in S}(1-T_p)\bigg|_{U_D}\right)=V(S).
\]
This is the single-list case of [C1931 (13)](Yin_C_A1931_v1.md#a-bound-at-a-single-scale-for-the-union-of-cosets) and its [zero case](Yin_C_A1931_v1.md#conclusion-on-the-common-support), with common subgroup \(H\) and index bound one.
Each summand in \(V(S)\) is fixed by its corresponding \(T_p\).

Apply the product to the sum in (6) and write \(u_E,v_E\) for products over \(E\subseteq S\).
The resulting zero sum has moving left labels \(u_E t_{a,j}\) and right coefficients \((-1)^{|E|}V_{a,j}v_E^{-1}\) in a fixed finite-dimensional space.
For different \(a\) the left quotients escape by projection onto \(D\).
For a common \(a\) the quotient is the product of the lamps in copies \(p\in E\triangle E'\) at positions \(t_{a,j}^{-1}p\).
It is constant if all these positions are constant and escapes otherwise.
Group together the terms with constant quotients by absorbing the fixed right shifts into the coefficients.
By (5) each group sums to zero.
For fixed \(a\) take the group containing \(E=\varnothing\) and remove \(t_{a,j}\) on the left.
This is precisely the product of differences at the constant preimages applied to \(V_{a,j}\), with the corresponding right lamps still at \(H\).
The same kernel identity, or the identity map if \(S_a=\varnothing\), proves (6).
The coordinates of \(V_{a,j}\) on these fixed cosets range in finite-dimensional complex spaces, by linearity and uniqueness of extraction on the intersection with \(V(S_a)\).

### An expansion with affiliated coefficients

For \(L\le G\), let \(E_L\) be the space of \(z\in M_{l,k}(U_G)\) for which \(zX^n\) admits an eventual expansion as in (3) with directions in \(L\), allowing each \(C_i(m)\) to be a finite sum of fixed matrices over \(U_G\) times scalar exponential polynomials.
It is a complex vector space stable under \(Tz=zX\) and scalar left multiplication by \(\mathbb CL\), since shifts conjugate directions in \(L\).
Periods may always be replaced by multiples, and \(Tz\in E_L\) implies \(z\in E_L\) by shifting indices.

For \(H\le Z(L)\) we need the implication
\[
         T^{n_j}z\ \in\ E_L+\sum_{a=1}^d c_{a,j}w_a
              \quad\text{on an infinite subsequence}
                   \quad\Longrightarrow\quad z\in E_L,              \tag{7}
\]
where \(w_a\in M_{l,k}(U_G)\) are fixed, \(c_{a,j}\in\mathbb CH\) and their support sizes are bounded.
The [localized cyclic-space argument of C2035 (10)](Yin_C_A2035_v1.md#a-finite-list-of-coefficients-modulo-the-known-rows) applies on \(M_{l,k}(U_G)/E_L\).
For clarity, that part uses only a \(\mathbb CH\)-module, an injective endomorphism \(T\) on the quotient and the finite list in (7).
For each torsion character it localizes to the fraction field of the torsion-free abelian quotient.
The orbit of the class of \(z\) there is cyclic of finite dimension, since infinitely many iterates lie in the span of \(d\) fixed vectors.
Projecting those vectors to the cyclic space and clearing their fixed denominators gives the bounded Laurent support condition of [C2035 (9)](Yin_C_A2035_v1.md#sparse-vectors-in-a-finite-dimensional-cyclic-space).
Thus a product of factors \(T^q-\lambda h\), with \(q\ge1,\lambda\ne0,h\in H\), kills the localized class.
As in C2035, a finite cover of the torsion character space and the sum of the denominator squares give
\[
                  a\prod_\nu(T^{q_\nu}-\lambda_\nu h_\nu)z\in E_L
\]
for a non-zero-divisor \(a\in\mathbb CH\).
Only the subgroup generated by the countably many coefficient labels is needed.

Here the removal of factors requires no sparsity of the intermediate orbits.
The coefficient \(a\) is invertible in \(U_H\), by decomposition of its finitely generated support subgroup into a free abelian and a finite part.
Each finite character gives a nonzero Laurent polynomial by the non-zero-divisor assumption, and such a polynomial is nonzero almost everywhere on the torus by induction and Fubini.
Its inverse commutes with the directions, so left multiplication by \(a^{-1}\) preserves \(E_L\).

If \(y=(T^q-\lambda h)w\in E_L\), take a common multiple \(p\) of \(q\) and a period for \(y\).
Then \(y'=(T^p-\lambda' h')w\) has an expansion with period \(p\), by factoring the difference of powers, with \(\lambda'=\lambda^{p/q}\) and \(h'=h^{p/q}\).
On each residue the sequence \(u_m=T^{pm+r}w\) satisfies \(u_{m+1}=\lambda'h'u_m+T^{pm+r}y'\).
Dividing by successive powers of \(\lambda'h'\) reduces the formula to partial sums of
\[
                            f(m)(\alpha g)^m B,\qquad
                g\in L,\quad \alpha\ne0,\quad B\in M_{l,k}(U_G)
\]
because \(h'\) is central in \(L\).
For \(g\) of finite order use finite Fourier inversion and ordinary scalar partial sums.
For \(g\) of infinite order the element \(\alpha g-1\) is an affiliated unit by Fourier transformation on the infinite cyclic subgroup.
Solve \(\alpha g\,Q(m+1)-Q(m)=f(m)\) for a polynomial \(Q\) over \(U_{\langle g\rangle}\) by descending coefficients, dividing at each step by \(\alpha g-1\).
Then \((\alpha g)^m Q(m)B\) has the prescribed forward difference.
Multiplying back by \((\lambda'h')^m\) preserves the allowed form.
This proves (7).

### Lifting an observation

First assume \(\ker A\) is \(X\)-invariant.
Let \(A^\dagger\) denote the affiliated inverse between the supports extended by zero.
Put
\[
                  P=AA^\dagger,\qquad Z=AXA^\dagger .
\]
Since \(A^\dagger A\) projects onto \((\ker A)^\perp\), invariance gives \(ZA=AX\), and hence
\[
          PY_j=Y_j,\qquad ZY_j=Y_jX,\qquad
                   Y_j A^\dagger=Z^{n_j}P.                           \tag{8}
\]
No boundedness of \(Z\) is assumed.

Pass to a subsequence of constant label count \(b'\le b\) and write
\[
                        Y_j=\sum_{i=1}^{b'}g_{i,j} M_{i,j},
                      \qquad M_{i,j}\in M_{l,k}(\mathbb C).
\]
If a selected \(Y_j\) is zero, (3) follows from eventual vanishing.
For the proof below thin any infinite index set to \(J\) so that among the finitely many sequences
\[
                   g_{i,j}x,\qquad x\in\{1_G\}\cup\operatorname{supp}X
\]
each quotient of a pair, in either order of taking inverses, is constant or takes pairwise distinct values.
One can always make these choices in succession since each condition survives further thinning.
Fix \(j_0\in J\) and set
\[
                   c_i=(g_{i,h}g_{i,j_0}^{-1})_{h\in J}\in G^J .
\]
Let \(G\) act on \(G^J\) by simultaneous conjugation and let \(N'\) be the free group on letters \(v_c\) indexed by \(c\in G^J\), with the resulting permutation action on the letters.
In \(N'\rtimes G\) define
\[
              \widetilde Y_j=\sum_i v_{c_i}g_{i,j}M_{i,j}.
\]
For every sufficiently late \(j\in J\),
\[
                     P\widetilde Y_j=\widetilde Y_j,\qquad
                     Z\widetilde Y_j=\widetilde Y_j X.               \tag{9}
\]

Indeed, in the unlifted identities the terms have the form \(V_j s_j\) with \(s_j=g_{i,j}x\) on the list and \(V_j\) in a fixed finite-dimensional space over \(\mathbb C\) of matrices over \(U_G\).
On the left, \(x=1_G\) and \(V_j\) is \(P M_{i,j}\) or \(Z M_{i,j}\).
On the right use \(M_{i,j}\) or \(M_{i,j}X_x\), with the appropriate sign when taking the difference.
Group terms by constancy of \(s_j t_j^{-1}\), choosing a representative \(t_j\) for each class.
Write \(s_j=y t_j\) with \(y\in G\) fixed.
The right-translate version of (5) shows that in each class separately the signed coefficients \(V_j y\) sum to zero.
For \(c=(t_h t_{j_0}^{-1})_{h\in J}\), we have \(c_i=y c y^{-1}\) since \(x\) cancels from the right quotient of \(s_h,s_{j_0}\).
Consequently the lifted term is
\[
                        V_j v_{c_i} s_j=V_j y v_c t_j.
\]
The same cancellation proves (9), without having to commute an affiliated coefficient through a new letter.

### Induction on recurrent positions

For any group \(N\) with a \(G\)-action by automorphisms, work in \(K=N\rtimes G\).
Write \(g\cdot p\) for the action on \(p\in N\), so \(g p=(g\cdot p)g\) in \(K\).
Let
\[
            B=\sum_{p\in S}p B_p,\quad S\subset N\text{ finite},
                  \quad B_p\in M_{l,k}(U_G),\qquad PB=B,\quad ZB=BX. \tag{10}
\]
Set \(B_p=0\) for \(p\notin S\).
For an infinite index set \(J_0\) put
\[
\begin{split}
 I(p,J_0)&=\{i:g_{i,j}^{-1}\cdot p
                     \text{ takes some value infinitely often on }J_0\},\\
 L_i(J_0)&=\langle g_{i,j}g_{i,h}^{-1}:j,h\in J_0\rangle,\\
 L(p,J_0)&=\langle L_i(J_0):i\in I(p,J_0)\rangle.
\end{split}
\]
We prove simultaneously for all these data that
\[
                              B_p\in E_{L(p,J_0)}.                    \tag{11}
\]
We induct on \(|I(p,J_0)|\).
Only \(p\in S\) needs consideration.

Thin \(J_0\) to \(J\) as for (9).
Also make \(g_{i,j}^{-1}\cdot p'\) constant or pairwise distinct for each position \(i\) and each \(p'\in S\).
For each pair \(i,l\), including \(i=l\), if the current index set has an infinite subset on which \(L_i,L_l\) commute elementwise, take one.
After these finitely many thinnings each pair either commutes on \(J\) or fails to commute on every infinite further subset, as in the [simultaneous extractions of C2034](Yin_C_A2034_v1.md#simultaneous-extractions).
Use \(j_0,c_i\) for this final \(J\).

The equalities (8) and (10) give, with \(F=A^\dagger B\) over \(U_K\),
\[
                         Y_j F = B X^{n_j}\in\sum_{p'\in S}p' U_G    \tag{12}
\]
entrywise.
Group labels of \(Y_j\) by \(c_i=c\).
This is exactly constancy of \(g_{i,j}^{-1}g_{l,j}\) within a class.
Choose one representative \(t_{c,j}=g_{i(c),j}\) in each class, and write its part of \(Y_j\) as \(t_{c,j}R_{c,j}\).
The \(R_{c,j}\) have fixed finite supports by inclusion.
Thus the products \(R_{c,j}F\) vary in a fixed finite-dimensional complex space of matrices over \(U_K\).

Apply (6) in \(D=K\) with \(H=G\), identifying \(K/G\) with \(N\) by \(p'G\leftrightarrow p'\).
Its separation hypothesis holds by the choice of classes and thinning.
For every sufficiently late \(j\in J\) we get
\[
           t_{c,j}R_{c,j}F=\sum_{p'\in S} p' D_{c,p',j},\qquad
           D_{c,p',j}=t_{c,j} W_{c,p',j},                            \tag{13}
\]
where the \(W_{c,p',j}\) lie in fixed finite-dimensional complex spaces of matrices over \(U_G\).
The entry is zero unless \(t_{c,j}^{-1}\cdot p'\) is constant on \(J\).
Indeed the cosets obtained from (6) before the translation by \(t_{c,j}\) are precisely these constant preimages.
Distinct targets have distinct preimages.
In particular summing \(D_{c,p,j}\) over \(c\) gives \(B_p X^{n_j}\) by (12) and coset independence.
If \(I(p,J_0)\) is empty, every term is zero and eventual vanishing proves (11).

Now use the larger group \((N'\times N)\rtimes G\), with the diagonal action and the letters from (9).
The two semidirect products used in (9) and (10) embed with the same copy of \(G\).
In its affiliated algebra form
\[
                   D_j=\widetilde Y_j F
                       =\sum_c\sum_{p'\in S} v_c p' D_{c,p',j},       \tag{14}
\]
where the sum ranges over the classes \(c\) and \(p'\in S\).
All the coordinates \(v_c p'\) are distinct.
We have \(P D_j=D_j\) by (9).
Also
\[
             F X=A^\dagger B X=A^\dagger ZB
                      =A^\dagger A X A^\dagger B .
\]
For injective \(A\) this gives \(F X=X F\), so (9) yields \(ZD_j=D_jX\).
For general \(A\) with invariant kernel, \(Y_j(I-A^\dagger A)=0\) because \(X^{n_j}\ker A\subseteq\ker A\).
Apply (5) to
\(\sum_c t_{c,j}R_{c,j}(I-A^\dagger A)=0\).
Each class separately kills \(I-A^\dagger A\) for all sufficiently late \(j\), hence so does \(\widetilde Y_j\).
It follows that
\[
             ZD_j=\widetilde Y_j X F
                    =\widetilde Y_j A^\dagger A X A^\dagger B
                    =D_j X .
\]
Thus (14) has exactly the form required in (10), with the new group of coordinates \(N'\times N\).
This use of finite tracial group algebras avoids applying an unbounded inverse to a column in an infinite matrix amplification.

Put \(L=L(p,J)\).
For each contributing class in (13) at \(p\), write \(i=i(c)\), so \(i\in I(p,J)\).
Retain the class if \(L_i(J)\) centralizes all of \(L\).
The retained groups generate a subgroup \(H\le Z(L)\).
For a class not retained, choose \(l\in I(p,J)\) for which \(L_i(J),L_l(J)\) fail to commute.
Then
\[
               I(v_c p,J)\subseteq I(p,J)\setminus\{l\}.            \tag{15}
\]
Indeed projection onto \(N\) gives the inclusion in \(I(p,J)\).
Recurrence of \(l\) on the new coordinate would make \(g_{l,j}^{-1} c g_{l,j}\) constant on an infinite \(J'\subseteq J\), since the new letters are distinct.
Every difference \(g_{l,j}g_{l,h}^{-1}\) on \(J'\) would commute with each coordinate of \(c\), which together generate \(L_i(J)\).
This contradicts the thinning on the pair \(i,l\), even if \(i=l\).

The induction hypothesis on (14) gives \(D_{c,p,j}\in E_L\) for every dropped class, since \(L(v_c p,J)\le L\).
For a retained class,
\[
                 D_{c,p,j}
                    =(t_{c,j}t_{c,j_0}^{-1})t_{c,j_0}W_{c,p,j},
                       \qquad t_{c,j}t_{c,j_0}^{-1}\in H .
\]
Expanding the fixed finite-dimensional spaces in bases now puts \(B_p X^{n_j}\) in (7) for all sufficiently late \(j\in J\).
Thus \(B_p\in E_L\subseteq E_{L(p,J_0)}\), proving (11).

Take \(N\) trivial and \(B=A\) to obtain the expansion of \(AX^n\) with affiliated coefficients.

### Returning to finite support

Choose a residue \(r\) of a period \(p\) containing infinitely many observations.
By further passing to a multiple of \(p\), grouping and choosing a residue again, assume distinct directions \(g_i\) have distinct powers at every common positive exponent.
It suffices to take a common multiple of one equalizing exponent for each original pair admitting one.
Write
\[
                         AX^{pm+r}=\sum_i g_i^m C_i(m)
\]
on a tail with the affiliated coefficients just obtained.
The quotients \(g_i^{-m}g_l^m\) escape for \(i\ne l\), since two coincidences would imply equality of positive powers.
Apply (5) to the difference between the right side at the selected \(m\)'s and the sparse matrices in (1).
First thin so that all pairwise left quotients in this combined finite list of moving labels are constant or escape.
Every class contains at most one \(g_i^m\).
Consequently on an infinite subsequence every \(C_i(m)\) is a group-ring matrix supported on a fixed finite set \(S_i\), obtained from the fixed relative positions of the sparse labels in its class.

There is an identity
\[
                             C_i(m)X^p=g_i C_i(m+1)                  \tag{16}
\]
for every sufficiently large \(m\).
Indeed compare the formula at consecutive indices by right multiplication by \(X^p\), and apply (5) using the finite-dimensional spaces of the affiliated coefficients and their products by these fixed factors.
Fix one selected \(m\) beyond that threshold.
Equation (16) gives group-ring coefficients at every later index.
Their complex span is finite-dimensional, so a basis from this tail gives a common finite support.
The numerical coordinates are exponential polynomials by restricting linear functionals on the original finite-dimensional coefficient spaces, extending from the tail spans.
Multiplication on the right by \(X^a\), \(0\le a<p\), and shifting the index when needed give all residues in (3).
This proves (2) when \(\ker A\) is invariant.

Finally, if the intersections in the statement stabilize at \(d\), use the vertical stack of \(AX^i\), \(0\le i\le d\), in place of \(A\).
Its kernel is \(X\)-invariant by equality at \(d,d+1\), and the observed products of the stack have bounded support sizes by (1) and multiplication on the right by the fixed powers.
Taking its first block gives (3) and (2) for the original multiplier.

### Kernel intersections

Put \(K_d=\bigcap_{i=0}^d\ker AX^i\), with \(K_{-1}\) the whole space.
Each \(K_d\) for \(d\ge0\) is the kernel of the finite vertical stack used above.
Equality \(K_d=K_{d+1}\) implies invariance and hence equality at every later step.
Every strict inclusion decreases the von Neumann dimension by a positive amount, by faithfulness of the trace.
Thus if all these stacks have integer kernel dimensions, there are at most \(k\) strict drops, including the first comparison with \(K_{-1}\).
In particular, on a torsion-free group any counterexample to (1) implying (2) would already refute [A0001](../tasks/Yin_T_A0001_v1.md#contract) on one of the stacks with \(0\le d\le k\).

For comparison take \(G=(\bigoplus_{\mathbb Z} C_2)\rtimes\langle t\rangle\), where \(t\) shifts the lamp positions by one.
Let \(a\) be the lamp at zero and \(A=1-a\).
With \(X=t\), each \(AX^n\) has two labels, yet \(K_d\) decreases strictly forever.
Indeed \(K_d\) consists of vectors fixed by \(a_i=t^{-i}at^i\) for \(0\le i\le d\).
The orthogonal projection is
\[
                         \prod_{i=0}^d \frac{1+a_i}{2}.
\]
The lamps commute and are independent involutions, so this product of projections has trace \(2^{-d-1}\) from its identity coefficient.
In particular even nonzero scalar group-ring elements on this same group have no uniform positive lower bound on their ranks.
Keeping \(A\) and changing to \(X=a+(1+a)t\) gives \(AX=-A\), hence \(K_d=K_0\) and \(AX^n=(-1)^n A\).
Thus stabilization can hold for a noninjective multiplier on a group without such a rank bound, and the two-label condition by itself does not imply stabilization.

### Scope

The proof allows singular \(X\), arbitrary gaps in (1), and arbitrary complex rectangular multipliers with the stated stabilization property.
It leaves open the support implication for a multiplier whose successive kernel intersections decrease strictly forever.
A multiplier with nontrivial kernel can hide a whole invariant summand, so (4) retains the injectivity assumptions.
The result rules out divergent logarithm through this sparsity test for injective integral matrices, including on torsion-free groups.
It does not establish that arbitrary integral matrices admit such a multiplier.

## Current assessment

[Selected decision](#decision-reviewed-rectangular-observations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse observations (1)–(4) for a rectangular multiplier, kernel intersections, implication for nonintegral dimensions, and the two lamp examples. |
| argument | [Argument](#argument) | Separation by moving translates on cosets, expansion in affiliated coefficients, the lifted observation and recurrent positions, recovery of group-ring coefficients, kernel and determinant conclusions. |
| dependency | [C2043](Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | The alternative using moving labels with the original observed count, lattice dimension and logarithmic estimate. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace-preserving subgroup inclusions and independence on finitely many cosets. |
| dependency | [C2029](Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Asymptotic orthogonality for a fixed finite-dimensional space under separating translations. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | The zero case of the mixed difference estimate for one finite list of cosets of one subgroup. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Character localization in (9)–(10) and the bounded Laurent support argument for a finite-dimensional cyclic space. |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Finite thinning of the commutation tests, including a position compared to itself. |
| support | [C2040](Yin_C_A2040_v1.md#statement) | Earlier case of a commuting multiplier. |
| support | [C2044](Yin_C_A2044_v1.md#statement) | Comparison with a whole finite observation interval. |

### Decision reviewed-rectangular-observations

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:30 |
| status | proved |
| reason | I accept the proof after independent review. The lifted translations separate even with affiliated coefficients and the final recovery uses the original observations. The support implication permits a stabilizing intersection of kernels. The determinant estimate (4) retains both injectivity hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse observations (1)–(4) for a rectangular multiplier, kernel intersections, implication for nonintegral dimensions, and the two lamp examples. |
| argument | [Argument](#argument) | Separation by moving translates on cosets, expansion in affiliated coefficients, the lifted observation and recurrent positions, recovery of group-ring coefficients, kernel and determinant conclusions. |
| dependency | [C2043](Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | The alternative using moving labels with the original observed count, lattice dimension and logarithmic estimate. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Trace-preserving subgroup inclusions and independence on finitely many cosets. |
| dependency | [C2029](Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Asymptotic orthogonality for a fixed finite-dimensional space under separating translations. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | The zero case of the mixed difference estimate for one finite list of cosets of one subgroup. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Character localization in (9)–(10) and the bounded Laurent support argument for a finite-dimensional cyclic space. |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Finite thinning of the commutation tests, including a position compared to itself. |
| support | [C2040](Yin_C_A2040_v1.md#statement) | Earlier case of a commuting multiplier. |
| support | [C2044](Yin_C_A2044_v1.md#statement) | Comparison with a whole finite observation interval. |
| review | [R2018](../audits/reviews/Yin_R_A2018_v1.md#finding) | Independent verification of all assertions, including the two separation arguments, the induction, finite recovery, the kernel examples and the estimate with the original label count. |
