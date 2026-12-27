---
author: Yin
---

# Bounded support on infinitely many powers forces bounded support on every power

Let a square matrix over a complex group algebra have arbitrarily large positive powers using at most \(b\) distinct group elements after collecting coefficients.
Then **all** its powers use a bounded number of group elements.
The conclusion allows arbitrary gaps and arbitrary coefficient growth.
For injective integral matrices on torsion-free groups this gives a group-ring inverse and a nonnegative logarithm equal to the augmented logarithm.

I obtained the proof by first-order recurrences for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It uses the lifting of rows in [C2034](Yin_C_A2034_v1.md#intertwiners-indexed-by-a-group-action).
In that argument one can discard rows that vanish on an invariant subspace.
Here a discarded row has a known expansion on every sufficiently late power.
The issue is to recover such an expansion after taking equations modulo the discarded rows.
The two recovery steps below use respectively the sparsity at the original exponents and the lengths of partial sums along cyclic subgroups.

## Statement

For any discrete group \(G\) and \(X\in M_k(\mathbb CG)\), \(k\ge1\), use the support given by the union of the labels with nonzero collected coefficients over the matrix positions.
If
\[
        |\operatorname{supp}X^{n_j}|\le b,\qquad
                   1\le n_1<n_2<\cdots,                             \tag{1}
\]
then there is a positive integer \(p\) such that, for each \(0\le r<p\),
\[
                X^{pm+r}=\sum_i g_i^m C_i(m)
                          \qquad(m\text{ sufficiently large}).        \tag{2}
\]
The list for each residue is finite, \(g_i\in G\), and each \(C_i(m)\) is a matrix on a fixed finite set of group labels with coefficients that are exponential polynomials over \(\mathbb C\).
These are finite sums of \(f(m)\lambda^m\) with \(f\) an ordinary polynomial and \(\lambda\in\mathbb C^\times\).
Left multiplication by \(g_i^m\) acts on all rows.
In particular
\[
            \boxed{\quad\sup_{n\ge1}|\operatorname{supp}X^n|<\infty.\quad} \tag{3}
\]
Thus the support sizes either stay bounded or tend to infinity.
No injectivity or torsion hypothesis is needed for this part.

For torsion-free \(G\) and \(X\in M_k(\mathbb ZG)\) injective in the regular representation, (1) consequently gives
\[
       X\in GL_k(\mathbb QG),\qquad
       \sup_{n\in\mathbb Z}|\operatorname{supp}X^n|<\infty,\qquad
                \mathcal P_G(X)=\log|\det\varepsilon(X)|\ge0 ,       \tag{4}
\]
where \(\varepsilon\) is augmentation and \(\mathcal P_G\) uses the summed trace.
This is [C2029 (1)](Yin_C_A2029_v1.md#all-powers) and its two-index argument applied to (3).
The class of inputs in (4) has a common lower bound zero without fixing \(b\), the size or the coefficient sum.
The statement leaves matrices whose support sizes tend to infinity untreated.

## Argument

### Expansions with a prescribed subgroup

Write \(Tz=zX\) for the action on \(\mathcal A=M_k(\mathbb CG)\), considered as a left module, so \(T\) commutes with every scalar left translation.
Use \(T^n z=zX^n\).
Every \(z\in\mathcal A\) has bounded support sizes along the same \(n_j\) in (1), with a bound depending on \(z\).
We will repeatedly use subsequences of these exponents within a fixed residue class.

For \(L\le G\), let \(E_L\subseteq\mathcal A\) be the space of \(z\) for which \(T^n z\) admits (2), allowing its own period, with all directions \(g_i\) in \(L\).
The zero sequence uses an empty sum.
One can pass to any multiple of a period, by taking arithmetic subsequences and absorbing fixed powers in the coefficients.
Thus \(E_L\) is a complex vector space.
It is stable under \(T\) and
\[
        Tz\in E_L\ \Longrightarrow\ z\in E_L,                         \tag{5}
\]
by changing the residue and shifting the index, since only eventual equality matters.
It is also stable under left multiplication by \(\mathbb CL\), since a translating label conjugates the directions within \(L\).
We have \(E_{L'}\subseteq E_L\) for \(L'\le L\).

Fix \(H\le Z(L)\).
We first prove two implications, for \(z\in\mathcal A\), using (1) in both.
\[
 \begin{split}
      az\in E_L&\ \Longrightarrow\ z\in E_L
               &&(a\in\mathbb CH\text{ a non-zero-divisor}),\\
      (T^d-\lambda h)z\in E_L&\ \Longrightarrow\ z\in E_L
               &&(d\ge1,\ h\in H,\ \lambda\in\mathbb C^\times).
 \end{split}                                                          \tag{6}
\]
Here \(a\) must act injectively by multiplication on \(\mathbb CH\), hence also on \(\mathbb CG\) by decomposition over right cosets \(Hs\).

### Recovering a row after multiplying by a central coefficient

Suppose \(az\in E_L\).
In its expansion we may assume for any distinct directions \(g_i,g_l\) that
\[
                         g_i^u\ne g_l^u\qquad(u\ge1).
\]
Indeed take a common multiple of one equalizing exponent for each pair with any such equality, pass to that multiple of the period and combine identical directions.
If powers of two resulting directions were equal at a common exponent, such a pair was already on the original list.
Choose a residue \(r\) with infinitely many selected exponents \(pm+r=n_j\).
Write
\[
                   a T^{pm+r}z=\sum_i g_i^m C_i(m).
\]
For a fixed finite set \(S\subset G\), the sets \(g_i^m S\) are disjoint for all large \(m\).
Two coincidences using the same two labels at distinct indices would give equal powers by taking the quotient.
Thus multiplying on the right by \(X^p\) and comparing at \(m+1\) gives
\[
                  g_i^m C_i(m)X^p=g_i^{m+1} C_i(m+1)                \tag{7}
\]
individually for all large \(m\), since the coefficient supports after either operation are still confined to one fixed finite set following the moving powers.

For any fixed finite \(F\subset H\) and distinct directions there are also eventually no equalities
\[
                  g_i^m s=f g_l^m t,\qquad f\in F,\quad s,t\in S .
\]
Otherwise passing to fixed \(s,t,f\) and taking the quotient gives \(g_i^u=f g_l^u f^{-1}=g_l^u\) at some \(u>0\), since \(H\le Z(L)\).

Now take the selected exponents.
The support of \(v_m=T^{pm+r}z\) has at most a fixed number \(b'\) of labels.
Group them into connected components by joining \(s,t\) when \((\operatorname{supp}a)s\) and \((\operatorname{supp}a)t\) meet.
Each component contributes to \(a v_m\) on a set disjoint from the other components.
Within its output, all quotients of labels \(u v^{-1}\) lie in a fixed finite subset of \(H\), since a path through at most \(b'\) vertices uses only labels of \(a\) and their inverses in taking successive quotients.
Hence at a sufficiently large selected exponent each nonzero component contributes to just one direction in the expansion.
A component of zero output has zero input by injectivity of \(a\).
It follows that each \(g_i^m C_i(m)\) separately is left divisible by \(a\) over the group ring at such an exponent.

Fix one such \(m\).
Equation (7) propagates this divisibility to all larger indices, and commuting \(a\) past \(g_i\) gives \(C_i(m')\in a\mathcal A\) for all these \(m'\).
The vectors \(C_i(m')\) belong to a fixed finite-dimensional complex space.
On their span the inverse to multiplication by \(a\) is a linear map into \(\mathcal A\) whose image has a common finite support by taking a basis.
The resulting coordinates are still exponential polynomials, since linear functionals on that span extend to the fixed finite-dimensional coordinate space.
This gives (2) for \(T^{pm'+r}z\).
For every other residue multiply by one of \(1,X,\ldots,X^{p-1}\) on the right and shift the index if needed.
This proves the first implication in (6).

### Partial sums along cyclic subgroups

We need an elementary fact about finite sums of the form
\[
           V_N=V_0+\sum_i\sum_{m=0}^{N-1} d_i^m C_i(m)
                       \qquad(N\ge1),                                \tag{8}
\]
where the directions \(d_i\) lie in \(L\) and the coefficients have the form in (2).
If the supports of \(V_N\) are bounded in size for arbitrarily large \(N\) along one subsequence, then \(V_N\) itself has an expansion of type (2), using only directions in \(L\).
The conclusion concerns the whole sequence.

Every exponential polynomial satisfies a linear recurrence with nonzero first and last coefficients, from the product of the powers of the shift minus each nonzero base.
It extends to all integer indices.
It either vanishes identically or has a nonzero term in every interval of some fixed length, by forward and backward recurrence.
The same is true of vector-valued exponential polynomials.
Their partial sums are exponential polynomials as well, since the partial sums satisfy the recurrence with one additional shift minus the identity.
Equivalently one can sum a polynomial times \(\lambda^m\) by inverting \(f(m)\mapsto\lambda f(m+1)-f(m)\) on polynomials of bounded degree for \(\lambda\ne1\), or by ordinary polynomial differences at \(\lambda=1\).

After expanding the fixed supports, the finite-order directions in (8) contribute exponential polynomials on fixed labels by finite Fourier inversion of their periodic sequences.
For the remaining directions group them by having equal nonzero powers, allowing different positive or negative exponents.
This is an equivalence relation by taking common multiples.
In one class fix a representative \(d\).
There is a common positive integer \(p\) such that \(d_i^p=d^{a_i}\) in this class with nonzero integers \(a_i\), and we can use the same \(p\) for all classes.
Fix \(N=pM+r\) with \(0\le r<p\) on an infinite selected subsequence.
The incomplete last block of fewer than \(p\) terms already has the desired form in \(M\), and its removal preserves bounded support size on this subsequence.
Splitting \(m\) into residues modulo \(p\), the remaining moving terms in the class are sums
\[
               \sum_{l=0}^{M-1} F(l)\, d^{a l+c}s ,
\]
where \(F\) is a numerical matrix of exponential polynomials, \(a\ne0\), \(c\in\mathbb Z\), and \(s\) is a chosen representative of a right coset of \(\langle d\rangle\).
There are only finitely many such cosets.
Two rays belonging to different direction classes have at most one label in common, since two common labels would give equal nonzero powers by taking their quotient.
Different cosets within one class are disjoint.
Thus bounded support persists on each individual coset after discarding finitely many possible intersections.
The two signs of \(a\) also interfere on at most finitely many labels.
Replace \(d\) by its inverse for the negative sign.

For a fixed positive speed \(a\), reduce \(c\) modulo \(a\) by shifting \(l\) by a fixed integer.
This changes only a bounded number of terms at the beginning and the end, each already of the form required in \(M\).
Combine the sequences now having the same \(a,c\).
If any combined coefficient sequence is nonzero, take the largest such speed \(a\), and a residue \(c\) there with nonzero sequence.
For a real \(\theta<1\) sufficiently close to one, all the labels with \(\theta M<l<M\) in this residue lie beyond the reach of every smaller speed for large \(M\).
Other residues of speed \(a\) cannot contribute there either.
The bounded gaps between nonzero coefficients now force unbounded support even on the selected subsequence.
This contradiction leaves just the finite boundary terms, proving the desired expansion on the chosen residue of \(N\).
Changing \(N\) by a bounded amount adds or removes only a bounded number of terms with the same form by (8).
This proves the assertion on every residue.

Suppose now \(y=(T^d-\lambda h)z\in E_L\) in (6).
Take a common multiple \(p\) of \(d\) and a period for \(y\).
Then \(y'=(T^p-\lambda' h')z\), with \(\lambda'=\lambda^{p/d}\), \(h'=h^{p/d}\), is a finite sum of scalar left translates of \(T^i y\) by the difference of powers identity.
It has an expansion with period \(p\).
On a residue \(r\) with infinitely many selected exponents let \(u_m=T^{pm+r}z\).
We have
\[
           u_{m+1}=\lambda'h' u_m+T^{pm+r}y'.
\]
Thus \((\lambda'h')^{-M}u_M\) has form (8) after absorbing finitely many initial terms into the constant.
In fact the summand at \(m\) is \((\lambda'h')^{-m-1}T^{pm+r}y'\).
The element \(h'\) commutes with every direction in \(L\), so the new directions still lie in \(L\).
The selected support bound follows from (1).
The assertion about (8) now gives an expansion for the normalized sequence.
Multiplication back by \((\lambda'h')^M\) keeps the required form after any passage to progressions, again by centrality.
Using the bounded shifts to the remaining residues as before proves the second implication in (6).

### Sparse vectors in a finite-dimensional cyclic space

We record precisely the field calculation needed below.
Let \(H_1\) be free abelian of finite rank, \(K_1=\operatorname{Frac}\mathbb C H_1\), and let \(A\) be an invertible linear map on a nonzero finite-dimensional \(K_1\)-space with cyclic vector \(v\).
Suppose that, in fixed coordinates, all vectors \(a A^{n_j}v\) on an infinite subsequence have Laurent polynomial entries using a bounded number of monomials, for some fixed \(0\ne a\in\mathbb C H_1\).
Then \(v\) is annihilated by a finite product of factors
\[
                      A^p-\lambda h,\qquad
             p\ge1,\quad \lambda\in\mathbb C^\times,\quad h\in H_1. \tag{9}
\]
In each factor \(h\) acts by scalar multiplication.

Here is the application of [the differentiation argument of C2033](Yin_C_A2033_v1.md#separating-powers-by-differentiation) and [its monomial conclusion](Yin_C_A2033_v1.md#the-roots-have-monomial-powers).
Replace the cyclic vector by \(av\), which is still cyclic.
Over a finite splitting field of the minimal polynomial, group the roots by constant ratios, with representatives \(\beta_i\).
The summands of \(A^n(av)\) are \(\beta_i^n u_{i,n}\) with \(u_{i,n}\) in fixed finite-dimensional complex spaces by binomial expansion on the primary summands.
None of these vectors vanishes since the cyclic vector survives every nonzero primary projection and \(A\) is invertible.
Use the Euler derivation \(\partial\) with rationally independent weights on a basis of \(H_1\), extended to the splitting field.
The bounded number of Laurent monomials gives a polynomial of bounded degree \(P_n\ne0\) over \(\mathbb C\) annihilating the selected vector at \(\partial/n\).
Separation for the \(\beta_i^n\) gives
\[
             P_n(\partial/n+\partial\beta_i/\beta_i)u_{i,n}=0
\]
for each \(i\) at all sufficiently late selected indices.
The bounded-degree compositions take values in fixed finite-dimensional complex spaces.
Normalizing the coefficients of \(P_n\) and each \(u_{i,n}\) separately and passing to a limit shows that each \(\partial\beta_i/\beta_i\) is a root of a nonzero complex polynomial, hence constant.
By the minimal polynomial calculation in C2033 a positive power of each \(\beta_i\) is a constant times a monomial.
The same is true of every root.
Choosing one factor in (9) for each root, repeated to at least its multiplicity in the minimal polynomial, gives the assertion.
For \(H_1\) trivial use the ordinary complex minimal polynomial directly.

### A finite list of coefficients modulo the known rows

Continue with \(H\le Z(L)\).
Suppose for \(z\in\mathcal A\), fixed \(v_1,\ldots,v_c\in\mathcal A\), and infinitely many \(j\) in (1),
\[
         T^{n_j}z \ \in\ E_L+\sum_{i=1}^c a_{i,j}v_i,\qquad
      a_{i,j}\in\mathbb CH,\qquad
                       \sup_{i,j}|\operatorname{supp}a_{i,j}|<\infty .
                                                                       \tag{10}
\]
Then \(z\in E_L\).
To see this use the \(\mathbb CH\)-module \(\mathcal A/E_L\), where \(T\) is well defined and injective by (5).
Write \([z]\) for a class in this module.
We include the details for an arbitrary abelian \(H\), since imposing finite generation on the group of all label differences would restrict (1).

Put \(H_t\) equal to the torsion subgroup of \(H\).
For a character \(\chi:H_t\to\mathbb T\) choose an extension \(\widetilde\chi\) to \(H\).
Only a countable \(H\) is needed here, since the applications use groups generated by countably many label differences.
One can also first restrict \(H\) in (10) to the subgroup generated by the indicated coefficient supports.
Extend on one generator at a time, choosing an arbitrary circle value when no power already belongs to the domain and a root of the prescribed value at the least positive such power otherwise.
With \(\overline H=H/H_t\), send
\[
                h\longmapsto\widetilde\chi(h)\overline h
                      \quad\text{in }\mathbb C\overline H .
\]
This is a surjection on group algebras and the target is a domain by passing to finitely generated torsion-free abelian subgroups.
Localize at the multiplicative set of elements with nonzero image.
The resulting ring is exactly \(K_\chi=\operatorname{Frac}\mathbb C\overline H\).
Indeed an element with zero image is killed by the character projection for \(\chi\) on the finite subgroup generated by the torsion differences among its finitely many labels.
That projection has image one, since on the finite subgroup it is the average with coefficients \(\overline{\chi(h)}\).
This also shows that whether an element has nonzero image depends only on the values of \(\chi\) at finitely many torsion elements.

Localize the module as well, writing \(v\) for the image of \([z]\).
The map \(T\) remains injective, since a fraction is zero just when a permitted denominator kills its numerator, and \(T\) commutes with every denominator.
If \(v\ne0\), its nonnegative \(T\)-orbit spans a finite-dimensional cyclic space over \(K_\chi\).
In fact the infinitely many vectors in (10) lie in the span of \(c\) fixed vectors after localization, so there is a nontrivial polynomial relation on \(v\).
The restriction of \(T\) to the cyclic space is invertible by injectivity and finite dimension.

Choose a basis there and project the span of that space and the images of the \(v_i\) linearly onto the cyclic space, fixing it.
Only finitely many field elements occur in the matrix of \(T\) there, the coordinates of \(v\) and the projected \(v_i\).
They belong to the fraction field of \(\mathbb C H_1\) for some finitely generated free abelian \(H_1\le\overline H\), by taking all the labels in their numerators and denominators.
Cyclicity and invertibility persist over this smaller field by the same nonzero minors.
After clearing a fixed common denominator for the projected \(v_i\), (10) gives Laurent coordinates for the selected powers with a uniformly bounded number of labels in \(\overline H\).
In fact the coordinates lie in \(\mathbb C H_1\).
An element of \(\mathbb C\overline H\) whose product by a nonzero element of \(\mathbb C H_1\) lies in \(\mathbb C H_1\) has no component on any other coset, by the domain property on each coset.
This applies since the cleared coordinates belong to the smaller fraction field.

Apply (9) and lift the finitely many directions to \(H\), absorbing the character factors into the nonzero constants.
Consequently in \(\mathcal A/E_L\) there is an equality
\[
                       a_\chi F_\chi(T)[z]=0,
\]
where \(a_\chi\in\mathbb CH\) has nonzero image at \(\chi\) and \(F_\chi\) is a product of the factors in the second line of (6).
When \(v=0\) the empty product suffices.
Here \(a_\chi\) exists precisely by the criterion for vanishing in the localization.

Finitely many of these coefficients \(a_1,\ldots,a_m\) have nonzero images covering all characters.
Indeed the characters form a closed subset of a countable product of finite sets of possible roots of unity, compact by diagonal extraction, and the nonvanishing conditions depend on finitely many coordinates.
Put \(a=\sum_i a_i^*a_i\).
It has nonzero image at every character, since the quotient maps preserve the adjoint and the coefficient at the identity of the sum of squares is positive when one entry is nonzero.
It follows that \(a\) is a non-zero-divisor.
Otherwise in a finitely generated abelian subgroup supporting \(a\) and a nonzero element it kills, some character of that subgroup's finite torsion part would annihilate the entire component of \(a\) by the Laurent domain property.
Extend that character to \(H_t\) as above.
The torsion-free quotient of the finitely generated subgroup embeds in \(\overline H\), giving the contrary zero image there.
The finitely many products \(F_i\) commute with each other and the coefficients, so \(a\prod_i F_i(T)z\in E_L\).
The two implications in (6), applied first to \(a\) and then one factor at a time, prove (10)'s conclusion.

### Keeping the directions inside the previous subgroup

We use [C2034 (6)–(11)](Yin_C_A2034_v1.md#intertwiners-indexed-by-a-group-action) to put the rows into (10).
We give the induction explicitly, since we need the directions in \(E_L\) to commute with the retained translations and impose no injectivity on \(X\).

Fix a subsequence with the number \(a\le b\) of labels constant, writing
\[
             X^{n_j}=\sum_{i=1}^a g_{i,j} M_{i,j},\qquad
                              M_{i,j}\in M_k(\mathbb C).
\]
The case \(a=0\) gives eventually zero powers immediately.
Let \(\Omega\) be any left \(G\)-set, and let \(B=(B_p)_{p\in\Omega}\) be a finitely supported family in \(\mathcal A\), supported in \(F\).
Suppose \(X_\Omega B=B X\), where
\[
                (Y_\Omega B)_p=\sum_x xY_x B_{x^{-1}p}
                                   \quad(Y=\sum_x xY_x).
\]
Here the \(Y_x\) are ordinary matrices.
This action respects products and commutes with right multiplication of the entries.
For an infinite index set \(J\) define
\[
 \begin{split}
       I(p,J)&=\{i:g_{i,j}^{-1}p\text{ takes some value infinitely often on }J\},\\
       A_i(J)&=\langle g_{i,j}g_{i,l}^{-1}:j,l\in J\rangle,\\
       L(p,J)&=\langle A_i(J):i\in I(p,J)\rangle .
 \end{split}
\]
We prove simultaneously for all these data that
\[
                              B_p\in E_{L(p,J)}                       \tag{11}
\]
by induction on \(|I(p,J)|\).
Outside \(F\) this is automatic.
When \(I(p,J)\) is empty, the \(p\)-entry of \((X^{n_j})_\Omega B\) vanishes eventually along \(J\) since \(F\) and the position list are finite.
Thus \(B_p X^{n_j}=0\) for one exponent, which suffices for eventual vanishing.

In the induction step use the [simultaneous extractions in C2034](Yin_C_A2034_v1.md#simultaneous-extractions).
On the infinite remaining set \(J'\), each \(g_{i,j}^{-1}r\) for \(r\in F\) is either constant or pairwise distinct and outside \(F\).
Let \(I_r\) denote the positions with constant value \(q(i,r)\) in \(F\).
Thus \(I_p\subset I(p,J)\).
All coincidences \(xg_{i,j}t=yg_{l,j}u\) needed for \(X_\Omega(B X^{n_j})=(B X^{n_j})X\) are constant in truth value on \(J'\), by the finite supports in C2034 (8).
For each pair \(i,l\), including equal positions, the two groups \(A_i(J'),A_l(J')\) either commute elementwise or fail that test on every infinite further subset.
These are finitely many thinnings, retaining the positive test if it can be achieved.

Fix \(j_0\in J'\) and \(a_i=(g_{i,j}g_{i,j_0}^{-1})_{j\in J'}\).
On \(\Omega'=\Omega\times G^{J'}\), with simultaneous conjugation in the second coordinate, form for each \(j\in J'\)
\[
     D^{(j)}_{r,c}=\sum_{\substack{i\in I_r\\ a_i=c}}
                                     g_{i,j}M_{i,j}B_{q(i,r)}
                  \quad(r\in F),
              \qquad D^{(j)}_{r,c}=0\quad(r\notin F).
\]
These are the [lifted families of C2034](Yin_C_A2034_v1.md#an-additional-coordinate).
Summing over \(c\) gives \(B_r X^{n_j}\).
In the intertwining identity for this sum, identical group labels have identical added coordinates by comparing their equalities at every index with the equality at \(j_0\).
Thus \(X_{\Omega'}D^{(j)}=D^{(j)}X\), with a finite family for each \(j\).

Call \(i\in I_p\) retained if \(A_i(J')\) commutes elementwise with all \(A_l(J')\) for \(l\in I(p,J')\), including itself.
This tests even positions with constant preimage outside \(F\), although those give no term in the lifted family.
Write
\[
        L=\langle A_l(J'):l\in I(p,J')\rangle,\qquad
        H=\langle A_i(J'):i\text{ retained}\rangle\le Z(L).
\]
For \(i\in I_p\) not retained choose \(l\in I(p,J')\) violating the test.
As in [C2034 (11)](Yin_C_A2034_v1.md#decrease-of-the-induction-parameter),
\[
                  I((p,a_i),J')\subset I(p,J)\setminus\{l\}.
\]
Indeed constancy of \(g_{l,j}^{-1}a_i g_{l,j}\) along an infinite subset would give commutation of all corresponding differences with every coordinate of \(a_i\), contradicting the extraction.
Apply (11) inductively to \(D^{(j)}\) at this new row.
Its directions satisfy
\[
          L((p,a_i),J')\le L\le L(p,J)
\]
by projection onto the old coordinate and \(J'\subseteq J\).
The use of \(I(p,J')\) in defining \(L\) is what gives the first inclusion.
Thus every dropped entry \(D^{(j)}_{p,a_i}\) belongs to \(E_L\).
Equal tuples have the same retention test, so this drops whole entries even if positions coincide in the new coordinate.

Consequently
\[
           T^{n_j} B_p
               \in E_L+
                \sum_{i\text{ retained}}
                (g_{i,j}g_{i,j_0}^{-1})\,g_{i,j_0}M_{i,j} B_{q(i,p)} .
\]
Expanding the numerical matrices in ordinary matrix units gives (10) with a fixed finite list and scalar multiples of single labels in \(H\).
It follows that \(B_p\in E_L\subseteq E_{L(p,J)}\), proving (11).
For the one-point action take \(B=I_k\).
We get (2), and hence (3) and (4).

## Current assessment

[Selected decision](#decision-reviewed-support-dichotomy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:18 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential polynomial expansion (2) and bounded support on every power from (1) for every discrete group, and the torsion-free integral consequences (4). |
| argument | [Argument](#argument) | First-order implications (6), the partial sums, character localization and passage back from (10), and the induction for the specified subgroup in (11). |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | The group actions, stability of equalities, lifting of sums into intertwined rows and the strict decrease in (6)–(11) there. These algebraic steps do not use injectivity. |
| dependency | [C2033](Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | Separating powers in a finite splitting field by the Euler derivation and the monomial conclusion, applied to the cyclic vector after a fixed denominator. |
| dependency | [C2029](Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | The result on all positive powers, its two-index argument for inverse supports and the equality of the regular and augmented logarithms. |

### Decision reviewed-support-dichotomy

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:24 |
| status | proved |
| reason | I accept (1)–(4) and the recurrence argument in full after R2002. The support dichotomy needs no restriction on the group or injectivity, and the conclusion on negative logarithms uses all the extra assumptions in (4). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential polynomial expansion (2) and bounded support on every power from (1) for every discrete group, and the torsion-free integral consequences (4). |
| argument | [Argument](#argument) | First-order implications (6), the partial sums, character localization and passage back from (10), and the induction for the specified subgroup in (11). |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | The group actions, stability of equalities, lifting of sums into intertwined rows and the strict decrease in (6)–(11) there. These algebraic steps do not use injectivity. |
| dependency | [C2033](Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | Separating powers in a finite splitting field by the Euler derivation and the monomial conclusion, applied to the cyclic vector after a fixed denominator. |
| dependency | [C2029](Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | The result on all positive powers, its two-index argument for inverse supports and the equality of the regular and augmented logarithms. |
| review | [R2002](../audits/reviews/Yin_R_A2002_v1.md#finding) | Independent check of both lifting implications, specialization at torsion characters, the induction over actions, and the integral consequences. |
