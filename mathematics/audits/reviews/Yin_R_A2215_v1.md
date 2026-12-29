---
author: Yin
---

# Independent review of the feedback bounds and the single interval guard

## Finding

At 2026-12-29T04:57 UTC I independently checked the whole statement and argument of [C2249 v1 at its initial decision](../../claims/Yin_C_A2249_v1.md#decision-initial) for Yin.
I worked in a separate context, took no part in development and read the fixed proposal and the necessary dependency passages without prior reviews, development discussions or author defenses.
The proof passes, with \(k\) the integer pole-order bound, \(a\) the number of stages and \(l\) the positive integer period.

### Both feedback equations

The diagonal pair identities in C2243 apply coordinatewise with the summed trace.
In particular \(A,J_0,I-J_0\) have finite logarithms, so the inverse powers used in elimination and similarity belong to the logarithmic ring.
The two Schur complements are \(I-FK\) and \(R+FK=I-(I-F)K\).
The elementary shears are units conjugate to their inverses by changing one block sign, hence have logarithm zero.
For the similar matrix \(L\) the excess of its real part over \(I-J_0\) is \(J_0^{1/2}(\operatorname{Re}R)J_0^{1/2}\ge0\).
On the small singular subspace of \(L\) at \(t\), the norm bound for \((I-J_0)^{1/2}\) is therefore \(\sqrt t\).
C448 (4) gives the claimed distribution comparison at every threshold, so integration gives \(\ell(L)\ge-d\) and the pivot cancels this loss.
This proves invertibility in the affiliated algebra and justifies solving for arbitrary data there.

In case I substitution gives exactly \(P=Y^*Y+X^*RX\), with right side \(e+X^*Kr-X^*Rb\).
The real part bounds \(Y^*Y\), giving inverse exponent two by the Haar law.
For \(b\) alone the forcing pairs with \(R^*Xq\).
Both inequalities in (10) follow from contractivity of \(V,V^*\), with the same real part for \(R,R^*\).
Thus the energy controls \(Yq,RXq\) and then \(Rz\) uniformly, also when the energy vanishes.
In case II substitution of \(Xq=r-Rz\) into the residual gives \(Y^*Yq-X^*z=e-X^*r-X^*b\).
The mixed real parts cancel.
With \(b=0\) on the small singular subspace, the energy controls \(\|Yq\|\) by \(C\sqrt t\|(z,q)\|\), and the residual gives the same bound on \(\|X^*z\|\).
Comparison with \(X^*\oplus Y\) yields (3).
With only \(b\) prescribed the forcing pairs with \(Rz\), so (10) bounds \(Rz,Yq\), and the residual bounds \(X^*z\).
In both cases the estimates on the common dense domain pass to the closures of the bounded expressions.
Recovering the unknowns uses at most one inverse of a Haar difference per term, proving (4).
The \(r\)-to-\(z\) corner of the full inverse gives the remaining assertion of (5).

### Assembly and applications

For the inverse tails of C2243 (6), the stage recurrence is bounded by \(\max(2,j+1)\) from an old bound \(j\ge2k\).
At a final call, the computed output retains the preceding bound since the direct residual coefficient \(XA^{-1}\) has exponent at most one.
Only the raw auxiliary may require another power, and it cannot feed the remaining calls of this circuit.
This proves both powers, including \(a=0\).
The square part has the indicated diagonal blocks and any extra residuals add nonnegative pivot logarithms.
Further rows increase the column Gram form.

For (7), \(z=w\zeta,\ K=vw^{-1},\ b=b'w\xi\) give \(z-b-F(Kz-b)\).
The unshifted guard has two simple endpoint poles in its inverse and nonnegative logarithm by C2243 (2).
With separate calls, subtracting the first auxiliary and residual from the second produces the feedback call and leaves the input \(Rz\) for the other.
As a map of all prescribed rows \(Rz\) has exponent at most two by (3) and its bounded dependence on \(b\) alone.
Thus this other auxiliary still has exponent at most three.
The first interval row fits the final circuit, giving exponent four and then the factor of two for the Gram matrix.

In (9) the auxiliary and residual differences yield case II while the guard on \(\xi\) retains its own call.
For the improvement, writing \(W=V_0^l\), commutation with \(x\) gives \(q_2=Wq_1+x^{-1}r_2\).
The identity \(r_1-r_2=(1-V_0)y-(1-W)xq_1\) gives the stated finite sum in the Haar case.
Under the other hypothesis \(e_2-We_1=Ax^{-1}r_2-x^*(V_0y-W\xi)\), since \(W\) also commutes with \(x^*\).
Applying \((x^*)^{-1}\) costs at most two powers in total on the \(r_2\) term.
Each recovery gives a left inverse of exponent at most two.
The preimage of its good spectral subspace loses dimension at most that of the excluded projection by polar decomposition, which suffices for the rectangular bound.

### Sharpness and source scope

The matrix-valued unitaries \(g,h\) have vanishing nonzero moments, and the original basis gives integral Laurent entries.
In the indicated basis the two eigenvalues of \(A\) near zero angle are \(4,4+4\cos\theta\).
I get \(\det(I-FK)\sim5\theta^2/8\), and the only first-order numerator entry of \((I-FK)^{-1}(I-F)B\) is \(-i\theta/2+O(\theta^3)\) in position \((1,1)\).
The scaled limit therefore acts on \(v_+\) by \(-4i/5\) and survives every fixed power.
The exact residual solutions leave output of order \(|\theta|^{2k}\) against input norm at least \(c|\theta|^{-a}\).
The extra zero-output call adds the factor \(1/(2|1-t|)\) in the auxiliary norm.
One small singular value on each fiber of the resulting arc suffices under the normalized two by two trace, proving both sharpness assertions.

I found the source coverage adequate at the interfaces used.
The HS07 unit records the author edition, Lemmas 2.3–2.4 and Propositions 2.5–2.6 on pp. 3–7, including the summed-trace extension.
I relied on that inspection and checked the local uses of the ring and of the cited Claims.
I did not re-audit external proofs, the full proofs of the input Claims or Task completion.
The original interval and periodic constructions supply equation patterns only.
This finding gives no estimate for their endpoint atoms or for deleting the remaining interval guard.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2249 statement](../../claims/Yin_C_A2249_v1.md#statement) | Both feedback equations, successive systems, sharpness and both applications. |
| [Finding](#finding) | [C2249 argument](../../claims/Yin_C_A2249_v1.md#argument) | Whole proof including residuals, uniform estimates, both recovery alternatives and the integral example. |
| [Finding](#finding) | [C2243](../../claims/Yin_C_A2243_v1.md#decision-reviewed-realized-tests) | Diagonal pair identities, scalar circuits, logarithms and inverse tail rules. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, inversion, multiplicativity and matrix trace normalization. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison in (4). |
| [Finding](#finding) | [C2214](../../claims/Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Shears, elimination and group form of the interval rows. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#an-input-at-one-distance) | Interval pattern and guard locations in (5). |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#a-marker-from-positive-contractions) | Periodic marker pattern in (3). |
