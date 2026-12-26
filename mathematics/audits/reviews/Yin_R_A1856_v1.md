---
author: Yin
---

# Independent review of the one-vertex reduction for scalar kernel projections

## Finding

At 2026-12-26T02:49 UTC an isolated agent for Yin independently checked the entire statement and argument of C1892 v1 dated 2026-12-26T02:46 UTC, including the three examples.
The reviewer had no role in the construction and formed the finding from the fixed text and its necessary mathematical inputs before consulting the decision rows for binding.
No earlier review, development discussion or author defense was used.

The argument proves the statement for every fixed marking, \(\epsilon,m\) and \(x\) in the stated ranges.
In particular the graph and any successful mark may depend on \(x\), and the last recovery step uses \(x\).
The result reduces complete deletion to existence of the marks on this family and leaves that existence open for general torsion-free groups.

### Construction and traces

The injective affine pencil gives \(L^{-1}\) over \(D\) by the positive Gram pivots of C131 v2.
In the bordered system \(w=-L^{-1}\beta z\) leaves precisely \(z\in pU\).
The extra zero row balances the free variable \(a\), and all subsequent defining equations add one row per new variable.
The variables representing the connectivity pairs vanish even when their source is a free coordinate.
Absorbing them into \(y\) as the mixed row is split preserves the separate types \(ca\), \(cy\) and \(bz\) with \(c\in\mathbb C\), \(b\in D\).
In particular no generator pair is placed on \(a\) or \(y\), and only the \(z\) terms in the definition of \(t\) require varying phases.
Column duplication and signed paths preserve these types.
The completion inverse has zero first port entry and each final inverse has port entry \(1/2\), so the former gives zero correction and the latter multiplies every old equation by \(-1/2\).
Both blocks lift uniquely from a single column.

The identity paths still connect the old vertices, and the generator edges give the required walks on the fibers.
The fresh links separate repeated edges and give girth at least \(g\), with each nontrivial label or phase at an old row at distance at least \(g+1\) from the observed old column.
There are \(3n_0\) links, so \(l_g\to\infty\) permits the stated exceptional edge bound, and the exponential upper bound on \(l_g\) gives the logarithmic girth estimate.
After fixing these links, \(A_0,A_1\) are independent of \(d\) and the copies give \(A_0>1/\epsilon\).
Thus \(r\) is fixed before \(d\) is chosen.

Only the \(cy\) coordinates contribute to \(f^*W=dA_1\).
Subtracting the component along \(f\) gives \(V_v=d(1-rA_1)=dA_0r>0\) and \(V_z=1\).
In particular \(pTp\ge p\) in the corner, and its inverse there has support \(p\) and norm at most one.
The identity \(hTp=p\) makes \(VhV^*\) act identically on \(VpU\), orthogonal to \(fU\).
The polar decompositions of \(Vp\) and \(Jp\) both have initial projection \(p\) because the \(z\) coordinate is retained.
Their final projections are respectively \(VhV^*\) and \(Jh_CJ^*\), the latter obtained by setting \(a=-dz\).
Since \(rff^*\) has trace one, the unnormalized kernel traces are \(1+\tau(p)\) before deletion and \(\tau(p)\) afterwards.
Compression gives \(q-r=\lambda^2h\) with support \(p\) and norm at most \(d^2<\epsilon r\), including \(p=0\) and \(p=1\).

### Recovery and finite determination

When \(p\in D\), the two projection formulas use only inverses of scalar affiliated units in \(D\).
For the converse, the retained \(z\) diagonal \(h_C\) and the difference \((1+r^2)^{-1}-k\) are both positive with support \(p\).
For the latter this follows by strict decrease on the spectrum of \(q\) above \(r\).
The complementary support of \(x^*x\) then gives \(p=H(x^*x+H)^{-1}\) in \(U\), even without a spectral gap.
This checks both reverse implications without assuming that \(D\) is closed under spectral projections.

