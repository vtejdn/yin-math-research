---
author: Yin
---

# Independent review of the boundary entropy and tree estimates in C2726

## Finding

At 2026-12-31T10:37 an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2726_v1.md#statement) and [argument](../../claims/Yin_C_A2726_v1.md#argument) of C2726 v1.
The reviewer had no part in proof development and received the fixed mathematics, the relevant portions of the dependencies and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior assessments, reviews or development discussion.
I find both estimates and both equivalences valid in the stated classes.
The equivalences concern individual finiteness and bounds uniform over a class with the stated complexity parameters.
They leave the truth of those lower bounds open.

### The boundary space and the positive spectrum

The unitary of [C1372](../../claims/Yin_C_A1372_v1.md#joint-input-and-output-spaces) sends the fiber at \(h\) through \(\rho(h)\), so a shift to \(gh\) acts on the site by \(\rho(gh)\rho(h)^*=\rho(g)\).
This works on any Hilbert direct sum and transports the kernel projection even for a rectangular input.
For \(C=Q\widetilde P Q\), the support is \(\overline{QK}\) and equality in the projection norm bound gives the eigenspace \(K_+\) at one.
Thus \(FF^*=C-C^2\) has support \(V\) and norm at most \(1/4\), as in [C2210](../../claims/Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments).

Commensuration makes \(B\) finite.
For each \(s,t\in S\), one has \(s(D\setminus B)\subseteq tD\).
Thus an element \(w\) of \(W\) vanishing on \(B\) has output supported off \(\bigcup_{t\in S}t(Y\setminus D)\).
Approximating \(w\) by \(Qx\) for \(x\in K\) also puts the output support inside that union since \(\widetilde A Qx=-\widetilde A(I-Q)x\).
Hence \(w\in K_+\).
Restriction therefore embeds \(V\) into a space of trace \(k|B|\).
If \(B\) is empty this forces \(F=0\), including when \(S\) is empty.

Passing to the quotient by \(M_+=\overline{I_B K_+}\) needs a second injectivity check.
For \(w\in V_0\), vanishing of \((\pi_{M_+}-R_\epsilon)I_B w\) puts \(I_B w\) in the spectral cut where a bounded lift to \(K_+\) exists.
Subtracting the lift gives an element of \(K_+\) by the preceding argument, hence \(w=0\) by orthogonality.
Polar decomposition bounds the trace of \(V_0\) by the trace of each missing cut, tending to zero by normality in the finite boundary space.
Faithfulness gives \(V_0=0\).
Since \(W=K_+\oplus V\), the projected restriction has dense range in \(M\ominus M_+\), giving the asserted dimension equality.

The support of \(\widetilde X\) is \(M\) because \(I_B Q=I_B\).
Conjugation on the left by \(r_x^{-1}\) and on the right by \(r_y\) sends exactly the coefficients with \(gy=x\) into \(H_i\), preserving the summed trace and identifying the contraction \(X\).
Write \(T=Q_0 I_B|_V\).
The inequalities \(T^*T\le D_V\) and \(Q_0\widetilde X Q_0\le TT^*\) give
\[
 b_{D_V}(s)\le b_{T^*T}(s)=b_{TT^*}(s)\le b_{Q_0\widetilde X Q_0}(s)
\]
by form comparison and polar decomposition, with trivial kernels on the indicated spaces.
The low subspace of the compression in \(Q_0\) projects injectively onto its image in \(\mathbf1_{(0,s]}(\widetilde X)\), since every nonzero vector in the complementary upper space in \(M\) has form strictly above \(s\) times its squared norm.
This proves (3) at atoms as well and explains why no zero mass enters.

### The masses and the tree

At the identity input on site \(y\), the coefficient at \(g\) lands only at \(gy\).
Taking squared norms over all columns therefore gives the stated two traces for \(F E_y\) and \(I_B F E_y\).
The spectral probability weighted by \(A_y\) has positive mean \(\nu_y/\mu_y\) when \(\mu_y>0\), since \(D_V\) is injective.
The tangent inequality for \(-\log\) at this mean gives the entropy estimate termwise.
Bounded increasing truncations on the trace side and finite sums over sites give the factor \(1/4\) from \(FF^*\), with no commutation assumption on \(A_y\).
Integration of the positive spectral counts gives the trace of \(-\log D_V\) on \(V\).
Normality allows arbitrary site sets, and finite total mass also implies only countably many positive terms.

An orientation changes its relation to the base vertex precisely on the intervening geodesic, even under inversions.
The inputs crossing into \(D\) follow the path to \(g^{-1}o\), with successive values \(1,\ldots,\ell(g)\) of \(f\).
This gives the exact first moment and the factorial sum in (2).
At most \(|B|\) such inputs land in \(B\) for each \(g\), so the error after using \(\log u\le u-1\) is bounded by \(|B|\) times that first moment.
The integral lower bound on \(\log(d!)\) absorbs \(d\log(1+1/d)\le1\) for \(d\ge1\), and the zero displacement contributes zero.

### The two reductions and their scope

In [C2711](../../claims/Yin_C_A2711_v1.md#the-torsion-free-questions) take the observing matrix to be \(J_i\), with \(k|B_i|\) rows, \(k\) columns and coefficient sum \(k|B_i|\).
The [forward implication](../../claims/Yin_C_A2711_v1.md#implications-from-determinant-class) uses the lower bound over the whole class to supply the required rank premise.
It covers finitely generated stabilizers in the finitely presented individual case and arbitrary stabilizers in its uniform case by approximation.
The number of blocks is at most \(|B|\), and \(|B|\le 2a|S|^2\) follows by translating each symmetric difference and applying the triangle inequality through \(D\).
For integral input the coefficient sum bounds \(|S|\), and on trees \(a=2\max_{s\in S}\ell(s)\) with the empty convention.

Conversely, for a square input \(A\) of order \(d\) and coefficient sum \(c\), the [row of C2210](../../claims/Yin_C_A2210_v1.md#the-integral-questions) has \(2d\) columns, cost at most \(4(d+c^2)\) and heights in \(\{0,1\}\).
The product with the infinite cyclic group preserves both group classes and has directed edge stabilizer the original group for the translation action.
For an uncountable base, [right cosets](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) replicate the operator on the countable support subgroup and preserve its identity column, spectral law and height masses.
The finitely presented case can use the full countable base.

By selfadjointness the displacement sum \(W_{\rm line}\) is twice the positive-height sum.
In [C2210 (1)](../../claims/Yin_C_A2210_v1.md#a-finite-compression) the coefficient at \(j\) for \(m=1\) is \(j\sum_{l=2}^j 1/l\le j\log j\).
Hence \(2\mathcal H_1(P)\le W_{\rm line}\).
In the [graph calculation](../../claims/Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) the endpoint fibers have constant quotient almost everywhere, so the kernel of \(A\) contributes no positive height and no logarithm.
Equation (3) there gives \(-\mathcal P(A)\le W_{\rm line}+d\log 2\).
The entropy test bounds the same quantity by (2), where both boundary size and first moment are controlled on these rows.
This verifies effective transfer in both directions without asserting a converse confined to one fixed ambient group.

The cited local passages cover the substantive inputs used here.
I checked their application and the graph identity at the stated normalization, taking C2711's class implication as an input.
This review does not independently certify its upstream rank theorem, external bibliographic provenance or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2726_v1.md#statement) | Both mass estimates, both tree estimates and both class equivalences with the stated quantifiers and effective bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2726_v1.md#argument) | Entire proof including the boundary closures, trace comparison, entropy, oriented edges, subgroup inputs and both directions of the reductions. |
