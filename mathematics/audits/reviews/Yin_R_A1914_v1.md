---
author: Yin
---
# A single output and the obstruction to signed coset realizations

## Finding

At 2026-12-26T11:40 UTC I independently reviewed the full [C1947 v1 proposal of 11:38 UTC](../../claims/Yin_C_A1947_v1.md#decision-initial) for Yin.
I had no part in developing the argument.
I formed my findings from the fixed statement, proof, relevant Task contract and mathematical inputs before consulting the selected dependency decisions and their reviews.
I received no development discussion, author defense or prior verdict on this proposal.
I find (1)–(4), the exclusion with the stated errors, and the separate colored path argument correct.
This excludes a specific construction and leaves both general torsion-free questions in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) open.

### One output

The \(2m\) coset summands are orthogonal, so \(D^*D=2I\).
In \(\mathcal N(G)\) the initial and final projections of the polar part of \(X\) have equal trace.
Thus \(q\) has trace \(p(t)\) even at zero, and \(\|qX\|\le t\).
Writing \(Y=y_j^+-y_j^-\), the identity vector gives \(\|qDe_j\|^2=\tau_G(Y^*qY)\).
The quotient \(v=y_j^+(y_j^-)^{-1}\) is nontrivial and has infinite order, so its moments are those of Haar measure.
Folding the angle to \([0,\pi]\) gives the increasing quantile \(4\sin^2(\pi s/2)\) for \(A=YY^*\).
At \(p=p(t)\) let \(c\) be that quantile and \(P=\mathbf1_{[0,c]}(A)\), using the endpoint values as well.
The law has no atoms, hence \(\tau_G(P)=p\) and
\[
 \tau_G((q-P)A)
 =\tau_G(q(A-c)_+)+\tau_G((I-q)(c-A)_+)\ge0 .
\]
This comparison works without commutation.
Since \(\sin(\pi s/2)\ge s\), the lower integral is at least \(4p^3/3\).
The three terms after applying \(q\) to \(De_j\) cost respectively \(ht\|w\|\), \(\epsilon\|w\|\) and \(\sqrt2\|e_j-Bw\|\), proving (1).

For \(B=V|B|\), take \(w=V^*f(|B^*|)e_j\) where \(f(x)=1/x\) above \(a\) and zero elsewhere.
Then \(\|w\|\le1/a\) and \(Bw=\mathbf1_{(a,\infty)}(|B^*|)e_j\), giving precisely the closed residual interval in (2).
With an exact preimage and zero error, (1) at zero and faithfulness give injectivity.
For \(K=\sqrt3 h\|w\|/2>0\), integrating \(\min(1,K^{2/3}e^{-2s/3})\) over \(s\ge0\) gives \(\log K+3/2\) if \(K\ge1\) and \(3K^{2/3}/2\) otherwise.
This bounds the negative logarithmic part by layer integration, and boundedness controls the positive part.

### Transferring the small spectral mass

The right \(H\)-equivariant partial isometry \((J/h)\mathbf1_{[0,u]}(|B|)\) has initial trace \(b(u)\) and final projection \(R\) on the \(M\) cosets.
Each unit vector there in the range of \(R\) has \(X\)-image of norm at most \((\sqrt2 u+\epsilon)/h\).
The inequality \(t^2(I-S)\le X^*X\) gives the proposed compression for \(t>0\), including \(u=0\).
In the finite corner the trace difference between \(ESE\) and \(RSR\) is the trace of \((E-R)S(E-R)\).
Each diagonal of \(ESE\) at its representative equals \(p(t)\) by right \(G\)-invariance of \(S\).
This gives (4) with the summed trace.

In the hypothetical exact trinomial case \(t=2u=2e^{-L/2}\) gives the factor \(7/8\) in (4).
For \(b(u)\ge d/2\) and \(M=4N\) this places at least \(3d/(32N)\) of the scalar mass below or at \(t\).
Injectivity from (3) means all of this mass contributes to the omitted-zero integral.
Bounding the rest by \(\log 3\) gives the displayed upper bound.
If \(Ld/N\) diverges to infinity this defeats uniformity for separate realizations, whereas one fixed first member bounds the integral below by (3) in every simultaneous realization.

### The cubic family