The bounded inverse \(b=(1+iq)^{-1}\) satisfies \(b^*b=k\) and belongs to \(D\) whenever \(q\) does.
Each allowed old observation evaluates a selfadjoint element of \(B_D\) by the observation formula of C1195 and the [positive pivots of C1194](../../claims/Yin_C_A1194_v1.md#algebraic-least-squares).
If the asserted real span misses \(k\), density of the selfadjoint part of the group algebra in the real selfadjoint \(L^2\) space makes the trace pairing onto the dual of the finite span enlarged by \(k\).
For the resulting \(c\), the two normalized expectations at a selfadjoint \(K\) differ by \(2t\tau(cK)/(1+t^2\tau(c^2)/4)\).
The equality of the two normalization factors uses \(\tau(c)=0\), so these finitely supported vectors separate \(k\) exactly while approaching \(\delta_e\).
This gives the converse for each neighborhood and each finite list.
Applying C131 v1 to all \(x\in D\) supplies the claimed quantifier over a fixed group.

### Local tests and examples

The supports of \(S^2\) and \(S\) agree, so the first local equation kills \(\phi(Y)S\) and hence \(\phi(q)\).
A row supported on the kernel may preserve the displayed equations while violating other relations required by the local test.
In (6), \(u=up\) and \(uTp=p\) imply \(u=upTh=h\).
The particular second coordinate works because \((1-hT)p=0\), and its entire ambiguity is \(Up\).
A \(D\)-valued solution provides \(h\) and thus \(p\) by (4), while \(p\in D\) supplies the particular solution with \(z=0\).
The affine rows for each right factor force \(\phi(\eta)F=\phi(a)\gamma\) on the original marking.
Thus the homogeneous system forces \(\phi(u)=0\), hence \(\phi(q)=\lambda^2\phi(u)=0\).
If \(\phi(\ell)=0\) as well, the affine identities force vanishing on the whole chosen space.

On the two-torus with \(x=0\), the half-circle indicator is a nontrivial idempotent outside the rational function field.
Whole-space vanishing would put it in that field by C137.
This example depends on the free choice of \(\ell\) and makes no assertion about the specific row \(Y\).
For the free group pencil, the repeated diagonal factor gives \(x=0\), while a finite solution would give a finite cycle in the Cayley tree and hence vanish by leaf removal.
Restriction after deletion recovers that solution, and uniqueness of the lifts excludes any additional finite vector.
For the binary lamplighter the positive integral scalar of C173 belongs to \(D\) but its kernel projection does not.
Consequently \(q,k\notin D\), precluding both the real span and any successful whole-space test for \(q\) even though the local equations force vanishing at \(q\).

### Source scope

The cited inputs support the uses listed below.
I found no missing substantive source for these steps.
I checked the interfaces in the project arguments, using the recorded [affiliated operator facts](../literature/MSY23/Yin_U004.md#msy23-u004) and [regular closure facts](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
This finding covers C1892 v1 and its uses of those inputs, without a new audit of the original literature or a completion judgment for the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1892_v1.md#statement) | Graph constraints, estimate, support, both traces, six equivalences, neighborhoods, finite lists and universal quantifier over inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1892_v1.md#argument) | Whole proof, including both local systems and the three examples. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Scalar kernel criterion for complete deletion with existential witnesses. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine realizations on the fixed marking and Gram elimination for injective pencils. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Local maps, kernel entry equations and the whole-space criterion. |
| [Finding](#finding) | [C1195](../../claims/Yin_C_A1195_v1.md#decision-reviewed-first-variations) | Observation operators and exact finite trace interpolation. |
| [Finding](#finding) | [C1486](../../claims/Yin_C_A1486_v1.md#decision-reviewed-seven-diagonals) | Phases, original group cover, unique lifts and neighborhood restrictions. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting, signed paths, degree completion and link attachments. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Link geometry, inverse port and size bounds. |
| [Finding](#finding) | [C173](../../claims/Yin_C_A0173_v1.md#decision-two-run-kernel) | Nonrational kernel for the scalar on the binary lamplighter group. |
| [Finding](#finding) | [L76](../../ledger/Yin_L_A0076_v1.md#a-bordered-pencil-over-a-free-group-without-a-finitely-supported-kernel-vector) | Free group example and finite kernel obstruction. |
| [Finding](#finding) | [L74](../../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) | Bordered kernel parametrization and affiliated projection. |
| [Finding](#finding) | [L74 on the torus](../../ledger/Yin_L_A0074_v1.md#a-solution-with-a-nonrational-range-on-the-two-torus) | The half-circle idempotent outside the rational field. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#decision-prescribed-space) | Comparison with all relations on the prescribed witness space. |
