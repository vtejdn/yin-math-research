---
author: Yin
---

# Independent review of the rank threshold for a pencil and rigidity at equality

## Finding

At 2026-12-26T17:54 UTC I found the full [statement](../../claims/Yin_C_A1984_v1.md#statement) and [argument](../../claims/Yin_C_A1984_v1.md#argument) of Yin_C_A1984_v1 correct for the inputs of its [initial decision](../../claims/Yin_C_A1984_v1.md#decision-initial) dated 2026-12-26T17:52 UTC.
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I first checked the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the mathematical inputs without development discussion or prior conclusions on this claim.
After forming my findings I checked the selected decisions and review coverage of the direct dependencies.
This result concerns one varying scalar under a hypothesis on independent copies.
The unrestricted regular-trace question in A0001 remains open.

### Tensor kernels and column increments

All dimensions use the trace of the module projection with summed matrix trace.
The inverse maps on supports in C453 persist on independent factors, so an algebraic splitting into projection modules can be tensored even when its summands are nonorthogonal.
For each fixed root, multiplication by the shifted operator embeds the next kernel quotient in the preceding one.
Polynomial separation of finitely many distinct roots bounds the sum of all increments by the original dimension, as in C992.
This also gives countable support and absolute convergence of the mixed products, since each factor is bounded by the dimension of its module.

On \(W_b\) all the commuting operators agree and act invariantly.
Thus the kernel at order \(h\) there is the intersection of \(W_b\) with the product of the \(b\) individual order-\(h\) kernels.
On two finite chains of lengths \(u,v\) the free antidiagonals have index sums \(2,\ldots,1+\min(u,v)\).
The common shift lowers this sum by one and kills the first array.
Pairing this chain with each successive chain leaves a single chain of length the minimum of all lengths on the product multiplicity module.
For \(j\le h\), the dimension of multiplicities of chains reaching level \(j\) in each truncated factor is exactly its original \(c_{\lambda,j}\).
Taking the difference of the counts at orders \(h\) and \(h-1\) therefore gives the product at \(j=h\).
To obtain the whole dimension, impose agreement on the first \(b-1\) factors before comparison with the last factor.
The space before this last comparison is the product of \(W_{b-1}\) and the last module, with the original first module used for \(b=2\).
C453 (1) on the first corner and the last factor counts the full remaining kernel, establishing (3) even if the generalized eigenmodules do not exhaust the individual factors.

Distinct elements of \(D\) differ by a unit of rank one, so \(D\) is rank closed and its involution and division give the star-regularity required in C993.
With \(P,Q,L\) as in C993 the map \((I-Q)H(I-P)\) is injective on the complement of \(P\).
Hence \(\dim L\le\dim(I-P)\le\operatorname{rk}H\).
Elimination over \(D\) gives integral dimensions for these projections and a basis for \(L\) whose coordinate inverse persists over \(U\).
This proves the size bound on the square reduction while leaving only an integral constant in nullity.

The square pencil and both prefixes have minimum nullity zero by injectivity of the square pencil away from countably many parameters.
Reversing the order of the coefficients in the truncated polynomial column gives the upper Jordan block convention of C993 (3).
The kernel of projection to the last coordinate is exactly the preceding prefix system, so
\[
 \dim V_j=\sum_{i=1}^{j}t_{\lambda,i}.
\]
Multiplication by \(\epsilon\) embeds the preceding image, while reduction to the preceding order loses at most the single top coefficient.
This proves both bounds on the difference of consecutive dimensions, also at \(j=1\) with \(V_0=0\).
The first fractional prefix has an integral predecessor at the chosen parameter, giving a strict interior value.
Summing the nonnegative differences over all roots and levels costs at most the width \(h\).

For each \(2\le b\le m\), expansion of the \(b\)-th powers uses a separate factor for each occurrence of \(X\) or \(X'\).
The terms in (3) then have the same root and level across factors, and the sum for each choice is an integral nullity of a stack over the stipulated ring.
Tensoring with identities preserves the rank, and any zero-size factor gives zero.
This proves (5) without a first-moment integrality assumption.
At \(m=2\) one has \(0<\sum t^2<\sum t\le h\).
For \(m=2a+1\ge3\), \(p(t)=t[t(1-t)]^a\) uses only powers from \(a+1\) through \(2a+1\).
For \(m=2a+2\ge4\), \(tp(t)\) and \((1-t)p(t)\) still use only available powers.
Each required sum is a positive integer by the strict interior value.
Thus \(4^{-a}h\) bounds one from above in the odd case and two in the even case.
This yields (1), with \(h=\ell=k\) at equality.

### The quotient at equality

For \(m\ge3\) equality forces \(\sum t=k\) and \(t=1/2\) at every positive term.
Since \(X=T\) and \(c_{\lambda,j}(T)\ge t_{\lambda,j}\), the total bound \(k\) forces equality term by term, giving \(2k=2^m\) positive terms and \(\dim W_m=1\).
For \(m=2\) a noninjective first column must have rank zero by the already proved rank-one case.
Then \(T\) is upper triangular with first diagonal entry a scalar \(\mu\in D\).
At \(\mu\) elimination over \(D\) applies, and elsewhere elimination leaves a rank-one leading coefficient in the last scalar pencil.
Both give integer ranks, a contradiction.
Thus all increments for the first column vanish, and the positive integral second moment below two gives the same dimension one.

Write \(S\) for the stack cutting out \(W_m\) and \(D_{12}=T_1-T_2\).
The map \(D_{12}\) sends \(\ker(SD_{12})\) onto \(W_m\cap\operatorname{im}D_{12}\) with kernel \(\ker D_{12}\).
Hence the image of \(W_m\) in the quotient by \(\operatorname{im}D_{12}\) has integral dimension.

At any eigenvalue the summable decreasing increments start positive and tend to zero, so fix a drop \(\gamma=c_{\lambda,s}-c_{\lambda,s+1}>0\).
For every sufficiently large truncation with \(N>s\) the length-\(s\) multiplicity has this exact dimension.
In the product of \(m\) such chains every lowering shift takes the array of sum \(m+s-1\) to the same array of sum \(m+s-2\), interpreted as zero for \(s=1\).
Indeed at the latter sum every index is at most \(s-1\).
On the slice with all later indices one, put \(L(y)=\sum_{i+j=s+1}y_{i,j}\).
In \(L(D_{12}x)=\sum_{i+j=s+1}(x_{i+1,j}-x_{i,j+1})\) every interior term cancels, leaving two zero boundary terms.
On the chosen array \(y\) one has \(L(y)=s v\), detecting its coefficient.
The coordinate projection in the finite chain decomposition intertwines the difference because the summands are invariant.
Thus \(Y_N\) has dimension \(\gamma^m\) and meets \(D_{12}(R_N^{\otimes m})\) trivially.

For the full range, any preimage of \(Y_N\) lies in \(\ker D_{12}^2\).
The triangular decomposition of C453 has injective diagonal blocks outside \(R\otimes R\) on the first two factors, also after squaring and amplifying.
Project the other factors onto \(R_N^{\otimes(m-2)}\), preserving the output.
On the resulting preimage module the kernel of projection modulo \(R_N^{\otimes m}\) is killed by \(D_{12}\) by the finite intersection calculation.
Consequently the dimension of \(Y_N\cap\operatorname{im}D_{12}\) is bounded by
\[
 \big((\dim R)^2-(\dim R_N)^2\big)(\dim R_N)^{m-2},
\]
with last factor one for \(m=2\).
Normality makes this tend to zero independently of the choice of chain coordinates.
The full quotient image thus has positive dimension and must have dimension one.
Faithfulness gives \(W_m\cap\operatorname{im}D_{12}=0\).
A positive second increment would give a drop at \(s\ge2\) and a positive bottom-level product in this intersection by lowering from \((2,1,\ldots,1)\).
This excludes all longer chains.

### Rows, the endpoint and applications

The relation \(\sum a_\lambda^m=1\) and the strict interior term give \(a_\lambda<1\) for every root.
Restriction to the kernel of a nonzero \(D\)-row uses a basis over \(D\) and has leading rank \(k-1\).
By (1) its nullity is integral, hence zero since it is at most \(a_\lambda\).
For any independent row choices the product row is injective on each product eigenspace by tensoring inverses on the images.
Its rank on \(W_m\) is the nullity lost by adjoining the row to \(S\), hence a positive integer.
Both modules have dimension one, so the map is an isomorphism.
Interpolation in the first factor separates the product eigenspaces.
Repeating a single row shows that a nonzero intersection of two row images would yield a positive-dimensional product in two disjoint summands.
Thus \(a_\lambda+a_\mu\le1\) for distinct roots.

For \(m=2\), a mass \(a\in(1/2,1)\) would give \(1\le a^2+(1-a)(2-a)\), whose right side minus one equals \((2a-1)(a-1)<0\).
Equality in \(\sum a_\lambda^2\le\frac12\sum a_\lambda\le1\) forces all positive masses to be halves.
In both cases there are now \(2^m\) distinct roots.
The finite direct sums have full dimension in \(U^k\) and \(W_m\), proving exhaustion, (2) and pairwise complementarity for the same row.
Formula (3) gives \(2^m 2^{-(m+1)}=1/2\) on one further copy without assuming integrality there.

In C96 v2 (9)–(15) the polynomial inverses survive all central specializations.
Projection onto \(d\) independent rows embeds the torsion of the cokernel into a quotient of the cokernel of a full \(d\)-square submatrix.
On columns of degree at most \(q\) that submatrix acts injectively into degree at most \(q+h\), giving the bound \(dh\) on the exhausted cokernel and hence on the sum of diagonal degrees.
These arguments only need a division ring and a central variable.
A fractional specialization requires a nonconstant diagonal entry of degree \(l\), whose monic companion identifies kernels by the first coordinate without a trace factor.
Thus \(2^{m-1}\le l\le dh\), impossible for \(m=2+\lfloor\log_2(dh)\rfloor\) when \(dh\ge1\).
The zero and constant cases are integral directly.
In C102 with \(j=m\) the skew-adjoint generators give an adjoint-stable quaternion division ring, and the independent copies lie in the stated division algebras through power \(m\).
The normalized fiber trace halves each of the \(2^m\) ordinary one-dimensional eigenspace dimensions of the \(2^{m-1}\)-square compression.
This attains the bound with the noncanonical trace.

The spanning eigenspaces make \(f\) the monic scalar annihilator of least degree \(2k\).
A positive-degree proper factor over the indicated \(F\) kills at least one eigenspace on evaluation, so row injectivity forces its whole matrix to vanish, contradicting minimality.
Any unital representation as stated would give an action of the field \(F[z]/(f)\) on \(F^{kd}\), forcing \(2k\mid kd\).
In the ICC case an element central in \(D\) commutes with the group unitaries, so its bounded spectral truncations are scalar by C900.
Thus \(Z(D)=D\cap\mathbb C\), and C899 gives injectivity after scalar extension, entry by entry.
Comparing coordinates in a basis extending the first \(2k\) powers gives \(f\) over that center.

For arbitrary torsion-free \(G\), C96 v1 puts the separate adjoint-stable division closures in the division ring for \(G^m\) under rational matrix integrality there.
For (6) one can use the original \(T\) directly.
The distinct roots make \(I,T,\ldots,T^{2k-1}\) complex linearly independent.
Their rational group coefficients on a common finite support therefore give a rational linear system with a unique solution for the coefficients of \(f\).
Augmentation gives the forbidden representation with \(d=1\).
The block companion preserves nullity for the monic case with \(bd\le2^{m-1}\).
For the rectangular product with inner size \(k\le2^{m-1}\), \(B\) and \(-tA\) are mutual inverses on the two kernels at \(t\ne0\), and at zero both pencils are identities.
An inverse of \(g-1\) for an infinite-order element precludes extending augmentation to an arbitrary corner algebra containing that inverse and \(g\).

### Evidence and limits

I checked the direct decisions below against their fixed arguments and the statement and argument bindings of the independent findings they select.
For the tensor and pencil inputs these are [R395](Yin_R_A0395_v1.md#tensor-differences), [R950](Yin_R_A0950_v1.md#finding) and [R951](Yin_R_A0951_v1.md#finding).
For the group, degree and example inputs they are [R132 v1](Yin_R_A0132_v1.md#whole-finding), [R132 v2](Yin_R_A0132_v2.md#whole-finding) and [R138](Yin_R_A0138_v1.md#whole-finding).
The two center inputs use [R856](Yin_R_A0856_v1.md#finding) and [R857](Yin_R_A0857_v1.md#finding).
The recorded source checks cover the affiliated operations and tracial extensions in C453 and the rational case of Lück and Linnell, Definition 2.2 and Theorem 2.3(3), in C96 v1.
I accepted these established inputs at their recorded scopes without a fresh audit of the original external proofs.
I found no missing source or unresolved mathematical premise in the stated deductions.
The six support items below supply comparisons or proof ideas.
The moment and quotient adaptations were checked directly here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1984_v1.md#statement) | All assumptions, rectangular bound, equality and arbitrary rows, polynomial specialization, tracial sharpness and regular group-ring conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1984_v1.md#argument) | Whole proof of (1)–(6), including mixed products, both parities, the full quotient, the two-copy endpoint, coefficient descent and applications. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Tensor embeddings and projection modules, full two-factor formula, invariant root sums, injective remaining blocks and finite chain coordinates. |
| [Finding](#finding) | [C96 v1](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Rational division-closure criterion on a torsion-free power and containment of the separate coordinate closures. |
| [Finding](#finding) | [C992](../../claims/Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Monotonicity, countability and total dimension bound for the kernel increments, including corners. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | Integral constant, injective compressed leading map, invariant corner and all truncated orders for the two prefixes. |
| [Finding](#finding) | [C96 v2](../../claims/Yin_C_A0096_v2.md#decision-univariate-degree) | Polynomial elimination and degree budget over a division ring, evaluation and first-coordinate companion isomorphism. |
| [Finding](#finding) | [C102](../../claims/Yin_C_A0102_v1.md#decision-rational-power-threshold-model) | Adjoint-stable quaternion ring, independent product division algebras and compressed eigenvalue masses with the specified noncanonical trace. |
| [Finding](#finding) | [C899](../../claims/Yin_C_A0899_v1.md#decision-reviewed-commuting-field) | Injectivity of multiplication after extension from the division ring center to the scalar field. |
| [Finding](#finding) | [C900](../../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Scalar center for ICC group von Neumann algebras and central affiliated operators by truncation. |
| [Finding](#finding) | [C1971](../../claims/Yin_C_A1971_v1.md#counting-the-exceptional-directions) | Comparison with varying a single row while the other rows are fixed. |
| [Finding](#finding) | [C97 v2](../../claims/Yin_C_A0097_v2.md#decision-both-parities) | Precedent for splitting positive moment sums, with the exponents here adjusted to start at degree two. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) | Two-chain quotient argument motivating the independent check for all copies and countably many possible roots. |
| [Finding](#finding) | [C1975](../../claims/Yin_C_A1975_v1.md#one-orbit-and-exact-splitting-degrees) | Comparison with the proper-sublist hypothesis for multiple scalar coefficients. |
| [Finding](#finding) | [C1945](../../claims/Yin_C_A1945_v1.md#the-individual-ranks-in-the-scalar-construction) | Location of inverse entries in the Schur complement, as context for the remaining representation problem. |
| [Finding](#finding) | [C1964](../../claims/Yin_C_A1964_v1.md#the-full-kernel-and-the-two-lists) | Context for inverse entries in the full kernel equations and the limits of augmentation. |
