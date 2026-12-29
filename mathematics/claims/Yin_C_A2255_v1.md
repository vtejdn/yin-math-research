---
author: Yin
---

# Excluding scaling for simple fractions on malnormal cyclic subgroups

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For two simple denominators whose generators generate a nonamenable group, scaling off the unit circle is impossible if each cyclic subgroup is malnormal.
This allows complex numerators and requires neither a height function nor a hypothesis on a group ring over a finite field.

The product first reduces to a sum of simple fractions by [C2251](Yin_C_A2251_v1.md#closure-under-solving-a-system-of-cyclic-differences).
The coefficients at the poles then leave just two kinds of recurrences.
They control powers even when the directions of the two denominators are conjugate.
An arithmetic argument uses a different representation for estimating the sizes of coefficients than for proving their integrality after clearing denominators.

## Statement

Let \(G\) be a countable discrete group, \(R=\mathbb C G\), and \(U\) the affiliated algebra for regular left convolution with group trace \(\tau\).
Let \(g,h\) have infinite order and let
\[
                        H=\langle g\rangle,\qquad K=\langle h\rangle
\]
each be malnormal in \(G\).
For \(H\) this means \(H\cap x H x^{-1}=\{1\}\) for every \(x\notin H\), equivalently \(\operatorname{Comm}_G(H)=H\) in this cyclic case.
There is no requirement that the two subgroups be nonconjugate.

Take affiliated units
\[
                P=(1-g)^{-1} b,\qquad Q=(1-h)^{-1}d,\qquad b,d\in R.
\]
Write \(V\) for the complex linear span of \(R\) and all the terms
\[
                  x(1-g)^{-1}y,\qquad x(1-h)^{-1}y,\qquad x,y\in G .
\]
Then the relation
\[
                             P Q=\lambda Q P,\qquad
                             0<|\lambda|\ne1                        \tag{1}
\]
is impossible in any of the following cases.

1. \(P\) or \(Q\) is in \(R\).
2. \(H=K\).
3. \(P Q\in V\).
4. \(\langle g,h\rangle\) is nonamenable.

In particular a remaining possibility under the malnormality hypotheses must have two distinct cyclic subgroups generating an amenable group and a product outside \(V\).
The result does not decide the general determinant questions or cover unrestricted denominators.

## Argument

### Oriented coefficients

Among conjugates of \(H\) and \(K\), two subgroups with nontrivial intersection coincide.
Indeed each is its own commensurator, and commensurate infinite cyclic subgroups lie in each other's commensurator.
Choose one generator on each conjugacy class of subgroups and transport it by conjugation.
This is well defined since each normalizer is the cyclic subgroup itself.
We may suppose \(g,h\) are the chosen generators by changing the numerators using \((1-u^{-1})^{-1}=-u(1-u)^{-1}\).

By [C2253](Yin_C_A2253_v1.md#statement), an element \(W\in V\) has a well-defined bounded function \(F_W\) on \(G\) given by expanding each simple fraction with these chosen orientations.
Explicitly \(x(1-u)^{-1}y\) gives the indicator of \(x u^n y\) for \(n\ge0\), for \(u\) a chosen generator.
Indeed we may move the right label through the fraction by conjugation.
Group-ring terms give their ordinary coefficients.
This linear map is injective and intertwines both left and right translations, since conjugation preserves the orientations.

For any chosen generator \(u\), the function \(F_W\) vanishes sufficiently far in the negative direction on each line \(u^j z\), with the cutoff allowed to depend on \(z\) and \(W\).
In fact the complete lines underlying two such rays either meet in at most one label or coincide with the same orientation.
To see this at a common label, write both lines as left subgroup orbits of that label.
Two common labels give a nontrivial subgroup intersection.
In particular
\[
             (1-u)W=W'\in V
             \quad\Longrightarrow\quad
                    F_W(z)=\sum_{j\ge0}F_{W'}(u^{-j}z)               \tag{2}
\]
for \(W\in V\), by telescoping the finite differences.
All sums in (2) are finite at each label.

### Two recurrences incompatible with scaling

Consider two units \(A,B\), each either in \(R\) or a single left fraction with one of the chosen generators and numerator in \(R\).
Suppose \(A B=\mu B A\) with \(0<|\mu|\ne1\).
We show that neither of the following conditions can hold.

* There is a finite list \(Z_1,\ldots,Z_s\in V\), including \(1\), such that all \(Z_i A\) and \(Z_i B\) are in \(\sum_j R Z_j\).
* For some \(t\in\{0,1\}\), \(x,y\in\mathbb C^\times\),
  \[
                          T=t A B+x A+y B\in R .                    \tag{3}
  \]

Under either condition every word in \(A,B\) of length \(l\) is in \(V\), with an expression of at most \(C^{l+1}\) terms of the indicated group and simple fraction types for a fixed \(C>1\).
For the first condition multiply successively on the right, using fixed group-ring expressions for the transitions from the \(Z_i\).
Each new multiplication costs at most a fixed factor in the number of terms.
This includes the case of two group-ring elements by taking just \(Z_1=1\).

Under (3) the identities
\[
 \begin{split}
       T A^n-\mu^{-n} A^n T &= x(1-\mu^{-n}) A^{n+1},\\
       B^n T-\mu^{-n} T B^n &= y(1-\mu^{-n}) B^{n+1}                 \tag{4}
 \end{split}
\]
give the asserted expressions for pure powers by induction from \(n=1\).
For \(t=1\), \(n,m\ge1\), expand
\[
       T A^{n-1} B^{m-1}
         =\mu^{1-n} A^n B^m+x A^n B^{m-1}
                              + y\mu^{1-n}A^{n-1}B^m .              \tag{5}
\]
This reduces mixed powers to shorter ones.
For \(t=0\) use
\[
         x A^n B^m=T A^{n-1}B^m-y\mu^{1-n}A^{n-1}B^{m+1}.
\]
This reduces the first exponent without increasing total length.
Both procedures take depth at most \(l\) before reaching pure powers, with bounded branching and only fixed finite multipliers apart from scalars.
Reordering any word only changes a scalar.
This proves the term bound, with no bound yet on the scalar factors in the mixed expressions.

### Degrees from successive divisions

Let \(E\subset\mathbb C\) be the field generated over \(\mathbb Q\) by the finitely many scalar data, including the recurrence data, the chosen finite expressions for the \(Z_i\) if used, and \(\mu\).
Every coefficient \(F_W(z)\) of a word of length \(l\) is a sum of products of \(l\) scalar numerator coefficients with integer multiplicities.
Indeed remove the first letter.
For an ordinary group-ring first letter use finite left multiplication.
For a first letter \((1-u)^{-1}b_0\) apply (2) to \(W\) with right side \(b_0\) times the remaining word.
The suffix belongs to \(V\), and induction proves the assertion.
This step uses no estimate on the number of additions.

Use the multiplication matrices from the [arithmetic argument of C2246](Yin_C_A2246_v1.md#counting-coefficients-at-a-fixed-height).
Take \(k=\mathbb Q(\mu)\) for algebraic \(\mu\), and \(k=\mathbb Q\) otherwise.
Choose a transcendence basis \(s\) of \(E/k\), taking \(s_1=\mu\) in the transcendental case.
Represent \(E\) by multiplication matrices \(M\) over \(k(s)\) in a fixed basis.
There is a single nonzero polynomial \(\Delta(s)\) over the integers of \(k\) clearing the entries for all numerator coefficients.
Consequently
\[
                      \Delta^l M(F_W(z))                            \tag{6}
\]
has polynomial entries over the integers of \(k\), of degrees \(O(l)\) uniformly in the word and label.
This conclusion followed from (2) even though (4) involves division by scalars depending on \(n\).

Put \(W=A^n B^n,\ W'=B^n A^n\) and \(l=2n\).
As \(W=\mu^{n^2} W'\) and \(W'\) is a unit, we have a nonzero matrix in (6) for \(W'\) at some label.
If \(\mu\) were transcendental then multiplication by \(s_1^{n^2}\) would contradict the degree bound for \(W\) at that label for large \(n\).
Thus \(\mu\) is algebraic.

### Size estimates from pure powers and sparse sums

For every embedding of the number field \(k\) into \(\mathbb C\), we bound every polynomial coefficient in (6) for the two words \(W,W'\) by
\[
                                \exp(o(n^2)).                        \tag{7}
\]
The bound is uniform in the label.
The degree argument alone would give no such bound on the integer multiplicities.

Fix the embedding and write \(\zeta\) for the image of \(\mu\).
Use a power basis for the finite separable extension \(E/k(s)\).
To recall its existence, a linear combination of a finite generating set separating the finitely many distinct embeddings over \(k(s)\) has degree the extension degree.
Such a combination exists by avoiding finitely many proper linear subspaces over an infinite field.
Choose a closed polydisk with positive radii in the \(s\) variables where the monic minimal polynomial of this generator has defined coefficients and nonzero discriminant.
Also avoid zeros and poles of the scalar denominators needed to represent the fixed finite data, including any inverses in the fixed coefficients of the recurrences, and zeros of \(\Delta\).
We can do this by taking the disk small around a point outside the zeros of finitely many nonzero polynomials.
With no variables use the single specialization.
At every point, evaluation at the distinct roots gives scalar values for all these data.
All fixed values and the required fixed inverses are uniformly bounded there.
This follows from boundedness of the roots of the monic polynomial and the chosen denominator conditions, representing the required inverses too in the power basis.
The Vandermonde change of basis to these evaluations and its inverse are uniformly bounded by compactness and the nonzero discriminant.

For precision, all equalities used for specialization are over the ring generated by these fixed scalar data with the required inverses, and the scalars \((1-\mu^{-j})^{-1}\) for \(j\ge1\) if needed.
Indeed the power basis relations follow by reduction modulo the monic minimal polynomial, so evaluating at each root respects all equalities with these denominators defined.
The varying denominators remain nonzero since \(\zeta\) is not a root of unity.

Each finite expression in \(V\) for a word specializes to the actual affiliated product of the specialized letters.
To verify this without any continuity assertion on affiliated ranks, use the expression for that word and the one for its suffix.
After left multiplication by the first denominator, or by \(1\) in the ordinary case, the equality with the first numerator times the suffix is between elements of \(V\).
It holds coefficientwise for \(F\), hence after evaluation, as each such coefficient of the displayed expressions is a finite sum of scalar entries.
Injectivity of the coefficient map gives equality in \(U\).
The fixed denominators are affiliated units and induction gives the assertion.
Thus the value from (2) also specializes correctly.
No injectivity of the specialized numerators is required.

For either pure power of length \(n\), we can take a representation with at most \(C^{n+1}\) terms and sum of absolute scalar coefficients bounded by \(\exp(o(n^2))\), uniformly over these evaluations.
In the first recurrence this sum grows at most exponentially from the fixed transition bounds.
For (4) it suffices to bound the product of the quantities
\[
                           \frac{1+|\zeta|^{-j}}{|1-\zeta^{-j}|}
                                  \quad(1\le j\le n).
\]
Off the unit circle these are bounded uniformly in \(j\).
When \(|\zeta|=1\), we have
\(\log^-|1-\zeta^j|\le C_0 j\), with \(\log^- r=\max(0,-\log r)\).
Indeed clear a fixed integer denominator for \(\zeta\) and use the nonzero integer norm of the resulting cleared difference, all conjugates being at most exponentially large.
For every fixed \(m\), a sufficiently small arc around one contains at most one power of \(\zeta\) in any \(m\) successive exponents, since their pairwise separations have a positive minimum depending only on \(m\).
Outside that arc the negative logarithm is bounded in terms of \(m\).
Thus the limsup of the sum of these negative logarithms divided by \(n^2\) is at most \(C_0/m\).
Let \(m\) increase to obtain the claim.

The tail of the modulus of any one unscaled term in (1) of [C2253](Yin_C_A2253_v1.md#statement) is at most \(1/t\) above \(t>0\) by Haar measure, including a group element.
For any fixed \(D>0\), the two pure powers thus have norm at most \(\exp(o(n^2))\) outside right projections of trace at most \(e^{-Dn}\).
Indeed cut every unscaled term at \(C^{n+1}e^{Dn}\) and take the join of the discarded projections.
Each product \(W,W'\) has the same norm bound outside a projection of trace at most \(2 e^{-Dn}\).
For this last estimate restrict the second factor to its good subspace and also require that its output avoid the discarded subspace of the first factor, using the rank bound on the map into that discarded subspace.

Both mixed words have expressions with at most \(C^{2n+1}\) terms.
Choose \(D\) sufficiently large that \(2e^{-Dn}\) is less for all large \(n\) than the mass in [C2253 (2)](Yin_C_A2253_v1.md#statement) for that term bound.
We conclude
\[
               \sup_z |F_W(z)|,\quad \sup_z |F_{W'}(z)|
                            \ \le\ \exp(o(n^2))
\]
at all specializations on this disk.
Indeed the cost in (2) is at most exponential in \(n\), and a spectral projection of greater trace than the discarded projection meets the good subspace nontrivially.

Changing back from the root values to multiplication matrices and multiplying by \(\Delta^{2n}\) preserves this bound on the disk.
The degree bound \(O(n)\) allows passage to ordinary polynomial coefficients at a further cost at most exponential in \(n\), by Cauchy estimates at the center followed by binomial expansion in the original coordinates.
This proves (7) for each of the finitely many embeddings.

If \(|\mu|>1\), choose corresponding nonzero polynomial coefficients in (6) for \(W,W'\) with values \(\gamma=\mu^{n^2}\gamma'\).
The integer norm of \(\gamma'\) and (7) imply \(|\gamma'|\ge \exp(-o(n^2))\), contradicting (7) for \(\gamma\).
For \(|\mu|<1\) use the integer norm of \(\gamma\) instead.
This proves both recurrence exclusions.

### How the poles transform

For each of the one or two conjugacy classes take a representative \(J=\langle u\rangle\) with the chosen generator.
The quotient \(V/R\) is the direct sum, over these representatives, of the spaces
\[
                    \mathbb C[G/J]\otimes\mathbb C[J\backslash G] ,
                        \qquad
                   [x(1-u)^{-1}y]=e_{xJ}\otimes e_{Jy}.              \tag{8}
\]
The two factors consist of finite vectors on the indicated cosets.
Left and right multiplication by group elements act on the two respective factors.
We may view the direct sum inside the tensor product of the two direct sums of factors, using only matching classes.

Indeed changing either representative shifts the starting point on the same line by a finite number of steps and thus changes only a group-ring term.
Equal complete lines force equal left directions \(x J x^{-1}\), so they come from the same class and \(xJ\) agrees by malnormality.
Then \(Jy\) agrees as well.
Different lines meet in at most one label.
Consequently no nonzero finite linear combination of distinct ray classes can have finite support under the coefficient map, which proves (8).

For the left action of \(g\) on the first factors, the fixed space of finite vectors is the one-dimensional space on the coset giving the direction \(H\).
In fact a finite orbit would give \(g^m\) in the corresponding conjugate of \(J\) for some \(m>0\), forcing equality of that conjugate with \(H\).
There is only one such coset by the normalizer condition.
The same applies to \(h\) and \(K\).
Write the two basis vectors as \(e_H,e_K\), indexed here by directions.
Since \((1-g)P\) and \((1-h)Q\) are in \(R\), we have
\[
                       [P]=e_H\otimes u_0,\qquad
                       [Q]=e_K\otimes v_0 .                          \tag{9}
\]

### An ordinary member or equal cyclic subgroups

First let \(Q\in R\).
If \(P\in R\) too, the first recurrence exclusion applies.
Otherwise \(u_0\ne0\).
Take the \(e_H\) component of \([P]Q=\lambda Q[P]\).
Only labels of \(Q\) in \(H\) preserve \(e_H\).
Thus for \(\omega=\lambda\sum_{x\in H}Q_x\) we have
\[
                             P(Q-\omega)\in R .                     \tag{10}
\]
The factor \(Q-\omega\) is an affiliated unit.
For \(\omega=0\) this was assumed.
Otherwise the similarity in (1) would take a nonzero eigenspace at \(\omega\) to eigenspaces of the same positive dimension at infinitely many distinct eigenvalues.
For detail, use the right ideals of \(U\) given by the kernel projections of \(Q-z\).
Left multiplication by \(P\) identifies the ideals for \(z\) and \(\lambda^{-1}z\), preserving dimension by polar decomposition on the source projection.
Any finite set of these ideals has direct sum inside \(U\) by polynomial interpolation in \(Q\).
Their dimensions thus sum to at most one, by polar decomposition of the row of inclusions on the direct sum.
This is impossible for arbitrarily many equal positive dimensions.
A zero kernel gives an affiliated inverse by finiteness.
Now the element in (10) and \(Q\) both belong to the group ring and are affiliated units satisfying the same scaling, already excluded.
The argument with \(P\) ordinary uses the reversed pair.

Suppose \(H=K\).
By our orientations \(g=h\), and we may assume both vectors in (9) are nonzero.
Cancelling the common outer denominator in (1) gives \(b Q=\lambda d P\), hence
\[
                     b e_H\otimes v_0=\lambda d e_H\otimes u_0 .
\]
If \(u_0,v_0\) are dependent, a linear combination of \(P,Q\) with both coefficients nonzero belongs to \(R\), contrary to (3) with \(t=0\).
Otherwise \(b e_H=d e_H=0\).
The vanishing sums on each coset \(xH\) give \(b=b'(1-g),\ d=d'(1-g)\) by finite Laurent division.
Conjugation by \(1-g\) makes both operators ordinary, again impossible.

### The product of two simple fractions

Suppose \(H\ne K\) and \(S=P Q\) belongs to \(V\), with \(u_0,v_0\ne0\).
In (8) we have
\[
                (1-g)[S]= b e_K\otimes v_0,\qquad
                (1-h)[S]=\lambda d e_H\otimes u_0 .                \tag{11}
\]
Every linear functional on the second factors killing \(u_0,v_0\) sends \([S]\) to a vector fixed by both \(g,h\), hence to zero by the distinct fixed lines.
Thus only the span of \(u_0,v_0\) is needed in the second factors of \([S]\).

If these vectors are dependent then they are in the same class.
In that class the translates of \(e_H\) span the first factor.
Consequently \(Q,S\in R+R P\), and we can write \(Q=W+c x P\) with \(W\in R,\ c\in\mathbb C^\times\) and a single label \(x\) sending \(e_H\) to \(e_K\).
From \(Q P=\lambda^{-1} S\) we obtain \(P^2\in R+R P\) by left multiplication by \((c x)^{-1}\) after subtracting \(W P\).
The list \(1,P\) now satisfies the first excluded recurrence for \(P,Q\).

If \(u_0,v_0\) are independent, their coefficients in \([S]\) are fixed respectively by \(g,h\) by (11).
Thus
\[
                             S+\alpha P+\beta Q\in R                \tag{12}
\]
for scalars \(\alpha,\beta\).
When both are nonzero apply (3) directly.
When only \(\alpha\) is nonzero use \(P S=\lambda S P\) and the linear combination (12) of \(P,S\).
Here \(S\) is itself a single left fraction with denominator \(1-g\) by (12), and the linear case of (3) permits equal denominators.
When only \(\beta\) is nonzero use \(S Q=\lambda Q S\) and the denominator \(1-h\) in the same way.
When both vanish \(S\in R\) and the pair \(P,S\) contradicts the ordinary member case.
All products used as new members are affiliated units.

Finally, if \(\langle g,h\rangle\) is nonamenable, the actual right sides
\[
                          (1-g) S=b Q,\qquad
                          (1-h) S=\lambda d P
\]
are finite sums of simple cyclic fractions with generators in the chosen family.
Their distinct cyclic subgroups have trivial intersections.
Apply [C2251 (3)](Yin_C_A2251_v1.md#closure-under-solving-a-system-of-cyclic-differences) to this finite list to get \(S\in V\).
This gives the last exclusion.

## Current assessment

[Selected decision](#decision-reviewed-malnormal-scaling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:21 |
| status | open |
| reason | Independent verification is pending for both recurrences and the four exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four exclusions for affiliated units expressed by simple left fractions with malnormal cyclic subgroups. |
| argument | [Argument](#argument) | Expansion, recurrences, arithmetic estimates for complex data, coset tensors, and the reductions to the excluded cases. |
| dependency | [C2253](Yin_C_A2253_v1.md#decision-reviewed-sparse-cyclic-coefficients) | Injective oriented coefficient map and the polynomial loss in estimate (2) for specialized mixed powers. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Spectral gap and closure (3) with the two simple denominators in the final case. |
| support | [C2246](Yin_C_A2246_v1.md#decision-reviewed-series-identities) | Arithmetic method using a common polynomial denominator, multiplication matrices and the number field norm, with the size bound proved here. |

### Decision reviewed-malnormal-scaling

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:25 |
| status | proved |
| reason | The two recurrence tests control term counts and the arithmetic of mixed powers. The pole tensors force one of these tests or an ordinary member in every stated case. Independent review confirms all four exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Four exclusions for affiliated units expressed by simple left fractions with malnormal cyclic subgroups. |
| argument | [Argument](#argument) | Expansion, recurrences, arithmetic estimates for complex data, coset tensors, and the reductions to the excluded cases. |
| dependency | [C2253](Yin_C_A2253_v1.md#decision-reviewed-sparse-cyclic-coefficients) | Injective oriented coefficient map and the polynomial loss in estimate (2) for specialized mixed powers. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Spectral gap and closure (3) with the two simple denominators in the final case. |
| support | [C2246](Yin_C_A2246_v1.md#decision-reviewed-series-identities) | Arithmetic method using a common polynomial denominator, multiplication matrices and the number field norm, with the size bound proved here. |
| review | [R2222](../audits/reviews/Yin_R_A2222_v1.md#finding) | All four cases and both recurrences, including the orientation, arithmetic and specialization arguments and their fixed interfaces. |
