---
author: Yin
---

# A single central element killed by every positive-characteristic rank and every determinant-bounded image

On 16 December 2026 UTC I combined [the central quotient test in S48](../strategies/Yin_S_A0048.md#the-central-quotients) with [the finite presentation argument in S47](../strategies/Yin_S_A0047.md#question-and-criterion).
The prime and the ratio of the two matrix sizes can vary while the same central element remains in the equations.
For this purpose the two HNN extensions must preserve that element.
A single extra commutation relation at each step suffices.
Stable finiteness is proved on the quotient by that element first.

## Statement

There is a finitely presented diffuse group \(P\), with an infinite cyclic central subgroup \(Z=\langle z\rangle\), having the following properties.
Put \(P_l=P/\langle z^l\rangle\) for \(l\ge1\) and \(D_0=P_1\).
The letter \(z\) will also denote its images.

1. \(P,D_0\) are torsion-free diffuse groups in the [class \(\mathcal C\) of C747](Yin_C_A0747_v1.md#statement).
   For every field \(F\) all finite powers of \(P\) and of \(D_0\) have stably finite group algebras which are domains with only trivial units.
   Both groups have the low-degree \(K\)-group conclusions of [C750](Yin_C_A0750_v1.md#statement) for all subgroups of their powers after inverting the positive characteristic.
2. For every prime \(p\) and every \(\epsilon>0\) there is a factorization over \(\mathbb F_p[P]\)
   \[
                   (1-z)I_n=UV,\qquad
                   U\in M_{n,m},\quad V\in M_{m,n},\quad
                             0<m<\epsilon n .                       \tag{1}
   \]
   For any field \(F\) of characteristic \(p>0\), every Sylvester matrix rank on \(F[P]\) factors through \(F[D_0]\).
   More generally, for \(j\ge1\) all ranks on \(F[P^j]\) or on \(F[P_l^j]\) are exactly the pullbacks of the ranks on \(F[D_0^j]\).
   For **any** \(\lambda\in F^\times\setminus\{1\}\), the twisted algebra \(F[P]/(z-\lambda)\) is a domain with only scalar multiples of the images of group elements as units, while its identity matrices admit factorizations with arbitrarily small ratios as in (1).
3. For every \(l\ge1\), every commutative unital ring \(R\) and all \(j\ge1\), \(R[P_l^j]\) is directly finite.
   Its idempotents lie in the group ring of the central kernel \(C_l^j\).
   The integer \(\ell(P_l)\) of [A0005](../tasks/Yin_T_A0005_v1.md#original-question) is \(l\).
   Over **each** field \(F\) of characteristic \(p>0\) and for **each** \(j\ge1\),
   \[
           F[P_l^j]\text{ is stably finite}
                      \quad\Longleftrightarrow\quad
                       l\text{ is a power of }p,                    \tag{2}
   \]
   including \(l=1\).
   Thus \(P_6\) gives one finitely presented group for which all powers pass the scalar test over all commutative rings and all powers fail the matrix test over every field of positive characteristic.
   The same examples with \(l\) a prime separate that one positive characteristic from all the others.
4. Every homomorphism \(P\to U\) with [\(D(U)\)](../tasks/Yin_T_A0008_v2.md#original-question) kills \(z\).
   In particular neither \(P\) nor any \(P_l\) for \(l>1\) satisfies \(D\).
   Any hyperlinear group admitting a homomorphism from \(P\) with nonidentity image of \(z\) would answer [A0007](../tasks/Yin_T_A0007_v4.md#upgraded-question) negatively.
   For each \(p\) and each \(l\) not a power of \(p\), \(P_l\) fails the inverse requirement of \(\mathrm{EF}_p\).
   On \(P\) there are injective integral matrices with logarithm divided by matrix size arbitrarily negative.
   Each of those logarithms is finite.
5. For a field \(F\) of positive characteristic \(p\), the map
   \[
       K_0(F[C_l^j])\otimes\mathbb Z[1/p]
                   \ \longrightarrow\
       K_0(F[P_l^j])\otimes\mathbb Z[1/p]                            \tag{3}
   \]
   is an isomorphism for every \(l,j\ge1\), and all negative groups on the right vanish after this localization.
   If \(\lambda\in F^\times\) has finite order greater than one, the domain \(T=F[P]/(z-\lambda)\) satisfies
   \[
      K_0(T)\otimes\mathbb Z[1/p]=\mathbb Z[1/p]\,[T],\qquad
      K_i(T)\otimes\mathbb Z[1/p]=0\quad(i<0),                       \tag{4}
   \]
   with \([T]\) a free generator.
   Every integral multiple of \([T]\), including its negative, is represented by a finitely generated projective **before** localization.

The logarithms use the canonical trace summed on matrix diagonals for left convolution and omit zero.
Powers here are ordinary finite direct products.
Coefficients of group rings commute with group elements.
Use the [Sylvester rank conventions of C662](Yin_C_A0662_v1.md#statement).
The isomorphism of groups in (3) makes no assertion of equality of positive cones.

## The common center before embedding

For each prime \(p\) choose a sequence of the [groups of C756](Yin_C_A0756_v1.md#statement), using the exponents in [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) from the least allowed exponent onwards.
Use an index \(i\) for these pairs of prime and exponent, and write \(H_i,z_i,Q_i\) for the corresponding central extension, generator and bottom group.
The sequence is recursive.
Indeed the field operations, incidences, omissions, paths and relators, including the relation with the central letter, all require only finite calculations for each index.

Take the restricted product of all \(H_i\) and divide by the subgroup of the restricted product of their given central cyclic subgroups consisting of all tuples with sum of exponents zero.
Write \(L\) for this quotient.
Each \(H_i\) embeds, since the subgroup killed intersects each individual factor trivially.
The \(z_i\) all map to a common element \(z\) of infinite order.
The kernel of \(L\to\bigoplus_i Q_i\) is exactly \(\langle z\rangle\).
A recursive presentation is obtained by adjoining the cross commutations and the relations identifying the \(z_i\).
In particular \(z\) is given by a specified generator.

The group \(L/\langle z\rangle\) is diffuse and in \(\mathcal C\) by the hyperbolic, product and directed union conclusions of [C747](Yin_C_A0747_v1.md#extension-examples) and the [fiber argument for diffuseness](Yin_C_A0740_v1.md#the-extension-and-its-action).
Every field group ring of every power of that quotient is stably finite.
For a finite product of the \(Q_i\) including repetitions, start with the field and use each preceding group ring as the stably finite coefficient ring for the next group by [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces).
For a restricted product, the supports of a proposed inverse pair involve only finitely many coordinates.
This argument works for each power.

## Keeping the center through both HNN extensions

Use the following step on a group \(G\) with a given central element \(z\) of infinite order.
Write \(\overline G=G/\langle z\rangle\).
Let \(D_*\) have a finite subnormal series of free quotients, \(A\le D_*\), and \(\theta:A\to G\) be a homomorphism.
Use the presentation
\[
 V_Z=\langle D_*\times G,s\mid
        s^{-1}a s=a\theta(a)\ (a\in A),\quad s^{-1}zs=z\rangle .
                                                                    \tag{5}
\]
This is an HNN extension with edge group \(A\times\mathbb Z\), via
\[
              (a,t)\longmapsto(a,z^t),\qquad
              (a,t)\longmapsto(a,\theta(a)z^t).
\]
Centrality makes the second map a homomorphism and projection to \(D_*\) followed by the order of \(z\) proves injectivity for both.
Thus the base group embeds by the same [normal form theorem used in C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel).
The element \(z\) remains central.
Its quotient gives **exactly** the original HNN construction over \(\overline G\) and the composite \(\bar\theta:A\to\overline G\), by imposing \(z=1\) in (5).

Suppose that \(\overline G\) is diffuse, is in \(\mathcal C\) and has stable finiteness on every power over every field.
The quotient \(V_Z/\langle z\rangle\) has a free product of conjugates of \(\overline G\) as kernel of its projection to a group with a finite series of free quotients by [C746 (4)–(5)](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel).
It is therefore diffuse and in \(\mathcal C\), by the same closure properties.
For each field of positive characteristic the negative \(K\)-groups of every power of \(\overline G\) vanish rationally by [C747 (ii)](Yin_C_A0747_v1.md#free-products-and-field-coefficients).
Apply [C748, positive characteristic](Yin_C_A0748_v1.md#statement) to the **ordinary** HNN extension on \(\overline G\) with \(\bar\theta\).
The required series hypothesis on the quotient killing \(\overline G\) was just checked.
Thus all powers of \(V_Z/\langle z\rangle\) have stably finite group rings in that characteristic.
Characteristic zero holds for every group by [the field and polar calculation in C755](Yin_C_A0755_v1.md#simultaneous-tests).

Apply (5) twice, using [both choices of \(D_*,A,\theta\) from C746](Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation).
For the first application use \(G=L\).
The original relations express every listed generator of \(L\), including \(z\), as a word in the three generators of the first overgroup.
Adding the single central commutation gives a recursive presentation on those three generators, retaining that word for \(z\).
For the second application use this new group \(G\) and the specified word for \(z\).
The finite presentation of the ordinary second HNN extension from C746 still presents it before the extra relation.
Adding the one relation in (5) therefore presents \(P\) finitely.
No effective recognition of the center is required.

This proves that \(P\) contains \(L\) with \(z\) central and that \(D_0=P/\langle z\rangle\) has all three properties of the quotient in the induction.
In particular \(P\) itself is diffuse and in \(\mathcal C\) by extension with the infinite cyclic kernel.
Stable finiteness of the field group rings of \(P^j\) follows from that of \(D_0^j\) by the [separated powers of the augmentation ideal for the free abelian kernel](Yin_C_A0753_v1.md#stable-finiteness-of-both-groups).
Part 1 now follows by [C747 (ii)](Yin_C_A0747_v1.md#free-products-and-field-coefficients) and [the two extrema of a support product](Yin_C_A0743_v1.md#the-base-matrix).
All these conclusions are for this one finite presentation.

## All the modular ranks vanish on the central difference

Use the equations [C756 (1)](Yin_C_A0756_v1.md#statement) for each embedded \(H_i\).
Over the prime field take matrices of multiplication by the coefficients in the finite extension, multiplying both widths by its degree.
Their ratio is unchanged and tends to zero as the exponents tend to infinity at the given prime.
This proves (1).

Let \(\rho\) be any Sylvester matrix rank as in part 2.
On restricting to a single factor and applying (1), we obtain
\[
                       n\rho(1-z)\le m
\]
for every one of these ratios, also after taking a central quotient.
Consequently \(\rho(1-z)=0\) in each factor.
The kernel ideal for the map to \(F[D_0^j]\) is generated by these differences.
This follows by summing on cosets, since \(1-z^h\) is a multiple of \(1-z\) for any integer \(h\).
Products through a rank zero matrix have rank zero and subadditivity follows by factoring a sum through a block diagonal.
Thus a matrix with entries in the kernel ideal has rank zero by adding the individual positions.
Adding such a matrix to any lift does not change the rank by subadditivity in both directions.
This proves descent, and conversely pullback along a unital map gives a rank.
The twisted algebra in part 2 has the stated scalar properties by [the argument for a diffuse quotient in C756](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup).
Every nontrivial scalar specialization makes \(1-z\) a unit, giving the factorization of the identity.

The kernel over \(D_0\) in \(P_l\) has order \(l\) and contains all torsion since \(D_0\) is torsion-free.
This gives the assertion about \(\ell(P_l)\).
The proof in C756 for commutative coefficients works for \(C_l^j\) in \(P_l^j\).
In characteristic \(p\) a kernel of \(p\)-power order gives the same nilpotent ideal as in [C756](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic), and the quotient passes the matrix test.
If \(l\) has a prime divisor different from \(p\), use any factor \(H_i\) for that characteristic.
The map \(H_i/\langle z_i^l\rangle\to P_l\) is injective since \(H_i\) embeds and contains all of \(\langle z\rangle\).
It supplies the matrix failure by C756.
The [integral inverse test there](Yin_C_A0756_v1.md#integral-tests-in-the-finite-cyclic-quotients) also passes to \(P_l\), by decomposition of left convolution over cosets.
This proves (2) and the evaluation assertion.

For a homomorphism \(\varphi:P\to U\) with \(D(U)\), use the first rank at the prime five from [C752](Yin_C_A0752_v1.md#statement).
It exists by [C663](Yin_C_A0663_v1.md#statement) and cannot vanish on a nonzero combination of two distinct group elements.
Its pullback under the homomorphism of group algebras vanishes on \(1-z\), so \(\varphi(z)=1\).
This needs no assertion about direct-product permanence of \(D\).
It applies in particular to the identity and central quotient maps if the target were to satisfy \(D\).
For \(P\) itself, the matrices [C756 (3)](Yin_C_A0756_v1.md#statement) have logarithm divided by size
\[
                       -\frac{n_i-m_i}{n_i+m_i}\log p ,
\]
where \(n_i\ge32m_i\) before restriction of coefficients.
Their ratios of logarithm to size tend to minus infinity along primes tending to infinity.
The matrices are injective by that proof and each has a finite logarithm.
This varies their size and coefficients and therefore settles neither lower-bound question of [A0006](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).

## The projective class groups

We give details for cyclic orders divisible by the characteristic.
Write \(l=p^b d\), \(p\nmid d\).
In \(S=F[C_l^j]\) the projection to \(F[C_d^j]\) has nilpotent kernel by the central generator calculation, and a section from the prime-to-\(p\) direct factor.
The latter ring is a finite product of fields.
Indeed one may adjoin the successive roots subject to \(X^d-1\), which remains square-free over every intervening field by differentiation.
The Chinese remainder decomposition gives the assertion one variable at a time.

For a ring with a split quotient by a nilpotent ideal the map on \(K_0\) is an isomorphism.
Surjectivity follows by the section.
For injectivity represent each projective by a matrix idempotent \(E\).
If \(E_0\) is the lift by the section of its reduction, the matrix
\[
                   B=E E_0+(I-E)(I-E_0)
\]
is the identity modulo a nilpotent matrix ideal, hence invertible, and \(BE_0=EB\).
Thus the class already comes from the section, proving the inverse identity.
The same reasoning applies after adjoining any finite number of central Laurent variables.
By the [natural split inclusions (5) of C747](Yin_C_A0747_v1.md#the-two-polynomial-kernels), the map on negative groups is injective too.
For a finite product of fields these groups are zero by [the field vanishing used there](Yin_C_A0747_v1.md#free-products-and-field-coefficients).
For clarity, projectives over a finite product split by the coordinate idempotents, giving the direct sum calculation for \(K_0\) also with Laurent variables.
Hence the coordinate projections are jointly injective in negative degrees by the natural split injections just used.
In particular \(K_{<0}(S)=0\).

Apply [C747 (i)](Yin_C_A0747_v1.md#statement) to the extension with kernel \(C_l^j\), group \(P_l^j\), quotient \(D_0^j\in\mathcal C\), and coefficient ring \(F\).
Conjugation on the kernel is trivial, so the coinvariants in (2) there give exactly (3) and all the asserted negative vanishing.
If \(\lambda\) has finite order \(l>1\) then \(p\nmid l\), since a field of characteristic \(p\) has no nonidentity \(p\)-th root of one.
For \(j=1\) the central factor corresponding to \(X-\lambda\) in \(F[C_l]\) is the field \(F\).
Its idempotent \(e\) projects \(F[P_l]\) onto \(T\), by the basis over the central group ring and the relation \(z=\lambda\).
The inclusion in (3) splits on both rings by \(e,1-e\).
On \(K_0\) the restriction to \(e\) is the map sending the field class to \([T]\), and the negative vanishing passes to that summand.
Indeed the inclusion of the projective category of this factor by zero on the complement has the projection back as a retraction.
Use the nonconnective description by the idempotent completion of free modules in [Lück and Steimle, Theorem 1.3(ii)](../literature/pdf/LS16--arxiv-v2.pdf#page=5), so these additive functors induce a retraction on negative groups as well.
This proves (4).

Finally, the factorization of \(I_n\) through \(m<n\) columns in \(T\) exhibits \(T^n\) as a direct summand of \(T^m\) as a right module.
Its complement has class \(-(n-m)[T]\).
By taking direct sums of copies of this complement and adding free modules, every integer multiple of \([T]\) is represented by a projective.
Thus knowing even the full localized abelian group and a generator does not give the positivity required for a rank.

## Scope of the assembly and embedding inputs

I use the previously checked normal form and the two finite presentation steps of C746.
The only new edge maps are the injective maps in (5).
The stability result of C748 is applied after quotienting by the center specified in the construction, where its graph of a homomorphism has exactly the required form.
The \(K\)-theory inputs are the [relative theorem and field case in C747](Yin_C_A0747_v1.md#statement), including the natural untwisted Laurent summand there.
I checked the functoriality on additive categories and the equivalence on idempotent completion in Lück and Steimle, arXiv v2, pp. 1–2 and 5, at statement level.
No assembly assertion about a central quotient obtained by an arbitrary change of kernel is assumed.
In particular these \(K\)-groups of rings in positive characteristic give no identification of \(K_0\) of the complex regular closure.
The argument gives no decision on hyperlinearity of \(P\) or any particular \(P_l\), or on whether \(\mathrm{EF}^\infty(P)\) holds.

## Current assessment

[Selected decision](#decision-reviewed-universal-center)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T06:31 |
| status | open |
| reason | Check both central HNN extensions, the exact pullbacks of ranks over all fields of positive characteristic and the distinction between the localized class group and its positive cone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five parts, all fields, all powers and orders, projective classes, image obstruction and the remaining scope. |
| argument | [Common generator](#the-common-center-before-embedding) | Central quotient of the restricted product, embeddings, presentation and mixed tests. |
| argument | [Two HNN steps](#keeping-the-center-through-both-hnn-extensions) | Central edge maps, finite presentation, stable finiteness via the quotient and membership in the assembly class. |
| argument | [Ranks and images](#all-the-modular-ranks-vanish-on-the-central-difference) | Ratios at every prime, all ranks, twisted domains, cyclic quotients, the first rank at five and the finite negative logarithms. |
| argument | [Projectives](#the-projective-class-groups) | Nilpotent reduction, Laurent injections, cyclic character summand and actual positive classes. |
| dependency | [C756](Yin_C_A0756_v1.md#statement) | Cyclic extension and the matrix and scalar conclusions for each prime and each geometry. |
| dependency | [C756 order](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The recursive presentation, full group and stable finiteness for arbitrary stably finite coefficients. |
| dependency | [C756 scalar](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | General central subgroup with diffuse quotient. |
| dependency | [C756 matrices](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | Both tests for prime power and other orders. |
| dependency | [C756 logarithms](Yin_C_A0756_v1.md#integral-tests-in-the-finite-cyclic-quotients) | Inverse requirement on a finite cyclic quotient. |
| dependency | [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Effective sequence of decreasing ratios. |
| dependency | [C755 fields](Yin_C_A0755_v1.md#simultaneous-tests) | All groups in characteristic zero. |
| dependency | [C746 extension](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Embedding of the base, free product kernel of the ordinary construction and free series of the residual group. |
| dependency | [C746 presentation](Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | The two HNN choices, generator substitutions, finite presentation of the second ordinary HNN extension. |
| dependency | [C748](Yin_C_A0748_v1.md#statement) | Stable finiteness on every power of the ordinary HNN group, given rational negative vanishing and the free series. |
| dependency | [C747](Yin_C_A0747_v1.md#statement) | Relative calculation and field groups, closure properties. |
| dependency | [C747 examples](Yin_C_A0747_v1.md#extension-examples) | Hyperbolic groups and free products. |
| dependency | [C747 field case](Yin_C_A0747_v1.md#free-products-and-field-coefficients) | Vanishing in negative degrees and localized degrees zero and one. |
| dependency | [C747 Laurent maps](Yin_C_A0747_v1.md#the-two-polynomial-kernels) | Natural split inclusions (5) for negative groups. |
| dependency | [LS16](../literature/pdf/LS16--arxiv-v2.pdf#page=5) | Additive functors and Theorem 1.3(ii) on the negative groups of a direct factor. |
| dependency | [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) | Diffuse extensions. |
| dependency | [C743](Yin_C_A0743_v1.md#the-base-matrix) | Two extrema and units. |
| dependency | [C753](Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Separation for an infinite cyclic kernel and its powers. |
| dependency | [C662](Yin_C_A0662_v1.md#statement) | The rank axioms and normalization. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | The compatible first rank from the bound on one copy. |
| dependency | [C752](Yin_C_A0752_v1.md#statement) | No nonzero two-term element of rank zero at the prime five. |
| support | [Inputs](#scope-of-the-assembly-and-embedding-inputs) | Distinction between the two HNN groups and between the different coefficient rings. |

### Decision reviewed-universal-center

| Field | Value |
| --- | --- |
| date | 2026-12-16T06:40 |
| status | proved |
| reason | Each modified HNN step retains the same central element, with the original stable finiteness argument applicable on the quotient. The simultaneous identities force descent at every prime and the sign obstruction for every image retaining that element. The localized class groups impose no extra positivity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five parts, all fields, all powers and orders, projective classes, image obstruction and the remaining scope. |
| argument | [Common generator](#the-common-center-before-embedding) | Central quotient of the restricted product, embeddings, presentation and mixed tests. |
| argument | [Two HNN steps](#keeping-the-center-through-both-hnn-extensions) | Central edge maps, finite presentation, stable finiteness via the quotient and membership in the assembly class. |
| argument | [Ranks and images](#all-the-modular-ranks-vanish-on-the-central-difference) | Ratios at every prime, all ranks, twisted domains, cyclic quotients, the first rank at five and the finite negative logarithms. |
| argument | [Projectives](#the-projective-class-groups) | Nilpotent reduction, Laurent injections, cyclic character summand and actual positive classes. |
| dependency | [C756](Yin_C_A0756_v1.md#statement) | Cyclic extension and the matrix and scalar conclusions for each prime and each geometry. |
| dependency | [C756 order](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The recursive presentation, full group and stable finiteness for arbitrary stably finite coefficients. |
| dependency | [C756 scalar](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | General central subgroup with diffuse quotient. |
| dependency | [C756 matrices](Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | Both tests for prime power and other orders. |
| dependency | [C756 logarithms](Yin_C_A0756_v1.md#integral-tests-in-the-finite-cyclic-quotients) | Inverse requirement on a finite cyclic quotient. |
| dependency | [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Effective sequence of decreasing ratios. |
| dependency | [C755 fields](Yin_C_A0755_v1.md#simultaneous-tests) | All groups in characteristic zero. |
| dependency | [C746 extension](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Embedding of the base, free product kernel of the ordinary construction and free series of the residual group. |
| dependency | [C746 presentation](Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | The two HNN choices, generator substitutions, finite presentation of the second ordinary HNN extension. |
| dependency | [C748](Yin_C_A0748_v1.md#statement) | Stable finiteness on every power of the ordinary HNN group, given rational negative vanishing and the free series. |
| dependency | [C747](Yin_C_A0747_v1.md#statement) | Relative calculation and field groups, closure properties. |
| dependency | [C747 examples](Yin_C_A0747_v1.md#extension-examples) | Hyperbolic groups and free products. |
| dependency | [C747 field case](Yin_C_A0747_v1.md#free-products-and-field-coefficients) | Vanishing in negative degrees and localized degrees zero and one. |
| dependency | [C747 Laurent maps](Yin_C_A0747_v1.md#the-two-polynomial-kernels) | Natural split inclusions (5) for negative groups. |
| dependency | [LS16](../literature/pdf/LS16--arxiv-v2.pdf#page=5) | Additive functors and Theorem 1.3(ii) on the negative groups of a direct factor. |
| dependency | [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) | Diffuse extensions. |
| dependency | [C743](Yin_C_A0743_v1.md#the-base-matrix) | Two extrema and units. |
| dependency | [C753](Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Separation for an infinite cyclic kernel and its powers. |
| dependency | [C662](Yin_C_A0662_v1.md#statement) | The rank axioms and normalization. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | The compatible first rank from the bound on one copy. |
| dependency | [C752](Yin_C_A0752_v1.md#statement) | No nonzero two-term element of rank zero at the prime five. |
| support | [Inputs](#scope-of-the-assembly-and-embedding-inputs) | Distinction between the two HNN groups and between the different coefficient rings. |
| support | [The26b](../literature/pdf/The26b--algebra-20261002.pdf#page=30) | Lemma 15.4, Chinese remainders for distinct maximal ideals. |
| support | [The26b projectives](../literature/pdf/The26b--algebra-20261002.pdf#page=183) | Lemmas 77.6 and 77.7 for the commutative instance of nilpotent reduction. |
| review | [R709](../audits/reviews/Yin_R_A0709_v1.md#finding) | Independent review of the entire construction including all powers, orders, character summands and the limits of the determinant criterion. |
