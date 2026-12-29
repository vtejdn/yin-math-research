---
author: Yin
---

# Independent recheck of the affiliated register calculation for inverse corners

## Finding

At 2026-12-29T10:56 UTC I independently rechecked [C2309 v2](../../claims/Yin_C_A2309_v2.md#decision-initial) for Yin.
I was the isolated reviewer of [v1](Yin_R_A2277_v1.md#finding) and took part in neither proof development nor revision.
I knew my earlier objection concerning unbounded register entries, read the fixed revision, compared both proposals and checked the affected inputs and the scope of my earlier finding.

**Verdict.** The whole statement and proof of v2 pass independent review.
The only mathematical change is the treatment of the intermediate register steps in [the three cycles](../../claims/Yin_C_A2309_v2.md#three-cycles-of-time-positions).
I reuse the unchanged v1 checks of the statement, site comparisons and actions, group embeddings, bit allocation and dimensions, instruction count, finite generation and recursive presentation.
The reference to the original statement adds no logical dependence on the disputed assertion.

### Register steps and reducing projections

On the initial markers, the C2196 return with its shift canceled reads a power on each gap event.
The C482 list identity then gives an actual data or address label at each tuple of gaps.
The evaluated label acts in a factor independent of the index and time sites, so even finer specifications of those sites within the gap event reduce it.
This matters because a first gap alone need not specify an entire segment of the orbit.

For a completed Boolean list the two possible numerators are \(0\) and \(z-1\).
The latter has full support, giving the required projection after multiplication by \((z-1)^\dagger\).
The inverse itself can be unbounded.
The register matrices still belong to the affiliated matrix algebra of C837, and restrictions to reducing projections respect relative inverses by the orthogonal block decomposition.
The commutation with individual gaps concerns the data instructions \(R_i\) and their register operations.
The rotation \(S\) in (5) moves the time gaps.

More precisely, let \(H_t\) be the projection for time \(t\) inside \(D_m\).
Each \(R_i\) restricts there to the matrix \(R_{t,i}\).
The two index tables give \(S_m\) and \(S_m^{-T_m}\) throughout this index gap, so \(S\) cycles the \(H_t\) and \(Z\) preserves each one.
Thus \(D_m=\sum_t H_t\) reduces every factor in (5).
On this orbit \(Q_*=H_{T_m-1}\), so \(A=S R_i(1-Q_*)\) advances one position until it vanishes on the last.
The identity
\[
 (1-A)^{-1}=\sum_{k=0}^{T_m-1} A^k
\]
holds on this summand in the affiliated algebra since \(A^{T_m}=0\).
In the row of (5), \(Q_*R_i\) retains only the product completed by the last instruction, and \(ZS\) returns the result to the start with all \(T_m\) rotations canceled.
This uses C491's order of operations without assuming bounded intermediate entries.
Consequently (4) holds on \(H_0\) for the returned operator, with zero on the other positions.
The inverse on \(H_0\) is the amplified inverse of the padded matrix, so the subsequent address cut and its subprojection \(E'_j\) give (6).
Orthogonality of the reducing \(D_m\)'s still justifies the single compression and the possibly unbounded sum in (2).

I rechecked C2196, C482, C837 and C491 at these uses.
The other cited interfaces and their source limits are unchanged.
This review covers no separate external proof audit or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2309 v2 proposal](../../claims/Yin_C_A2309_v2.md#decision-initial) | Revised proof and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2309_v2.md#statement) | All hypotheses, bit actions, exact affiliated sum and both group conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2309_v2.md#argument) | Whole proof with the revised register operations, reducing summands and resulting compression checked above. |
| [Finding](#finding) | [Original statement](../../claims/Yin_C_A2309_v1.md#statement) | Comparison with the unchanged statement. |
| [Finding](#finding) | [Original argument](../../claims/Yin_C_A2309_v1.md#argument) | Identification of the changed assertion and unchanged proof sections. |
| [Finding](#finding) | [Earlier independent review](Yin_R_A2277_v1.md#finding) | Prior objection and unchanged coverage as specified above. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated matrix operations and relative inverses. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Unchanged HNN embeddings and torsion argument. |
| [Finding](#finding) | [C2202](../../claims/Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Unchanged comparison on the common corner. |
| [Finding](#finding) | [C2196](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Independent powers on the gap projections. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Free list evaluation and unchanged matching and routing. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Unchanged universal embedding for recursive torsion-free inputs. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Last-position cut, finite inverse and cancellation of all rotations. |