I checked the construction against [C1483](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) and [C1484](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) and confirmed the applicable independent coverage in [R1440](Yin_R_A1440_v1.md#finding) and [R1441](Yin_R_A1441_v1.md#finding).
I use the established profile theorem without re-auditing the underlying pencil construction.
On the first unit interval every point with depth at most \(1/2\) costs at least \(1/2\) in the \(L^1\) error.
Thus the strict tail above \(1/2\) already gives \(b(e^{-L/2})\ge d/2\) eventually with the closed counting interval.

Every signed path supplies degree completion blocks.
Direct multiplication gives \(D_0(0,0,-2,2,1)^{\mathsf T}=3e_1\) and the vector before division by three has norm three.
The first column value vanishes, and the incoming attachment from outside has zero input.
Hence this block alone gives the unit output for the old matrix \(B_0\).
For the reflection links, deletion changes the inverse entry \(1/3\) to \((1/3)/(1-1/3)=1/2\).
The label stays on the old row side, so \(FU^{-1}T=B_0/2\) term by term, while distinct new rows give \(T^*T=3I\).
Consequently \(B(-2w_0,2U^{-1}Tw_0)=(B_0w_0,0)\), and the direct sum inverse bound \(3^{l_g}\) gives (6) independently of the number of copies.

Now \(t=2e^{-\sqrt L}\), \(h=2\) and \(\sqrt2u+\epsilon\le2e^{-\sqrt L}\) give the factor at least \(3/4\) in (4).
Thus \(p(t)\ge3d/(32N)\), whereas (1) gives \(p(t)^{3/2}\le5(\sqrt3/2)e^{-\sqrt L}\|w\|\).
Since \(N\) grows at most polynomially, \(d\ge L\) and \(l_g=O(L^{\eta/4})=o(\sqrt L)\), these bounds are incompatible uniformly over the proposed overgroups and scalars.

### Coloring, paths and source scope

The four column capacities left by the path are \(2,1,1,2\), giving three of each sign.
Filling the \(3N\) row deficits with \(N\) columns gives equal sides of size \(5N\).
In a positive \(r\)-regular remainder, \(k\) columns send \(rk\) edges to at least \(k\) rows.
I followed [R107](Yin_R_A0107_v1.md#whole-argument-finding) to [Hall, Theorem 1, p. 27](../../literature/pdf/Hal35.pdf#page=2) and checked the statement and hypotheses on pp. 26–27.
I accept the theorem for these finite neighbor sets, allowing repetitions, without reviewing its original proof.
Removing a perfect matching lowers both degrees by one, yielding three colors.
This source is needed only for coloring existence.
For any proper coloring each column uses every color, so (5) sums to \(XJ=DB\) by cancellation at consecutive pairs.
The distinct input cosets give \(J^*J=4I\) and \(M=4N\).

Each color sends distinct columns to distinct rows and gives one edge per ordered input pair.
Subtracting vertices from edges gives \(2a(a-1)-m'(m'-1)\), hence \(7N^2-3N\) in the proposal.
In the forest case \(3a=3m'-(a-c)\), and \(m'\le4a/3\) gives the stated lower bound.
Even a two-edge cycle of parallel edges uses distinct successive colors, so cycle repetition stays reduced in both projections.
Telescoping gives \(s(P)x_{\rm start}=x_{\rm end}a(P)\) for column endpoints, with the corresponding row formula.
Closed pairs therefore have the same kernel and images conjugated by \(x_{v'}^{-1}x_v\), outside \(H\) by distinctness.
If one projection closes trivially, the other has even length and its final coset equals its initial coset, forcing the same vertex and trivial label.
Counting cycles alone gives no contradiction.
I found no unresolved source or dependency issue at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1947_v1.md#statement) | All hypotheses and estimates (1)–(4), exact preimage consequence, uniform exclusion at the stated error and signed construction (5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1947_v1.md#argument) | Whole proof including both spectral projections, omitted-zero integral, simultaneous realizations, block lift (6), depth contradiction and ordered pair paths. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Step profile in summed trace, size bounds, reflection links, inverse bound and use of the C1483 construction. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Existence of degree completion blocks, both attachments and the Schur complement for replacement of every edge. |
| [Finding](#finding) | [Hall via R107](Yin_R_A0107_v1.md#whole-argument-finding) | Source locator for Hall's distinct representatives theorem, used only to obtain a proper coloring of the finite graph. |
