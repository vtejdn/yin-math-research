---
author: Yin
---

# Descent to abelian subgroups from unitary representations with prescribed characters

A delegated researcher for Yin developed this argument on 14 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [S13](../strategies/Yin_S_A0013.md#route).
We extend the [finite rotation argument of C548](Yin_C_A0548_v1.md#statement) in two ways.
For a free abelian subgroup a Baire argument on integer characters reduces the problem to finitely many coordinates.
For an arbitrary torsion-free abelian subgroup we instead use two free copies to control the atoms of a conditional distribution, then change coordinates on the graph of a function before estimating commutators.

## Statement

Let \(A\le G\) be a torsion-free abelian subgroup of a discrete group.
Use the left regular representation, group von Neumann algebra \(M_G\) with canonical trace \(\tau_G\), affiliated algebra \(U_G=L^0(M_G)\), and \(D_G,R_G,E_G\) the [actual division, regular and rank closures of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) starting from \(\mathbb CG\).
Use the trace summed on matrix diagonals.
Rank is the trace of the range projection and \(E_G\) is the closure of \(R_G\) for the distance given by rank of a difference.

Write \(X=\widehat A\) for the compact group of unitary characters, with pointwise convergence and Haar probability measure.
For a finite nonempty \(F\subset G\), set
\[
 c_F(\rho)=\inf_{\pi,\xi}\max_{g\in F}\|\pi(g)\xi-\xi\|^2,\qquad
       \|\xi\|=1,\quad \pi(a)\xi=\rho(a)\xi\quad(a\in A),           \tag{1}
\]
over complex unitary representations, allowing infinity for an empty infimum.
The action on the one vector is prescribed simultaneously on \(A\).
For a homomorphism \(\chi:A\to\mathbb Z\) and \(t\in\mathbb T\) write \(\chi_t(a)=t^{\chi(a)}\).
Call \(\chi\) primitive if it is onto.
Put \(e_F^\chi(\theta)=c_F(\chi_{\exp(2\pi i\theta)})\).

Suppose at least one of the following holds.

1. For every finite \(F\) as in (1),
   \[
                              \lim_{\rho\to1} c_F(\rho)=0 .         \tag{2}
   \]
2. The subgroup \(A\) is free abelian of any rank and for every primitive \(\chi\) there is a sequence of positive integers \(q_n\to\infty\), allowed to depend on \(\chi\), such that for every finite \(F\)
   \[
       \frac{q_n e_F^\chi(1/q_n)+q_{n+1}e_F^\chi(1/q_{n+1})}
                      {\gcd(q_n,q_{n+1})}\longrightarrow0 .         \tag{3}
   \]
   For **finite rank** it suffices to have (3) for a family of primitive \(\chi\) separating the elements of \(A\).

In (3) either of the [two alternative angle tests of C548](Yin_C_A0548_v1.md#statement) with \(e_F^\chi\) also suffices.
If \(A\) is central in \(G\), a sufficient condition for (2) is that normalized positive definite functions on \(G\) tending pointwise to one can be chosen with restrictions in \(\ell^2(A)\).
A net suffices.

Then there is [equality of filtrations in the rank closures](Yin_C_A0417_v1.md#conclusions) for \(A\le G\).
In particular, writing \(\mathbb E_A\) for the entrywise trace-preserving subgroup expectation and \(s\) for support of a positive operator,
\[
 \begin{split}
           E_G\cap U_A=R_G\cap U_A=D_G\cap U_A&=\operatorname{Frac}(\mathbb CA),\\
            s(\mathbb E_A P)&\text{ is over }\operatorname{Frac}(\mathbb CA)
                                  \quad(P\text{ a matrix projection over }E_G),\\
            E_G\otimes_{\operatorname{Frac}(\mathbb CA)}U_A
                   &\longrightarrow U_G\quad\text{is injective by multiplication}.
 \end{split}                                                       \tag{4}
\]
The graph consequence of [C417, part 2](Yin_C_A0417_v1.md#conclusions) on the original closures applies at such incidences, since \(R_A\) is rank closed.
Thus on any connected graph with injective edge maps and with these hypotheses at all incidences, equality of the division and regular closures at all vertices implies it for the fundamental group.
The results make no assumption on torsion in \(G\), denominators, soficity or determinants.
We do not claim (2) merely from failure of relative property (T) at each individual element.

## Argument

### Intersections and countable groups

Use \(M_A=L^\infty(X)\) and \(U_A=L^0(X)\) in the group Fourier representation.
Nonzero members of \(\mathbb CA\) are nonzero almost everywhere, by restricting their supports to finitely generated free abelian subgroups and applying the zero-set assertion for Laurent polynomials there.
Thus \(\operatorname{Frac}(\mathbb CA)=D_A=R_A=E_A\) since distinct field elements are at rank distance one.
The same reasoning appears in the [abelian case of C454](Yin_C_A0454_v1.md#statement).

It suffices to prove the assertion about \(E_G\cap U_A\).
Indeed the hypotheses on displacements pass to the countable amalgam of copies over \(A\) by using the homomorphism identifying each copy with \(G\).
The [criterion by copies of C417](Yin_C_A0417_v1.md#conclusions) then gives equality of filtrations and the other conclusions.
Throughout this proof any further group mapping to \(G\) by a homomorphism equal to the identity on the chosen \(A\) inherits the same tests.

We can reduce the intersection assertion to countable pairs.
Each \(f\in E_G\cap U_A\) belongs to the rank closure on a countable subgroup using the labels of a sequence of finite regular expressions, by [C417, operations and limits](Yin_C_A0417_v1.md#operations-and-limits).
It is a function on some countable subgroup \(A'\le A\) in the sense \(f\in U_{A'}\).
Indeed take the countable Fourier support of \(f/(1+|f|)\) and generate \(A'\) by it.
Enlarge the countable ambient subgroup to contain \(A'\).
In the free abelian case we can take \(A'\) generated by a countable subset of a basis, or all of \(A\) in finite rank.
Primitive characters to \(\mathbb Z\) on this summand extend by zero on the complement, so the directional tests pass by restriction of representations.

Under condition (2) the map \(X\to\widehat{A'}\) is an open surjection.
A circle-valued character extends over an additional generator by taking a prescribed root if a positive power first lies in the preceding subgroup, or choosing any value when no power does.
Maximal extension gives surjectivity.
The compact to Hausdorff surjection is a quotient map and the saturation of an open set is a union of translates.
This proves openness and hence passage of (2) to the smaller pair.
These observations also justify the Haar marginals in the Fourier representation.
We now work with countable pairs.

### The circle directions

First assume the separating primitive characters of (3) are available, without requiring finite rank for this step.
Fix one \(\chi\), put \(N=\ker\chi\) and choose \(u\in A\) with \(\chi(u)=1\).
Thus \(A=N\times\langle u\rangle\).

We explain the displacement estimate of [C548, (6)–(8)](Yin_C_A0548_v1.md#displacement-under-powers) with the full constraint on \(A\).
If \(\chi\) extends to a real additive character of \(G\), its exponentials give \(e_F^\chi(\theta)=O_F(\theta^2)\) and one may use the powers of two.
Otherwise some \(a\in A\cap[G,G]\) has \(\chi(a)\ne0\).
Indeed if \(\chi\) vanishes on this intersection it descends to the image of \(A\) in the abelianization, and extends after rationalization by a linear functional with real values.
For an admissible pair write \(v(g)=\Im\langle\pi(g)\xi,\xi\rangle\) with the inner product linear in the first variable.
The product estimate in C548 along a fixed expression for \(a\) as a product of commutators gives on a fixed finite set \(F_0\)
\[
       |\sin(2\pi\theta\chi(a))|=|v(a)|
                  \le C\max_{g\in F_0}\|\pi(g)\xi-\xi\|^2 .
\]
Thus \(|\theta|\) satisfies the same upper bound up to a constant for \(\theta\) close to zero.

To correct the imaginary part on \(F\), now use the restrictions of real characters of \(G\) **vanishing on \(A\)**.
As in C548 the defining linear equations are finitely many integer relations, this time in the rationalization of \(G_{\rm ab}/\operatorname{im}(A)\).
After taking suitable multiples each relation word is the product of a fixed member of \(A\) and finitely many commutators.
Its additive sum on \(v\) is therefore bounded by a constant times \(|\theta|+\max_{g\in F'}\|\pi(g)\xi-\xi\|^2\) by the same product estimate.
Here \(F'\) includes \(F,F_0\), the finitely many members of \(A\) in these expressions and the commutator letters.
Using the preceding bound for \(|\theta|\), finite-dimensional linear correction and twisting by the negative exponential of the resulting character preserve all the eigenvalues on \(A\).
This gives, for small \(|\theta|\),
\[
 \tfrac12 e_F^\chi(\theta)
       \le \inf_{\pi,\xi}\max_{g\in F}|1-\langle\pi(g)\xi,\xi\rangle|
       \le C_F e_{F'}^\chi(\theta) .                               \tag{5}
\]
The middle term uses the same eigenvector constraints.
It is subadditive and lower semicontinuous by tensor products and limits of positive definite coefficients as in C548, since every prescribed equality on \(A\) passes to a pointwise limit.
Thus the [other angle tests of C548](Yin_C_A0548_v1.md#other-angle-tests) give (3) on the powers of two.
In all cases, with \(b_n=\gcd(q_n,q_{n+1})\) and \(Q=q_n\) or \(q_{n+1}\), we have
\[
           e_F^\chi(m/Q)\longrightarrow0
                    \qquad(1\le m=O(Q/b_n)).                       \tag{6}
\]
Use the powers of two in the extendible case.
Otherwise apply subadditivity \(m\) times at \(1/Q\), then (5) there and (3).

For the eigenphase \(m/Q\) the [semicircle model and rank estimate of C548](Yin_C_A0548_v1.md#graphs-and-a-semicircle) apply with \(u\) as the shift, with the additional feature that the event unitary \(W\) commutes with \(M_N\).
In fact the vector is fixed by \(N\).
Thus the model simply adds an independent parameter in \(\widehat N\) with Haar law.
To verify the trace, a monomial \(a W^j\), \(a\in A\), has zero trace unless \(a=1\) and \(j=0\), both in the model and in the crossed product.
The rotation relations therefore give all joint moments, justifying the calculation on this algebra.

For a projection in \(E_G\cap U_A\), apply the [consecutive-residue argument of C548](Yin_C_A0548_v1.md#the-field-on-the-cyclic-subgroup) at \(m=1\).
Write \(s(y)\) for the measure of the section of its event in the \(u\)-coordinate at \(y\in\widehat N\).
The fraction of selected Fourier points among the \(Q\) roots converges in \(L^2\) to \(s(y)\), by keeping the frequencies divisible by \(Q\) in that coordinate.
The meet with the semicircle has limiting trace \(\int(s(y)-1/2)_+\,dy\) by the same Vandermonde calculation.
The commutator rank tends to zero, so that trace is also \(\int s(y)/2\,dy\).
Consequently \(s(y)\) is zero or one almost everywhere.
The projection lies in \(M_N\).
Using all the separating directions, its Fourier support is in the intersection of their kernels, which is trivial.
Thus \(E_G\cap U_A\) is a field by relative inversion.
This applies also to the groups with a homomorphism to \(G\) fixing \(A\).

### Directional rationality

For \(f\in E_G\cap U_A\) the [rational equation argument of C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) works over \(A_Q=N\times\langle u^Q\rangle\) for each integer \(Q\ge2\).
Here are the substitutions.
In the countable amalgam \(G'\) of copies of \(G\) over \(A_Q\), use \(A\) in the first copy and the homomorphism identifying all copies.
The two intersections of \(E_{G'}\) with \(U_A,U_{A_Q}\) are fields, the latter by inclusion and relative inversion.
The powers \(1,u,\ldots,u^{Q-1}\) form a basis over \(U_{A_Q}\) by interpolation with \(y\in\widehat N\) fixed.
The join of copies of the right support of \((1,u,\ldots,u^{Q-1},f)\) gives the support of its expected projection over \(A_Q\).
The complementary projection has rank one in each fiber almost everywhere.
Normalize its last column by the last diagonal entry, which is positive almost everywhere by independence of the first \(Q\) powers.
The first \(Q\) entries now give the basis coefficients of \(-f\) over the smaller field.
Thus the same linear dependence, cancellation and monic normalization as in C548 give
\[
           f=\alpha_Q(u)/\beta_Q(u),\qquad
           \max(\deg \alpha_Q,\deg \beta_Q)=d_Q\le\lfloor Q/2\rfloor .
\]
The two polynomials have coefficients in \(U_{A_Q}\), are coprime of this maximum degree almost everywhere and \(\beta_Q\) is monic with \(\beta_Q(u)\) invertible.

In the semicircle model the [dimension loss of C548, (12)](Yin_C_A0548_v1.md#the-loss-of-dimension-on-each-interval) is still \(m d_Q/Q\) when \(d_Q\ge1\) and \(1\le m\le Q/(2d_Q)\).
Indeed the graph relation splits on the \(m\) intervals for almost every choice of the additional \(y\), with the same degree there.
Taking \(m=\lfloor Q/(2d_Q)\rfloor\) on any subsequence with \(d_Q\ge c b_n\), \(c>0\), contradicts (6) by the rank bound on the fixed graph projection.
Hence \(d_{q_n}+d_{q_{n+1}}<b_n\) eventually.
As in [C548, the comparison of periods](Yin_C_A0548_v1.md#passing-between-periods), cross multiplication of the two quotients gives a polynomial of degree less than \(b_n\) over \(U_{A_{b_n}}\) vanishing at \(u\), using \(A_1=A\).
It vanishes identically.
The reduced monic pairs coincide, and their coefficients belong to \(U_N\) since the intersection of the subgroups \(A_{q_n}\) over any tail is \(N\).
For this last step take Fourier support after the bounded injective transform \(v\mapsto v/(1+|v|)\).

In particular for almost every \(x\in X\) the function
\[
                           t\longmapsto f(x\chi_t)                  \tag{7}
\]
is almost everywhere rational in \(t\), with a degree bound depending on \(f,\chi\).
For \(A\) free of finite rank \(r>0\), take \(r\) linearly independent directions from the separating family.
They exist since the family spans the rational dual.
The map \(\Phi:\mathbb T^r\to X\) multiplying the \(r\) corresponding circle maps has a nonsingular integer matrix in bases.
It is onto with finite kernel, by taking a real linear inverse on the covering spaces.
It pushes Haar measure to Haar measure.
The function \(f\circ\Phi\) is separately rational almost everywhere by (7) and Fubini, hence jointly rational by [C419, the second scalar fact](Yin_C_A0419_v1.md#random-rows-and-rational-functions).
This quotient is invariant under the finite kernel.
Multiply its numerator and denominator by the product of the other translates of the denominator under that kernel.
The new denominator is invariant, so the new numerator is invariant almost everywhere and therefore as a Laurent polynomial.
Each monomial occurring descends to \(X\).
Indeed if \(M\) is the integer matrix on the real covering spaces, triviality of a frequency \(j\) on \(M^{-1}\mathbb Z^r/\mathbb Z^r\) says \(M^{-\mathsf T}j\in\mathbb Z^r\).
Thus \(f\in\operatorname{Frac}(\mathbb CA)\).
The trivial subgroup gives the scalar field immediately.

### Free abelian groups of infinite rank

In the countable infinite rank case fix a basis and identify the space of integer characters with the countable product of copies of discrete \(\mathbb Z\).
Every nonzero member is a positive integer multiple of a primitive one, so (7) holds also for it by substitution of a power.
For an integer \(d\ge0\), let \(S_d\) consist of those \(\chi\) for which (7) has a numerator and denominator of degrees at most \(d\) almost everywhere in \(x\).
Here the quotient may depend on \(x\).
These sets cover the character space.

Each \(S_d\) is closed.
For a character \(\chi\) take the Gram matrix in \(t\) of the \(2(d+1)\) functions
\[
        \frac{t^i}{1+|f(x\chi_t)|},
      \qquad \frac{t^i f(x\chi_t)}{1+|f(x\chi_t)|},
                            \qquad 0\le i\le d .
\]
Singularity is equivalent to the required rational representation since a nonzero relation must involve the second list.
When \(\chi_j\to\chi\) coordinatewise the bounded functions in this test converge in \(L^2(X\times\mathbb T)\).
For a bounded function of \(x\) pulled back by \((x,t)\mapsto x\chi_t\), approximate it in \(L^2(X)\) by a finite Fourier sum.
The pullbacks are isometries on \(L^2\) by translation invariance and agree eventually on that sum.
The Gram entries thus converge in \(L^1(X)\), and so do the determinants by boundedness.
Vanishing almost everywhere persists in the limit.

Some \(S_d\) contains a cylinder fixing finitely many basis values.
Otherwise one could choose successively nested nonempty cylinders avoiding the successive closed sets and fixing the first \(j\) coordinates by step \(j\), obtaining a point outside the union.
Write this cylinder as \(\chi_0+V\), where \(V\) consists of characters zero on those finitely many basis elements.

Write \(P_f(x)\) for the orthogonal projection onto the line through \((1,f(x))^{\mathsf T}\).
The analogous graphs of rational functions in one variable of degree at most \(d\) belong to a compact family in \(L^2(\mathbb T,M_2(\mathbb C))\).
Indeed take all pairs \((B,C)\) of polynomials of degree at most \(d\) whose combined coefficient vector has norm one, and take the projection onto the column \((B,C)^{\mathsf T}\).
Even if one polynomial is identically zero the common zero set is finite.
Convergence of coefficient vectors gives convergence of the projections almost everywhere and in \(L^2\) by boundedness.
Translations on the circle therefore act continuously at the identity uniformly on this family, by a finite net and their isometry.

For \(\psi\in V\) take the characters \(\chi_0+j\psi\) and the circle elements \(t_j=e^{i\alpha/j}\) for fixed real \(\alpha\).
Translate (7) on its graph by \(t_j\), integrate its squared matrix norm difference in \(t,x\), and use translation invariance in \(x\).
The uniform continuity just proved gives
\[
       \|P_f(\,\cdot\,(\chi_0+j\psi)_{t_j})-P_f\|_{L^2(X)}
                                             \longrightarrow0 .
\]
The translating elements converge in \(X\) to \(\psi_{e^{i\alpha}}\).
Translations are strongly continuous in \(L^2(X)\) by finite Fourier approximation.
Thus \(P_f\) is invariant under rotations of each coordinate outside the finite list.
Its Fourier support is contained in the subgroup generated by that list.
Recover \(f\) by dividing the lower left entry by the upper left entry, positive almost everywhere.
Now \(f\) belongs to the affiliated algebra of this finitely generated subgroup, and the coordinate directions there are available by extending by zero on the remaining basis.
The finite rank conclusion finishes the free abelian case.

### An arbitrary torsion-free abelian subgroup

Now assume (2).
For every finitely generated \(K\le A\), restriction of characters preserves (2) as proved above.
Such \(K\) is free abelian of finite rank, so the powers of two give (3) in every primitive direction on \(K\).
Hence there is equality of filtrations for \(K\le G\) by the finite rank case and its application to copies.
We first show that \(E_G\cap U_A\) is a field.
For a projection \(p\) in this intersection and \(a\in A\setminus\{1\}\), put \(K=\langle a\rangle\).
Given a projection \(e\in M_K\) of trace \(t\in(0,1)\), the largest value of
\[
                        \tau_G(V\wedge e)-t\tau_G(V)
\]
over projections \(V\) of \(E_G\) equals that over \(E_K\), by [C417, equality of value functions](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).
The latter value is zero since \(E_K\) is a field.
Apply this to \(p\) for \(e\) and for \(1-e\).
Since \(p\) commutes with \(e\), both inequalities are equalities, so \(\tau_G(pe)=\tau_G(p)\tau_K(e)\).
This kills the coefficient at \(a\), and varying \(a\) shows \(p=0\) or \(1\).
Relative inversion gives the field assertion.
Again it holds in all the further groups mapping to \(G\) by the identity on \(A\).

Fix \(f\in E_G\cap U_A\) and let \(P=P_f\) be its graph projection, over \(E_G\) by the left support operation on the column \((1,f)^{\mathsf T}\).
For a finitely generated \(K\le A\) write
\[
                         Y=\{\rho\in X:\rho|_K=1\}.
\]
Functions on \(X\) invariant under \(Y\) are precisely functions over \(K\), by Fourier support for bounded functions, then the bounded injective transform in general.
Indeed the characters of \(A/K\) separate elements by extension from cyclic subgroups.
The conditional distribution of \(f\) at \(x\) over \(K\) is the distribution of \(f(x\rho)\) for Haar probability on \(Y\).
Averaging over \(Y\) gives the conditional expectation by translation invariance.
We claim that
\[
      f\notin U_K\quad\Longrightarrow\quad
      \text{almost every such distribution has no atom of mass greater than }1/2.
                                                                    \tag{8}
\]

To prove it take \(B=G_1*_K G_2\) and the copies \(P_1,P_2\).
By [C7, (4) and its maximization](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) on the rows \(I-P_i\),
\[
 \operatorname{tr}(P_1\wedge P_2)
        =\max_{Q\text{ over }M_K}
               \big(2\operatorname{tr}(P\wedge Q)-\operatorname{tr}Q\big),
                                                                    \tag{9}
\]
over projections of size two.
Indeed each restricted row has rank \(\operatorname{tr}Q-\operatorname{tr}(P\wedge Q)\).
The maximum is attained by \(Q=s(\mathbb E_K(P_1\wedge P_2))\).
As in the [join of copies of C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), this maximizing projection lies over \(E_{B'}\cap U_K\) for the countable amalgam \(B'\) of copies of \(B\) over \(K\).
The inclusion of the first \(G\) into the first \(B\) and the homomorphism \(B'\to G\) identifying all copies preserve the chosen \(A\).
Thus the entries of this \(Q\), of \(P\) and of \(P\wedge Q\) belong to the single field \(E_{B'}\cap U_A\).
For a matrix projection over a subfield of \(U_A\) its trace is an integer, since its diagonal sum is the dimension over the field by choosing bases of image and kernel.
If the maximum is positive, necessarily \(\operatorname{tr}(P\wedge Q)=\operatorname{tr}Q=1\) since \(P\) has trace one.
This gives \(P=Q\) by faithfulness, hence \(f\in U_K\).

If an atom of mass greater than \(1/2\) occurs on a set of positive measure, the maximum in (9) is positive.
Indeed choose on that set the graph line of the atom, and choose zero elsewhere.
For measurability take separately the lower medians of the two real coordinates of \(f\) under the conditional law, using distribution functions at rational arguments.
They give the coordinates of the atom whenever it exists.
The conditional probability of agreement with this measurable candidate identifies the set where that probability exceeds \(1/2\).
These choices are invariant under \(Y\), so the projection is over \(M_K\).
Its intersection with \(P\) has conditional trace greater than \(1/2\) on this set by pointwise comparison of lines.
The resulting objective is positive, proving (8).

### Spreading the conditional distributions

Suppose \(f\notin U_K\).
We will change the graph using coefficients over \(U_K\).
For almost every conditional law \(\mu_x\) in (8) choose the smallest dyadic radius \(r=2^j\), \(j\in\mathbb Z\), for which an open disk with center \(b\in\mathbb Q+i\mathbb Q\) has mass greater than \(3/4\).
Take the first such center in a fixed enumeration.
The choices exist.
Large disks about zero suffice, and if radii tended to zero with such masses, the centers would stay bounded by comparison with a fixed large disk of mass greater than \(1/2\).
A subsequential limit of the centers would be an atom of mass at least \(3/4\), contradicting (8).
The countable tests give \(Y\)-invariant measurable \(r,b\), using arbitrary choices on the null exceptional set.
Every open disk of radius \(r/2\) has mass at most \(3/4\), also for arbitrary centers by approximation and Fatou's lemma.

Put
\[
                     g=(f-b)/r,\qquad Q=P_g .
\]
For two independent samples \(z,z'\) of a conditional law of \(g\), the event \(|z|<1,\ |z-z'|\ge1/2\) has probability at least \(3/16\) by the two disk bounds.
If \(P_z,P_{z'}\) denote the two graph lines, then on this event the squared Hilbert–Schmidt distance is
\[
       \|P_z-P_{z'}\|_{\rm HS}^2
             =\frac{2|z-z'|^2}{(1+|z|^2)(1+|z'|^2)}
             \ge \frac1{13} .
\]
Indeed for \(t=|z-z'|\) the lower bound \(t^2/(1+(1+t)^2)\) is increasing and \(t\ge1/2\).
Integrating gives
\[
       \int_Y\int_X\|Q(x\rho)-Q(x)\|_{\rm HS}^2\,dx\,d\rho
                                       \ge\frac{3}{208}.           \tag{10}
\]
The two samples here have the independent conditional law, since one can first translate \(x\) by a further independent Haar element of \(Y\) and use invariance in \(x\).

### A uniform bound from the character test

We choose \(K\) so that (10) is impossible.
In any Gaussian action arising from an admissible pair in (1), write \(W\) for the phase of the complex Gaussian variable of \(\xi\), and \(D=1_{\{\Re W>0\}}\) in the tracial crossed product as above.
The projection \(P\) is fixed in advance.
There are a finite \(F\) and an \(\epsilon>0\) such that
\[
                   \max_{s\in F}\|\pi(s)\xi-\xi\|<\epsilon
              \quad\Longrightarrow\quad
                   \operatorname{rk}[D,P]<10^{-4}.                \tag{11}
\]
Indeed approximate \(P\) in rank by one finite regular expression to error less than \(10^{-5}\), adding less than \(2\cdot10^{-5}\) to the commutator bound.
Take all its group letters in \(F\).
The [Gaussian half-plane estimate of C544](Yin_C_A0544_v1.md#an-event-with-a-small-boundary) and the [rank bounds of C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) make the remaining cost at most a fixed finite multiple of the displacement.

By (2) choose finitely many elements of \(A\) so that every character trivial on them has \(c_F(\rho)<\epsilon^2\).
Take the subgroup \(K\) generated by these elements.
For every \(\rho\in Y\) there is therefore an admissible pair satisfying (11).
If \(f\notin U_K\), use \(r,b,g,Q\) from the preceding step.
For each such pair \(D\) commutes with \(M_K\) since \(aWa^{-1}=\rho(a)W\) on \(A\).
Thus \(D\) also commutes in the affiliated algebra with the invertible matrix
\[
                    T=\begin{pmatrix}1&0\\-b/r&1/r\end{pmatrix}.
\]
The left support of \(TP\) is \(Q\) by the pointwise graph formula.
Consequently
\[
          \operatorname{rk}[D,Q]\le4\operatorname{rk}[D,TP]
                    \le4\operatorname{rk}[D,P]<4\cdot10^{-4}.      \tag{12}
\]
The factor four follows from \(Q=(TP)(TP)^\dagger\) and the factor three for a relative inverse.
No bound on \(T\) or its inverse is needed.

Write \(\widehat Q(a)\) for the matrix Fourier coefficients.
The two off-diagonal blocks of the commutator relative to \(D\) are contractions with orthogonal initial and final spaces, so its squared \(L^2\) norm is at most its rank.
Moreover
\[
 \begin{split}
 \int_X\|Q(x\rho)-Q(x)\|_{\rm HS}^2\,dx
   &=\sum_{a\in A}\|\widehat Q(a)\|_{\rm HS}^2|\rho(a)-1|^2\\
   &\le2\pi\sum_{a\in A}\|\widehat Q(a)\|_{\rm HS}^2
                                \frac{|\arg \rho(a)|}{\pi}\\
   &=2\pi\|[D,Q]\|_2^2 .
 \end{split}
\]
Take the principal argument.
For the inequality use \(|e^{iu}-1|^2\le2|u|\).
For the final equality, the term of the crossed-product commutator at \(a\) uses the difference of the two semicircle indicators with angular displacement \(\arg\rho(a)\).
Their disagreement probability is \(|\arg\rho(a)|/\pi\).
The formula follows by orthogonality of group terms, extending from finite sums by \(L^2\) continuity as in C540.
Thus the integral in (10) is at most \(8\pi\cdot10^{-4}<3/208\), a contradiction.
This uses the same bound at every \(\rho\in Y\) without selecting representations measurably.
We conclude \(f\in U_K\).
The finite rank conclusion for \(K\le G\) gives \(f\in\operatorname{Frac}(\mathbb CK)\), proving the intersection assertion under (2).

### The sufficient condition for a central subgroup

We verify (2) from the stated positive definite functions for arbitrary cardinalities.
Fix a finite \(F\) and a tolerance \(\epsilon>0\).
Choose one normalized positive definite function so close to one on \(F\) that in its unitary realization \(\pi,\xi\)
\[
                     \sum_{g\in F}\|(\pi(g)-I)\xi\|^2<\epsilon^2 .
\]
The realization is given by the inner product construction in [C548](Yin_C_A0548_v1.md#displacement-under-powers), also for uncountable index sets.

The spectral probability \(\mu\) on \(X\) for the action of \(A\) at \(\xi\) is absolutely continuous with respect to Haar measure.
Indeed its Fourier coefficients are square summable, so their Fourier series gives a density in \(L^2(X)\), agreeing with the spectral measure by testing trigonometric polynomials.
Equivalently the squared norm of any finite linear combination of the \(\pi(a)\xi\) is the integral of the squared modulus of its trigonometric polynomial against this density.
This shows positivity and identifies the cyclic space of \(A\) at \(\xi\) with \(L^2(X,\mu)\), with \(A\) acting by multiplication by characters and \(\xi\) corresponding to the constant one.

Compress the positive operator
\[
                        \sum_{g\in F}(\pi(g)-I)^*(\pi(g)-I)
\]
to this cyclic space.
The compression commutes with the action of \(A\) by centrality.
Hence it is multiplication by a bounded nonnegative function \(v\).
Indeed it commutes with the multiplication algebra generated by the characters, and its values on bounded functions are their products with the image of the constant one.
Now \(\int v\,d\mu<\epsilon^2\), so \(C=\{v<2\epsilon^2\}\) has positive \(\mu\)-measure.
The closed support \(S\) of the measure restricted to \(C\) has positive Haar measure, by regularity and absolute continuity.

For each \(\rho\in S\) and each open neighborhood \(U\) of \(\rho\), take the normalized indicator of \(C\cap U\) in this cyclic space.
Each displacement on \(F\) has square at most \(2\epsilon^2\), by the compression formula.
As neighborhoods shrink the unit vector coefficients at each \(a\in A\) converge to \(\rho(a)\).
Take a pointwise cluster point of the coefficients on \(G\), using compactness of the product of closed unit disks.
This gives a normalized positive definite function and its realizing vector transforms by \(\rho\) on \(A\), by equality in Cauchy–Schwarz.
Thus \(c_F(\rho)\le2\epsilon^2\) for every \(\rho\in S\).

The product \(SS^{-1}\) contains an open neighborhood of one because the inner product of \(1_S\) with its translate is continuous and positive at one.
Tensoring the two representations, conjugating the second, gives \(c_F(\rho)\le8\epsilon^2\) on this neighborhood by the triangle inequality for the two displacements.
As \(\epsilon\) was arbitrary this proves (2).

The proof under (2) uses uniform control for all characters trivial on one finite list.
In the free abelian case the separate tests (3) avoid that uniformity.
The resulting equality of filtrations follows from the countable reductions and the criterion by copies in [C417, (2)](Yin_C_A0417_v1.md#conclusions).
For comparison, [C419](Yin_C_A0419_v1.md#families-of-representations) uses a family of representations indexed by the entire circle and a bound on matrices of divided differences.

## Current assessment

[Selected decision](#decision-reviewed-abelian-characters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:59 |
| status | open |
| reason | The directional argument, infinite rank reduction, conditional graph comparison and central sufficient condition await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, both angle alternatives, the central sufficient condition, all cardinalities, equality of filtrations, (4) and the graph consequence. |
| argument | [Argument](#argument) | Whole argument including (5)–(12), simultaneous eigenvectors, the Baire argument, both reductions to finitely many coordinates and the positive definite functions. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Test by copies, equality consequences and the graph theorem on the original closures. |
| dependency | [C417 operations](Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, subgroup inclusions and support operations. |
| dependency | [C417 values](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Equality of the value functions for the scalar cuts on each cyclic subgroup under (2). |
| dependency | [C548 displacement](Yin_C_A0548_v1.md#displacement-under-powers) | Approximate additive characters, finite corrections, limits of positive definite coefficients and both alternative angle tests with the simultaneous constraints in (5). |
| dependency | [C548 rotations](Yin_C_A0548_v1.md#graphs-and-a-semicircle) | Rotation model and field test in the direction of a primitive character with a fixed complementary coordinate. |
| dependency | [C548 rational equation](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Basis coefficients, rational equations, separated intervals and comparison over the common divisor subgroup in the proof of (7). |
| dependency | [C419](Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Second scalar fact on separate rationality in finite rank, applied after passing to a finite covering torus. |
| dependency | [C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) there and its maximizing projection on the rows given by two complementary graph projections in (9). |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | The join of copies over the subgroup of the selected coordinates, with the field assertions obtained here. |
| dependency | [C544](Yin_C_A0544_v1.md#an-event-with-a-small-boundary) | Gaussian vector process, phase and half-plane estimate in (11). |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Rank bounds on commutators and the crossed-product Fourier formula in (11)–(12) and afterwards. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Comparison with abelian descent for sofic ambient groups and the identification of the regular closure on the subgroup. |

### Decision reviewed-abelian-characters

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:19 |
| status | proved |
| reason | The finite rotation result gives rationality in one direction. Conditional atoms and the transformed graphs reduce the continuous character test to finite rank. The separate Baire argument covers all free abelian ranks with the prescribed directional hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, both angle alternatives, the central sufficient condition, all cardinalities, equality of filtrations, (4) and the graph consequence. |
| argument | [Argument](#argument) | Whole argument including (5)–(12), simultaneous eigenvectors, the Baire argument, both reductions to finitely many coordinates and the positive definite functions. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Test by copies, equality consequences and the graph theorem on the original closures. |
| dependency | [C417 operations](Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, subgroup inclusions and support operations. |
| dependency | [C417 values](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Equality of the value functions for the scalar cuts on each cyclic subgroup under (2). |
| dependency | [C548 displacement](Yin_C_A0548_v1.md#displacement-under-powers) | Approximate additive characters, finite corrections, limits of positive definite coefficients and both alternative angle tests with the simultaneous constraints in (5). |
| dependency | [C548 rotations](Yin_C_A0548_v1.md#graphs-and-a-semicircle) | Rotation model and field test in the direction of a primitive character with a fixed complementary coordinate. |
| dependency | [C548 rational equation](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Basis coefficients, rational equations, separated intervals and comparison over the common divisor subgroup in the proof of (7). |
| dependency | [C419](Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Second scalar fact on separate rationality in finite rank, applied after passing to a finite covering torus. |
| dependency | [C7](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) there and its maximizing projection on the rows given by two complementary graph projections in (9). |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | The join of copies over the subgroup of the selected coordinates, with the field assertions obtained here. |
| dependency | [C544](Yin_C_A0544_v1.md#an-event-with-a-small-boundary) | Gaussian vector process, phase and half-plane estimate in (11). |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Rank bounds on commutators and the crossed-product Fourier formula in (11)–(12) and afterwards. |
| support | [C454](Yin_C_A0454_v1.md#statement) | Comparison with abelian descent for sofic ambient groups and the identification of the regular closure on the subgroup. |
| review | [Independent finding R495](../audits/reviews/Yin_R_A0495_v1.md#finding) | All stated criteria, graph consequences, arbitrary cardinalities, both reductions and the central sufficient condition. |
| support | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=382) | Draft of 23 February 2007, Theorem C.4.10 and Exercises C.6.7 and C.6.11 for the cyclic representation, zero extension and the difference set. |
| support | [BHV08 on the dual](../literature/pdf/BHV08--draft-2007.pdf#page=403) | Theorems D.1.2–3 and D.3.1(i), Exercises D.5.3–5 for Haar expansion, spectral measures and dual quotients. |
| support | [BHK18](../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Theorem 1.1 and formulation (N) for the closed cover argument. |
| support | [Tao09](../literature/pdf/Tao09/fourier-transform-20090406.html#planch) | Notes 2, Theorems 21 and 57 on Haar Fourier analysis and positive type. |
| support | [Tao09a](../literature/pdf/Tao09a/compactness-20090209.html#tych) | Notes 10, Theorem 10 for compactness of the product used for the coefficient limit. |
