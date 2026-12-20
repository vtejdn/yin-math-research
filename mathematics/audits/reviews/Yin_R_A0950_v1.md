---
author: Yin
---

# Tensor nullity and consecutive images in an affiliated corner

## Finding

At 2026-12-20T17:14 UTC I completed an independent mathematical review for Yin of the full statement and argument of [C992 v1 registered at 2026-12-20T17:12 UTC](../../claims/Yin_C_A0992_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my initial findings from the claim and mathematical inputs before consulting the reviews of the inputs.
I received no prior verdict on C992, proposer discussion or author defense.

I found no mathematical gap in (1)–(5).
The increments are nonincreasing, and (2) holds for the two independent tensor embeddings even for unbounded nonnormal operators.
For each positive integer \(l\), (3) is necessary and sufficient for (4) with the stated injectivity in an extension.
The internal conclusion holds for a \(\mathrm{II}_1\) factor.
This review makes no completion judgment for A0009.

### Supports, tensor products and traces

For an affiliated matrix \(A\), the identities \(A^\dagger A=s(|A|)\) and \(AA^\dagger=s(|A^*|)\) of [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) give the whole final summand as the image on columns.
The initial and final supports have equal trace by polar decomposition.
Applying this to \(Ae\) with \(e\) a projection gives rank plus kernel dimension equal to \(\dim e\) on that summand.
In particular an inclusion of projection summands of equal finite dimension is equality by faithfulness.
Finite sums are images of rows of projections, so this dimension argument applies also to nonorthogonal decompositions.

Under a normal trace-preserving inclusion, spectral cuts retain the trace of the discarded projection and the norm bound on the retained part.
Bounded truncations thus give the same affiliated embedding as polar decomposition and spectral calculus.
Continuity in measure from [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) preserves products and sums, including inverse identities on summands and commutation between the two tensor factors.
These uses have finite traces at every matrix level.
For corner dimensions \(m,n\) the two normalized traces must be multiplied back by \(m,n\) respectively and the product trace by \(mn\).
In particular these factors are \(a,b,ab\) on the full amplifications.
A zero corner contributes zero without normalization.

### The projection in (4)

After normalizing the first corner, adjoining \(M_l(\mathbb C)\) with normalized trace gives \(q\) of trace \(1/l\) without changing the scalar nullities.
In a \(\mathrm{II}_1\) factor normality gives upper bounds for chains of subprojections with this trace bound.
If a maximal one falls short, repeated splitting in its nonzero complement gives a nonzero projection whose trace fits the shortfall.

In [C976](../../claims/Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) the width is \(l\), the height \(l+1\), and the coefficients are
\[
             Y_0=\binom{0}{I_l\otimes(I-q)},\qquad
             Y_1=\binom{C}{0}.
\]
The two restricted images in the concatenation have ranks \(r(1-1/l)\) and \(\operatorname{rk}(Ce_V)\) in disjoint rows.
Adding the input complement \(l-r\) yields the stated trial value.
For \(r>0\), imposing the \(r-1\) final zero coordinates leaves a nonzero \(v\in V\).
Then \(Ce_V v=P(T)\) for a nonzero polynomial of degree at most \(l-r\).
Mapping \(\ker(AB)\) by \(B\) has kernel \(\ker B\) and image in \(\ker A\).
Factoring over \(\mathbb C\) and counting repeated roots therefore bounds the nullity by \((l-r)/l\), including the constant case \(r=l\).
Thus the trial value is at least \(l\), with equality for \(V=0\).

The scalar tracial free product in [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) supplies the free Haar letter over the enlarged coefficient algebra.
In the internal case [C975](../../claims/Yin_C_A0975_v1.md#maximizing-all-ranks-at-once) includes the unitary domain and the fixed finite list \(q,T\) generates all coefficients needed by C976.
In both cases the pencil has full column rank.
Its lower block restricts the common kernel test to \(l\) copies of the \(q\) summand.
The first row there is injective and has image of normalized dimension one, hence is onto.
Multiplication by \(u\) identifies the input copies with the \(uqu^*\) summands, each of original dimension \(m/l\).
Conversely on the first \(l-1\) summands the highest nonzero component shifts to a nonzero component one level higher, where the scalar term cannot cancel it.
The kernel bound follows by the complementary dimension, also for the empty restriction at \(l=1\).

### The quotient and the tensor bound

The map \(T-\lambda I\) from \(K_{j+1}\) into \(K_j\) has preimage of \(K_{j-1}\) exactly \(K_j\).
This gives the quotient injection and monotonicity.
The selectors in [C488](../../claims/Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) extend to powers since powers of distinct linear factors are pairwise coprime.
Modulo their product the selectors sum to one, and multiplying each by its own factor power gives zero modulo the product.
Thus the kernel of the product is the direct sum of the specified kernels.
Summing their dimensions bounds every finite partial sum of the increments by \(a\).
Only countably many terms are positive, so increasing finite sums can exhaust all parameters and levels.

For their projections \(P_i\uparrow P\), write \(\delta_i=\dim(P-P_i)\to0\) by normality.
Replacing \(P_i\) by \(P\) in \((I-P_i)TP_i\) costs at most \(2\delta_i\) in rank, proving invariance.
Let \(W\) be the preimage of the \(P\) summand under \(T-\lambda I\).
It is a projection summand as the kernel of \((I-P)(T-\lambda I)\), and contains the \(P\) summand.
The image of \((I-P_i)(T-\lambda I)\) on \(W\) lies in the \(P-P_i\) summand.
Its kernel there lies in the \(P\) summand by the product argument with the additional factor \(t-\lambda\), increasing its multiplicity if already present.
Hence \(\dim W\le\dim P+\delta_i\) for every \(i\), forcing equality of the summands.
This excludes a scalar kernel on the quotient represented by \(I-P\).

For any positive first corner of dimension \(m\) with zero scalar kernels, the change of coordinates in (4) and its inverse commute with the second tensor variable.
In the transported equation a vanishing last coordinate kills the unrestricted column, so the remaining coordinates vanish successively from the last row upwards.
Projection to the last coordinate bounds the kernel dimension by \(mb/l\).
The extension may vary with \(l\) since the original kernel trace is preserved in each one.
Taking \(l\) arbitrarily large gives zero.
Invariance makes projection to \(I-P\) intertwine the original operator with the quotient action, so this calculation puts the whole tensor kernel in \(P\otimes I_b\).
Projecting that kernel onto \((P-P_i)\otimes I_b\) costs at most \(b\delta_i\) and has kernel exactly the solutions on \(P_i\otimes I_b\).

### Finite chains and the limit

On \(K_d\) the top quotient has no incoming image since \(K_{d+1}=K_d\) for this restriction.
Thus \(c_{d+1}=0\) locally, irrespective of the next increment of \(T\) on the full space.
At each lower level the injection of the next quotient has image \((N_0K_{j+1}+K_{j-1})/K_{j-1}\).
The complementary \(H_j\) therefore has dimension \(c_j-c_{j+1}\).
Descending through the quotient injections preserves directness and injectivity of the higher layers and adds precisely this complement.
Lifting one layer at a time gives the claimed finite affiliated isomorphism.

In the order \(H_j,N_0H_j,\ldots,N_0^{j-1}H_j\), put \(B=S-\lambda I\) acting in the second factor.
The equations are \(Bx_0=0\) and \(x_{h-1}=Bx_h\) for \(1\le h<j\).
Consequently projection to \(x_{j-1}\) is an isomorphism onto the product summand of \(H_j\) with \(\ker B^j\), with inverse given by the successive powers of \(B\).
Its dimension is \((c_j-c_{j+1})k_j(S,\lambda)\).
Shifting the second sum by one index uses \(k_0(S,\lambda)=0\) and the local terminal zero, leaving exactly the products of increments through \(d\).
The finite sums increase to (2) by the preceding error bound, and the total is bounded by \(b\sum_{\lambda,j}c_j(T,\lambda)\le ab\).

### Input coverage

I checked [R934](Yin_R_A0934_v1.md#finding) and [R933](Yin_R_A0933_v1.md#finding) for the free Haar and simultaneous internal unitary rank results, [R791](Yin_R_A0791_v1.md#finding) for the affiliated support identities and [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) for scalar interpolation only.
I used [JZ19, Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions) at the relative inverse convention and accepted the finite-trace statements of FK86 at their recorded inspection depth.
I did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0992_v1.md#statement) | Both assertions with arbitrary affiliated matrices, product and corner traces, monotonicity, summability, exact tensor nullity and both directions of the consecutive image criterion including the internal factor conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0992_v1.md#argument) | Whole proof including extension of supports, pencil minimum, quotient preimages, tensor kernel bound, finite nilpotent layers and the increasing limit. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Free Haar and internal unitary equalities for the affiliated left coefficients of (5). |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses between supports, exact images, finite sums and dimension comparisons. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of affiliated operations in finite tracial amplifications and extensions. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#other-matrices-fields-and-eigenvalues) | Polynomial selectors for distinct eigenmodules, with the finite powers checked in C992. |
| [Finding](#finding) | [C975](../../claims/Yin_C_A0975_v1.md#maximizing-all-ranks-at-once) | Unitary maximizers in a diffuse factor for the fixed coefficient list used by C976. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Scalar tracial free product for adjoining the free Haar unitary. |
