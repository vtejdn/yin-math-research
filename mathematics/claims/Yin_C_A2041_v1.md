---
author: Yin
---

# Lifting kernel projections through selected abelian denominators

For [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#route) and [S49](../strategies/Yin_S_A0049.md#route), a projection with entries in the actual division closure need not come with a class over the group ring.
We give a formal lift for the kernel projections of [C2037](Yin_C_A2037_v1.md#statement) without an injectivity assumption on the localization.
We also prove an additive cancellation theorem for abelian fractions without an order on the ambient group.
It gives such a lift whenever the relative inverse of the matrix is a finite sum of abelian fractions times group elements.

A separate condition on the actual denominators gives descent of projective classes and hence integer rank.
It permits different rank-two subgroups to meet in infinite cyclic groups even when these cyclic groups have large centralizers.
The condition is not established for arbitrary denominators in C2037.
This argument was developed by a delegated researcher for Yin on 27 December 2026 UTC.

## Statement

Let \(G\) be torsion-free and discrete, \(R=\mathbb CG\), \(U=L^0(\mathcal N(G))\), with left convolution, regular trace \(\tau\) at the identity and summed matrix trace \(\mathrm t\).
Use the rank given by the trace of the range projection.
For a finitely generated abelian subgroup \(H\) put \(R_H=\mathbb CH\), \(K_H=\operatorname{Frac} R_H\).
Each nonzero member of \(R_H\) is a unit of \(U\) by torus Fourier transformation and right cosets.
Write
\[
                     V=\sum_H K_H R ,
\]
using finite sums, as in C2037.
Let \(S_{\rm all}\) be the formal universal localization of \(R\) at all these nonzero abelian denominators.
It maps to \(U\) and has an involution extending the group-ring involution by the universal property.
We make no assumption that this map is injective.

1. Every additive relation in \(U\) between finitely many terms \(g_i f_i\), \(f_i\in K_{H_i}\), follows from finite linear operations inside the individual fields, changes of representatives and identifications on the actual coset intersections.
   In particular the relation holds in \(S_{\rm all}\), also for right cosets by taking adjoints.
2. Suppose \(A\) is an \(m\)-by-\(k\) matrix over \(R\) and
   \[
                         C A A^*=A^*,\qquad C\in M_{k,m}(V).          \tag{1}
   \]
   One can take \(C=A^\dagger\) when the inverse between the supports extended by zero has entries in \(V\).
   The orthogonal projection onto \(\ker A\) lifts to a selfadjoint idempotent over \(S_{\rm all}\).
   For the exact polynomial hypotheses of [C2037 (1) and (6)](Yin_C_A2037_v1.md#statement) on \(X=A^*A\), the lift already works in any involutive localization admitting evaluation in \(U\) and inverting the finitely many lowest-degree nonzero coefficients \(h_r\) of [C2037 (8)](Yin_C_A2037_v1.md#the-equation-at-each-step) for a chosen recursion at \(\lambda=0\).
3. For a finite list of subgroups \(H_i\) as above and nonzero nonunit selfadjoint \(p_i\in R_{H_i}\), put \(S=R[p_i^{-1}:i]\), again the formal universal localization.
   The condition (3) below gives surjectivity
   \[
                           K_0(R)\longrightarrow K_0(S).             \tag{2}
   \]
   Thus in the polynomial case \(\operatorname{rk} A\) is an integer if the \(h_r\) are inverted there, for example if each is a unit already or divides some \(p_i\) in \(R_{H_i}\), allowing conjugation of the coefficient into that subgroup ring.
   With the extra condition (4) below the same integer conclusion holds whenever (1) is satisfied in \(U\) with entries of \(C\) in \(\sum_i R_{H_i}[p_i^{-1}]R\).
   The empty denominator list is allowed, using \(R\) itself in that case.

### Conditions on the denominators

For each ordered pair \(i,j\) and \(g\in G\) except \(i=j,\ g\in H_i\), put
\[
 H=H_i,\qquad L=gH_jg^{-1},\qquad E=H\cap L,\qquad
 F=\{h\in H:h^a\in E\text{ for some }a\ge1\}.
\]
Thus \(F\) is the saturation of \(E\) in \(H\), and \(H/F\) is free abelian.
Choose a direct complement \(T\) so \(H=F\times T\).
Write
\[
       p_i=\sum_{t\in T} a_t t,\qquad a_t\in R_F,\qquad
       q=g p_j g^{-1}\in R_L,\qquad
       D=R_F\otimes_{R_E} R_L .
\]
This is a commutative tensor product and does not require \(F,L\) to commute in \(G\).
Require the following ideal equality, with the displayed generators viewed in \(D\),
\[
                   (a_t\otimes 1\ (t\in T),\ 1\otimes q)=D.          \tag{3}
\]
For the additional conclusion on (1), require also for \(i\ne j,\ g=1\) only that
\[
               \text{the nonzero }a_t\text{ have no common
                          nonunit divisor in }R_F .                 \tag{4}
\]
Changing representatives of \(H/F\) multiplies the separate coefficients by Laurent monomial units.
Neither test depends on that choice.
In particular, when \(E\) has rank at most one, the coefficients generate \(R_F\) if \(p_i\) has no factor \(h-\lambda\) with \(1\ne h\in F,\ \lambda\in\mathbb C^\times\).
Indeed \(F\) is trivial or infinite cyclic and every proper nonzero ideal in its Laurent ring in one variable has a common root in \(\mathbb C^\times\).
This gives both tests, with no hypothesis on \(q\).

## Argument

### Additive relations on abelian cosets

### Isolating one summand

Suppose \(\sum_{i=1}^m g_i f_i=0\) in \(U\).
It suffices to work on a countable subgroup containing the subgroups and representatives, by the coset inclusions of [C1934](Yin_C_A1934_v1.md#two-mixed-differences).
Fix \(i\) and let \(H=H_i\).
We adapt the independent differences in that proof, now with infinite cyclic groups.

For each \(j\ne i\) put a separate family of commuting infinite cyclic generators \(u_{j,x}\) on \(x\in G/H_j\).
All families commute with each other.
Take the semidirect product of their restricted direct sum by \(G\) acting by left translation.
In its affiliated algebra set
\[
               T_j Z=u_{j,g_j H_j}\, Z\,u_{j,H_j}^{-1}.
\]
These maps commute.
The element \(u_{j,H_j}\) commutes with \(K_{H_j}\), since it commutes with \(H_j\) and hence with the evaluated denominators and their inverses.
Thus \(T_j(g_j f_j)=g_j f_j\).
Apply \(\prod_{j\ne i}(1-T_j)\) to the relation and multiply on the left by \(g_i^{-1}\).
We obtain
\[
       \prod_{j\ne i}(1-L_j)f_i=0,\qquad
             L_j Z=u_{j,g_i^{-1}g_j H_j}\,Z\,u_{j,H_j}^{-1}.         \tag{5}
\]
Every coefficient now lies over the semidirect product with acting group \(H\) and just the \(H\)-orbits of the indicated sites.
Subgroup inclusion reflects zero, so we use only that smaller group from now on.

Let \(J\) index the \(j\ne i\) for which \(g_i H\cap g_j H_j\ne\varnothing\).
For \(j\in J\) choose \(h_j\in H\) with \(g_i^{-1}g_j H_j=h_jH_j\) and put \(E_j=H\cap H_j\).
For each \(j\in J\) choose independently any circle-valued character \(\chi_j\) of \(H\) trivial on \(E_j\).
Act on the commutative tracial algebra of the product of \(|J|\) Haar circles by
\[
                   \alpha_h(v_j)=\chi_j(h)v_j
\]
on its coordinate unitaries.
This preserves the product trace.
Specialize \(u_{j,hH_j}\) to \(\chi_j(h)v_j\) for \(j\in J\).
The assignment is well defined by triviality on \(E_j\).
For \(j\notin J,\ j\ne i\), the two indicated sites belong to distinct \(H\)-orbits.
On the left orbit in (5) assign the constant \(-1\), on the right orbit the constant \(1\).
All assignments commute and obey the covariance relations.

Equation (5) persists in the tracial crossed product under these assignments.
Indeed write \(f_i=a b^{-1}\), \(a,b\in R_H,\ b\ne0\).
In the expansion of (5) use one pivot \(b\) for each term \(l a b^{-1}r\) with signed lamp monomials \(l,r\).
The block border with pivot the diagonal of these \(b\)'s, remaining row the \(l a\)'s, column the \(r\)'s and last entry zero has rank equal to the pivot size plus the rank of the sum.
This holds in both representations because the acting subgroup has its regular trace in both, so \(b\) remains an affiliated unit.
The rank cannot increase under specialization by [C1905 (4)](Yin_C_A1905_v1.md#cyclic-letters), applied to this group-ring border, the acting group \(H\) and the complete graph of the cyclic sites.
The original sum was zero, proving the assertion.
This argument makes no assertion about specializing arbitrary inverses in the crossed product.

For a character \(\chi\) let \(R_\chi\) act on \(K_H\) by \(h\mapsto\chi(h)h\).
In the new crossed product \(v_j h v_j^{-1}=\chi_j(h)^{-1}h\).
The factors for \(j\notin J\) contribute just \(2\) each.
Since \(K_H\) embeds, we conclude that in this one commutative field
\[
                  \prod_{j\in J}
                    (1-\chi_j(h_j)R_{\chi_j^{-1}})\, f_i=0          \tag{6}
\]
for all the indicated independent choices.

### Passing to actual intersections

Choose a translation-invariant total order just on \(H\), for example a lexicographic order in a basis.
Expand \(f_i\) in the corresponding series field as in [C1419](Yin_C_A1419_v1.md#definition-of-the-expansion-on-each-coset).
The character actions on the field are diagonal on these series, since coefficientwise multiplication by a character respects convolution and inverts the same nonzero polynomials.
If a label \(h\) lies outside \(\bigcup_{j\in J}h_j E_j\), for each \(j\) choose a character of \(H/E_j\) separating \(h_j h^{-1}\) from the identity.
Such characters exist by the cyclic decomposition of finitely generated abelian groups, including the finite cyclic factors.
The coefficient multiplier in (6) at \(h\) is then nonzero.
Thus the series for \(f_i\) is supported on that union, with \(f_i=0\) if \(J\) is empty.

The [compatible linear retractions of C1419](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) can be used entirely inside the ordered group \(H\).
Use \(H\), the \(E_j\), their intersections and the trivial group.
Partition the support among the covering cosets, restricting the series and translating each piece by \(h_j^{-1}\) to \(E_j\).
The retraction to \(K_H\) fixes \(f_i\), is \(K_H\)-linear and restricts to the corresponding retraction on each \(E_j\).
It therefore gives
\[
                         f_i=\sum_{j\in J} h_j f_{ij},
                                  \qquad f_{ij}\in K_{E_j}.          \tag{7}
\]
Each term after left multiplication by \(g_i\) lies on the actual intersection \(g_i h_j E_j\).
Add these terms to their respective \(j\)-summands and remove \(i\).
The relation still holds in \(U\), so induction on the number of summands proves part 1.
All steps use only field identities and group translations, and hence hold in \(S_{\rm all}\).

### Keeping the original list of denominators

Assume (4).
For a relation between terms in \(R_{H_i}[p_i^{-1}]R\), take adjoints, and use left cosets as above.
Collect terms from a given \(H_i\) on identical left cosets.
Thus for each remaining \(g_i f_i\), other cosets for the very same index are disjoint.
For this argument indices of summands may repeat a subgroup index, and \(J\) contains only other subgroup indices.

In (6) use only characters trivial on the saturation \(F_j\) of \(E_j\) in \(H\).
The reduced denominator of \(f_i\) in the Laurent unique factorization domain \(R_H\) divides a power of its assigned \(p_i\).
If it has an irreducible nonunit factor \(d\), the support of \(d\) lies in no single coset of any \(F_j\).
Otherwise a monomial translate of \(d\) in \(R_{F_j}\) would divide every coefficient of \(p_i\) on the complementary lattice, contradicting (4).

Choose the characters so that in the expansion of (6) every term from a nonempty subset of \(J\) has denominator prime to \(d\).
Indeed for a fixed subset and a fixed irreducible denominator factor \(d'\), an association of its translate with \(d\) requires matching the two finite supports up to a group translation.
There is at most one such translation, since a finite nonempty subset of \(H\) has trivial translation stabilizer.
After this matching, the ratio of two coefficients at labels whose quotient is outside \(F_j\), for some \(j\) in the subset, prescribes the value of the product character on their quotient.
For fixed other characters this is a null condition on the torus dual to \(H/F_j\), since that quotient is free abelian and the indicated label is nonidentity.
Fubini and the finite union give the asserted choice.
Now the empty-subset term alone has a pole at \(d\), contradicting (6) by clearing denominators.
Thus each collected fraction is a Laurent polynomial.
Its equality to that polynomial holds already upon inverting \(p_i\), and the residual group-ring identity holds by faithfulness.
Taking adjoints back proves that the linear relation holds in \(S\).

### The formal idempotent

By the linear result, (1) holds over \(S_{\rm all}\) for the same fractions.
Under (4) it holds over \(S\) for the specified smaller list.
Put \(P=I-C A\) in the respective ring.
Then \(P A^*=0\), whence
\[
                        P P^*=P(I-A^* C^*)=P.
\]
Thus \(P=P^*\) and \(P^2=P\) already in the formal ring.
In \(U\) we have \(A P=0\) by adjunction and \(P\) fixes every column killed by \(A\), so its image is exactly the kernel module and it is the required orthogonal projection.

There is a shorter argument for [C2037](Yin_C_A2037_v1.md#statement) which needs no condition (4).
Fix that claim's exact \(M=M(k,b,s)\) and hypotheses (1) at \(X=A^*A\), with \(N=(b+1)d\) as there.
Use the finite recursion for \(\lambda=0\).
The row identities [C2037 (8)](Yin_C_A2037_v1.md#the-equation-at-each-step) hold over the group ring after the coefficient relations there are cleared.
At each nonzero row call invert just \(h_r\), the nonzero coefficient at its lowest degree.
In any ring receiving \(R\) with these inverses, the proof of (9) there still gives, for every requested \(m\ge1\),
\[
                B_p=C_m X^m+E_m,\qquad E_m X^{(a+1)d}=0 .
\]
Indeed its recursion substitutes \(W=B_p X^r\) on the right of
\(W=Z+\sum_{j=1}^{u-r} c_j W X^j\) exactly \(m+r\) times in depth, with \(c_j=-h_r^{-1}h_{r+j}\) on the left.
Each contribution of \(Z\) uses the child formula at \(m+r\), with error killed on the right by \(X^{ad}\).
At a leaf \(Z=0\).
Moving no coefficient past \(W\) or \(X\), this gives \((B_p-C_m X^m)X^{ad+r}=0\) and \(r\le d\).
Thus the induction is purely algebraic even if the localization has a kernel under evaluation in \(U\).

At the root take \(m=N\), write \(B=X^N,\ C=C_N\), and obtain \(C B^2=B\).
In an involutive localization this gives
\[
             C B=C B^2 C^*=B C^*,\qquad (C B)^2=C B^2 C^*=C B .
\]
The two equalities in the first chain use \(B^2 C^*=B\) and \(C B^2=B\), respectively.
The complement \(I-C B\) is therefore a selfadjoint idempotent.
After evaluation \(C B\) is the support of \(B\), since it is the identity on the image of \(B\) and vanishes on its kernel.
As \(B=(A^*A)^N\), this gives the desired kernel projection.
One can always invert the finite list of \(h_r\)'s and their adjoints by inverting products \(h_r^*h_r\) in the corresponding abelian group rings.
Elements commuting in \(R\) still commute with each other's inverses wherever those are defined.
The extra requirement for (2) is to cover the needed inversions by a list satisfying (3).

### Descent on projective classes

Use the perfect left module and nonconnective \(K\)-theory conventions of [C424](Yin_C_A0424_v1.md#a-localization-observation).
We adapt the [induced categories in C656](Yin_C_A0656_v1.md#classes-of-cyclic-subgroups) to the polynomials \(p_i\).
The point of (3) is to check ordinary maps even when directions have infinite intersections.

Let \(\mathcal T\subseteq\operatorname{Perf}(R)\) be the thick subcategory generated by the cones of right multiplication by the \(p_i\) on the free module.
For each index take the full subcategory \(\mathcal C_i\subseteq\operatorname{Perf}(R_{H_i})\) of complexes whose cohomology is annihilated by a power of \(p_i\).
It is thick and has the usual bounded \(t\)-structure.
In fact \(R_{H_i}\) is a Noetherian Laurent polynomial ring, and its modules have projective dimension at most \(\operatorname{rank} H_i\) by the [argument of C656](Yin_C_A0656_v1.md#classes-of-cyclic-subgroups) with one line resolution per basis vector.
More explicitly, tensor the two-term resolutions by the basis differences over \(\mathbb C\), then tensor with the module over \(\mathbb C\) using the diagonal action.
Each term is free by \(h\otimes v\mapsto h\otimes h^{-1}v\), and exactness holds over the field.
Thus finitely generated modules have finite resolutions by finite projectives.
Subquotients preserve annihilation and extensions add exponents.
This proves closure under truncation as well as thickness.

The cone of \(p_i\) generates \(\mathcal C_i\) as a thick category.
Composition triangles give the cones of powers, and the cone of a fixed power acting on any perfect object is obtained from the one on the free module by tensoring with that object.
The latter construction stays in the generated subcategory since perfect objects are built from the free module by finite triangles and retracts.
Every module annihilated by this power is a summand of its cone.
Use the finite truncation filtration for the conclusion.

Consequently induction gives an exact functor
\[
           \bigoplus_i\mathcal C_i\longrightarrow\mathcal T,\qquad
                     (M_i)_i\longmapsto\bigoplus_i R\otimes_{R_{H_i}}M_i
                                                                    \tag{8}
\]
whose image generates under finite colimits and retracts, since it is closed under shifts and contains the generating cones.
Induction is exact by freeness over subgroup rings and preserves perfect objects.

### The maps between induced modules

For \(M\) and \(M'\) in the hearts for \(i,j\), respectively, apply induction adjunction and partition the group basis by double cosets \(H_i g H_j\), as in [C656 (8)](Yin_C_A0656_v1.md#which-double-cosets-can-contribute).
With the notation of (3) the corresponding maps are
\[
                M\longrightarrow R_H\otimes_{R_E} W,\qquad
              W={}^g M'\ \text{restricted to }E ,
\]
where the transported \(R_L\)-module is annihilated by \(q^b\) for some \(b\ge1\).
Indeed the orbit of \(gH_j\) has stabilizer \(E\), and its fiber has precisely this transported action.
The identity double coset for \(i=j\) gives the ordinary maps of \(R_H\)-modules.
We show that every other term vanishes by showing that \(p_i\) acts injectively on its target.

Put \(Z=R_F\otimes_{R_E}W\).
It is a module over \(D\) with \(1\otimes q^b\) acting by zero.
By (3) the coefficients \(a_t\otimes1\) generate the unit ideal modulo \(1\otimes q^b\).
Indeed raise an expression of \(1\) in (3) to the \(b\)-th power and collect the terms not involving the \(a_t\)'s.
Thus no nonzero vector in \(Z\) is killed by all the \(a_t\).
The target identifies with \(Z[T]\), finite Laurent sums on the free abelian complement \(T\) with coefficients in \(Z\).
Suppose a nonzero such sum \(v\) is killed by \(p_i\) and choose one with fewest occupied labels.
Order \(T\) lexicographically.
The top coefficient of \(p_i\) kills the top coefficient of \(v\) by looking at the top possible product label.
Multiplying \(v\) by that coefficient of \(p_i\) gives a shorter sum still killed by \(p_i\), hence zero.
Remove the top term of \(p_i\) and repeat on the same \(v\).
At every step the shorter vector is still killed by the original \(p_i\), by commutativity of the coefficient operations.
Thus all \(a_t\) kill all coefficients of \(v\), a contradiction.
This proves injectivity and excludes the indicated maps since \(M\) is killed by a power of \(p_i\).

Conversely, if (3) fails for one of the tested double cosets, let \(W\) be the quotient of \(D\) by the displayed proper ideal.
This nonzero module is finite over \(R_L\) since \(F/E\) is finite, and it is killed by \(q\).
Thus it gives a target heart object by transporting back to \(H_j\).
In \(Z=R_F\otimes_{R_E}W\) consider
\[
                          z=\sum_{fE\in F/E} f\otimes f^{-1}\overline 1 .
\]
Changing representatives does not change the tensors, and \(z\ne0\) by freeness over \(R_E\).
For \(a\in R_F\) one has \(az=\sum_{fE} f\otimes f^{-1}a\overline 1\) by reindexing first for group elements.
Thus every \(a_t\) kills \(z\), and the constant vector \(z\) in \(Z[T]\) is killed by \(p_i\).
Sending the generator of \(R_H/(p_i)\) to this vector gives a nonzero map in the extra double coset.
Hence (3) is necessary for full faithfulness on this heart, without a claim of necessity for (2).

Under (3) we therefore have full faithfulness on the source heart of (8).
Negative Ext groups between modules vanish, so the mapping spaces considered on this heart are discrete.
The categories are small up to equivalence, stable and idempotent complete by their construction as thick subcategories of perfect categories or finite sums thereof.
Apply [Burklund and Levy, Theorem 1.3, arXiv v1, p. 2](../literature/pdf/BL23--arxiv-v1.pdf#page=2) as in [C656](Yin_C_A0656_v1.md#the-first-negative-group).
The delegated researcher checked the theorem statement and the generation convention on p. 8 and used the theorem as an established input, without rechecking its proof.
The bounded source, generation and full faithfulness on the heart give \(K_{-1}(\mathcal T)=0\).
The [cokernel injection of C424 (2)](Yin_C_A0424_v1.md#a-localization-observation) gives (2).
Neither stable flatness nor injectivity of \(S\rightarrow U\) was used.

### Enlarging the inducing subgroups

For (2) alone one can also use intermediate groups \(H_i\le B_i\le G\) for which \(p_i\) is central in \(\mathbb C B_i\) and this ring is left Noetherian of finite left global dimension.
In place of (3) take the following test for each \(i,j,g\) except \(i=j,\ g\in B_i\).
Put \(H=H_i,\ L=gB_jg^{-1},\ E=H\cap L\) and form \(F,T,a_t\) as before.
Require that the \(a_t\) generate the unit ideal of \(R_F\) itself for every such choice.

Indeed take the categories and induction in (8) from the \(B_i\).
The ring assumptions give finite resolutions by finite projectives for finitely generated modules.
Centrality gives an endomorphism \(p_i^n\) of the identity functor on perfect complexes for each exponent \(n\).
Taking its cone is an exact functor, so cones on all perfect objects are generated by the one on the free module.
This gives the same generation and bounded heart argument as before.
The extra double coset target is now induced to \(B_i\) from \(B_i\cap L\).
On restriction to \(H_i\) it splits by \(H_i\)-orbits in \(B_i/(B_i\cap L)\).
For the orbit of \(b\in B_i\) the stabilizer is \(H_i\cap b L b^{-1}\), precisely \(E\) at \(b g\), still among the required tests.
On this summand the Laurent argument proves injectivity since the \(a_t\) generate \(R_F\), whatever the module on the orbit fiber.
The identity double coset for the same index gives exactly the original maps over \(\mathbb C B_i\) before restriction.
Hence the same argument gives (2).

### The integer trace

The image dimension defines an additive map on \(K_0(U)\) by the trace of the supporting projection, using polar decomposition for invariance under module isomorphism.
For the left-module convention, taking the adjoint of a row identifies the image of right multiplication by an idempotent with the image of its adjoint on columns, exchanging left and right module structures.
For a group-ring idempotent the latter has dimension equal to its summed trace, by the two products with the orthogonal range projection.
For torsion-free \(G\) this is an integer by [Ope26g, Corollary 1.2(i)](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001), with the [support-proof review](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).
This uses the actual result for algebraic matrix idempotents, applied to the adjoint idempotent, and then additivity on differences.
Thus (2) implies integer evaluated dimension for every projective class over \(S\).
In particular the lifted selfadjoint idempotent gives \(\mathrm t(\pi_{\ker A})\in\mathbb Z\), and \(\operatorname{rk} A=k-\mathrm t(\pi_{\ker A})\) is integral as well.

### Scope of the condition

For instance let \(G=\langle z\rangle\times(\langle x\rangle*L)\) with both cyclic groups infinite and \(L\) any nontrivial torsion-free group.
Use just \(H=\langle z,x\rangle\) with
\[
          p=(1+z+x)(1+z^{-1}+x^{-1}).
\]
Every \(g\notin H\) has \(H\cap g H g^{-1}=\langle z\rangle\) by the free product normal form.
In the \(x\)-direction the coefficients include \(1+z\) and \(1+(1+z)(1+z^{-1})\), which generate the unit ideal.
Thus (2) and the matrix test apply although the centralizer of the intersection is all of \(G\).
The polynomial \(1+z+x\) is irreducible since its quotient ring is \(\mathbb C[z^{\pm1},(1+z)^{-1}]\) by substitution for \(x\).
It cannot divide any nonzero binomial \(z^a x^b-\lambda\), since \(z^a(-1-z)^b\) is constant only for \(a=b=0\), by its orders at \(0,-1\).
Thus inverting cyclic denominators inside \(R_H\) alone does not invert this \(p\).

For a single nonunit denominator on \(H=\langle z\rangle\) in the same example every outside conjugator gives \(F=H\).
The two generators in (3) would then be the same nonunit up to the identifications, and (3) fails.
Failure of this sufficient condition gives no fractional-rank example.
For arbitrary torsion-free groups and arbitrary abelian denominators, the formal lift above still leaves open whether its class has integral evaluated trace.

## Current assessment

[Selected decision](#decision-reviewed-abelian-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:54 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive relations, formal projection lifts including the finite test of C2037, surjectivity (2) under (3) and the additional assertion under (4). |
| argument | [Argument](#argument) | All arguments, including the converse for full faithfulness on the heart, enlargement of the inducing groups, integral trace and the scope examples. |
| dependency | [C1934](Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Coset inclusions for affiliated elements and the construction of independent differences. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Rank comparison (4) for a matrix in a graph product of cyclic groups with the acting group under a covariant specialization. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Ordered series and compatible retractions for a finite collection of subgroups inside one free abelian group. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | The finite recursion (8) and the row formula (9) at zero, with the formal version justified here. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | The cokernel injection into the first negative group for a universal localization. |
| dependency | [C656](Yin_C_A0656_v1.md#decision-reviewed-formal-localizations) | Adaptation of the induced categories, double cosets and the application of the theorem on the first negative group. |
| dependency | [BL23 Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group under a bounded source, generation and full faithfulness on the heart. |
| dependency | [Ope26g U001](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) for the trace of an algebraic matrix idempotent on a torsion-free group. |
| dependency | [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Scope of the support theorem proof check for the trace comparison. |
| support | [BL23 p. 8](../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Generation by finite colimits and retracts. |

### Decision reviewed-abelian-denominators

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:01 |
| status | proved |
| reason | I accept the proof after independent review. The linear lift works on all torsion-free groups. The ideal condition is necessary for the indicated full faithfulness, while only sufficiency is asserted for descent. R2008 also identifies the local annihilator argument as the module form of McCoy's theorem. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive relations, formal projection lifts including the finite test of C2037, surjectivity (2) under (3) and the additional assertion under (4). |
| argument | [Argument](#argument) | All arguments, including the converse for full faithfulness on the heart, enlargement of the inducing groups, integral trace and the scope examples. |
| dependency | [C1934](Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Coset inclusions for affiliated elements and the construction of independent differences. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Rank comparison (4) for a matrix in a graph product of cyclic groups with the acting group under a covariant specialization. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Ordered series and compatible retractions for a finite collection of subgroups inside one free abelian group. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | The finite recursion (8) and the row formula (9) at zero, with the formal version justified here. |
| dependency | [C424](Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | The cokernel injection into the first negative group for a universal localization. |
| dependency | [C656](Yin_C_A0656_v1.md#decision-reviewed-formal-localizations) | Adaptation of the induced categories, double cosets and the application of the theorem on the first negative group. |
| dependency | [BL23 Theorem 1.3](../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group under a bounded source, generation and full faithfulness on the heart. |
| dependency | [Ope26g U001](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) for the trace of an algebraic matrix idempotent on a torsion-free group. |
| dependency | [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | Scope of the support theorem proof check for the trace comparison. |
| support | [BL23 p. 8](../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Generation by finite colimits and retracts. |
| review | [R2008](../audits/reviews/Yin_R_A2008_v1.md#finding) | Full independent verification, including both denominator conditions, the categorical inputs at their stated scopes and the arithmetic conclusion. |
