---
author: Yin
---

# Independent review of the three heights, the endpoint and lifts of collected terms

## Finding

At 2026-12-26T04:58 UTC I found that the [C1908 v1 submission](../../claims/Yin_C_A1908_v1.md#decision-initial) of 2026-12-26T04:56 UTC proves the entire statement, including (2) at zero, (3)–(5), (7) and the example.
I reviewed the proof for Yin in an isolated agent context and took no part in its development or repair.
I received the fixed input and scope without drafts, development discussions, defenses or prior verdicts on C1908.
I formed my findings from the statement, argument, relevant Task contracts and mathematical inputs before consulting the five selected dependency decisions and their review findings.

### The path and its kernel

Write \(r'=trt^{-1}\).
Conjugation by \(t\) sends a character projection with signs \((a_0,b_0)\) on \(r,r'\) to the projection with signs \((a_0 b_0,a_0)\) since \(t^{-1}rt=rr'\).
Thus the cycle starts with \((-,+),(-,-),(+,-)\), leaving \((+,+)\) fixed.
Orthogonality gives \(e_{ij}e_{kl}=\delta_{jk}e_{il}\), and \(p=e_0+e_1\) gives \(pt^{-1}=e_{01}+e_{12}\).
The terms at heights \(-1,1\) have distinct supports within each height because \(r\ne1\).
The independent \(J\) factor gives trace \(\tau/4\) on each diagonal copy and zero on the off-diagonal copies.
The summands of \(\Pi\) are orthogonal projections of traces \(\tau(P)/4\) and \((1-\tau(Q))/4\), giving the asserted masses.
The phrase “two nonzero components” is imprecise at \(P=Q=0\) and \(P=Q=1\), where one summand vanishes.
The proof uses only orthogonality and the sum of the traces.

On the three copies, expanding the squared differences in the stated form gives (6) at one.
At zero the characteristic polynomial in the shifted variable \(z\) is \(z(z^2-2)\).
Interpolation gives the lower bound on this corner and \(H_\alpha=2\) on \(e_*\).
The form of \(C\) is \(\|(1-P)x\|^2+\|QPx\|^2\), so its kernel is \(\operatorname{ran}P\cap\ker Q\).
The isometry \(x\mapsto(x,x,x)/\sqrt3\) maps that space onto the whole kernel of \(B_1\).
This yields the projection with entries \(E_0/3\), the nullity factor \(1/4\) and the forward construction of that projection from \(E_0\in D_J\).
Subgroup inclusion preserves affiliated inverses by right coset decomposition.

In the reverse direction, \(3e_0p_{\ker H}e_0=E_0e_0\).
The subgroup \(J\times\langle t^3\rangle\) is normal of index twelve since the action has order three.
In the finite coset representation the first column has entries in the subgroup division closure by Gram inversion of matrices over that closure, as in [C1900](../../claims/Yin_C_A1900_v1.md#a-minimal-set-of-cosets) and [R1864](Yin_R_A1864_v1.md#finding).
This calculation precedes any coverage hypothesis.
Only the identity of \(F\) contributes to the identity block, giving \(E_0/4\).
Fourier transformation in \(t^3\) specializes every inverse of a fixed rational expression on a common conull set for the countable base \(J\).
The value is constant here, giving \(E_0\in D_J\) by [C132](../../claims/Yin_C_A0132_v1.md#argument) at [R166's scope](Yin_R_A0166_v1.md#maximal-rank-fibers).

For \(0<u<1\), the spectral space of \(C\) for \([0,u]\) lies in the range of \(P\) since \(C=1\) on \(1-P\).
The same isometry gives form value \(\|Qx\|^2/3=\langle Cx,x\rangle/3\).
The projection to \([0,u/3]\) for \(B_1\) is injective on the image since every nonzero vector supported strictly above \(u/3\) has larger Rayleigh quotient.
The polar partial isometry gives the trace inequality including zero.
Removing the matched kernels and using the corner trace gives (4), also for atoms at the upper cutoffs.

### The two logarithms

Put \(h=2+s\), \(R_0=1-Q\) and \(\rho=\tau(P)\).
The tridiagonal determinant is \(h^3-2h\), and the endpoint cofactors are \(h^2-1\) on the diagonal and \(1\) across the path.
For \(s>0\), \(a-\alpha=h(h^2-\alpha h-2)>0\).
The two Schur eliminations using \(L_0\) are valid since \(B_\alpha+sI\ge sI\) and the other original pivot is the identity.
One can pad the endpoint spaces by the identity on their complements throughout.
This keeps the summed logarithm unchanged and applies the shear and product rules in [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) checked in [R456](Yin_R_A0456_v1.md#finding), including for a zero endpoint space.

The compression of the scalar inverse contributes the factor \(1/f_3\) on a space of trace \(\rho+(1-\rho)=1\), cancelling \(\log f_3\).
After removing that factor, the pivot \(aR_0\) leaves the complement
\[
 aP-\alpha^2 P R_0 P/a
   =\big((a^2-\alpha^2)P+\alpha^2PQP\big)/a .
\]
The two scalar powers give \((1-2\rho)\log a\).
Extending the numerator to \((a^2-\alpha^2)+\alpha^2 C\) adds \(2(1-\rho)\log a\), leaving the correction \(-\log a\) in (2).
The remaining character supplies \(\log h\).

As \(s\downarrow0\), \(a\) decreases to \(4-3\alpha\ge1\) since \(3h^2-2-2\alpha h>0\).
Both operator logarithms thus decrease with a common finite upper bound for \(0<s\le1\).
At \(\alpha=1\), \(a=1+6s+5s^2+s^3\), so the kernel term remaining after subtraction of \(\nu(C)\log s\) is \(\nu(C)\log((a^2-1)/s)\to\nu(C)\log12\).
The matched subtraction on the left removes the entire kernel term.
Monotone convergence after subtracting from the upper bound applies separately on the positive spectra, even if the limiting logarithms diverge.

### Lifts

The composite height maps onto \(\mathbb Z\) and splits by the inverse of the chosen preimage of \(t^{-1}\).
Right multiplication by this inverse leaves the singular law unchanged and makes the constant term \((w-1)/2\), with \(w\) in the height kernel mapping to \(r\).
Torsion-freeness suffices for \(w\) to have infinite order.
The cyclic trace law is Haar and \(\log|1-z|\) is integrable by its logarithmic singularity.
Its mean is zero since \(1-z^2=(1-z)(1+z)\) and both squaring and rotation by \(-1\) preserve Haar measure.
Thus the constant term has full logarithm \(-\log2\) and is a unit of the logarithmic ring.
All higher coefficients are bounded in the height kernel.
Inequality (2) of C513 applies without an indicability assumption on this kernel or relations between the chosen lifts.
It gives (5) and injectivity, and reversing the height uses the positive pair whose ratio maps to \(trt^{-1}\).
Scaling by \(q\) adds \(\log q\) to the full logarithm.

### The matrix and the example

I checked the construction against [C1907](../../claims/Yin_C_A1907_v1.md#writing-a-contraction-as-a-corner) and [R1872](Yin_R_A1872_v1.md#finding).
Write \(I_1,I_2\) for the first two coordinate inclusions of width \(k\) in its matrix corner and \(P_i=I_iI_i^*\).
There \(R=P_2\), \(SRS=P_1\), \(P_{\rm old}=P_1+P_2\) and \(I_2^*BI_2=0\).
Hence \(P_2BP_2BP_2=0\), and
\[
 I_2^*BP_1BI_2=(X^*/\lambda)(X/\lambda).
\]
Off the corner \(US\) acts identically and \(R\le P_{\rm old}\).
The new \(Q\) is a unitary conjugate of \(R\), and the resulting \(C\) agrees everywhere with C1907.
The trace on this copy is \(\mathrm t/D\) for the summed matrix trace \(\mathrm t\).
This gives \(D\nu(C)=\nu(X)\) and \(D\mathcal P(C)=2\mathcal P(X)-2(k-\nu(X))\log\lambda\), including \(X=0\).
The kernel copy and the two directions of recovery in C1907 apply unchanged.
Substituting in (3) proves (7).
For torsion-free \(G\) the quotient by \(E\times F\) is \(G\times\mathbb Z^2\), and \(E\times F\) itself has order \(4D\).

For integral input, the \(m\) signed monomial blocks averaged in each block of \(B\) give coefficient norm at most one per row and column of that block.
Each full row and column therefore costs at most \(m\), with denominator \(m\).
Thus \(Q-P=\Phi(BP_1B-P_2)\) costs at most \(k(m^2+1)\) since each of the \(k\) outer products costs at most \(m^2\).
Taking the matrix copy once gives denominator \(Dm^2\).
The fixed part \(e_2+(p-d)P\) of \(\Pi\) costs at most two and \(e_2(Q-P)\) costs at most \(k(m^2+1)\).
The scalar and the two shifts cost at most four together.
The denominator \(4Dm^2\) clears the result since \(4\mid D\) and \(P\) has denominator four.
At fixed size and row and column bound the slope of \(\mathcal P(X)\) is \(1/(2D)\), and scaling adds only \((1-\nu(H))\log q\).

The unconditional [C1114 input](../../claims/Yin_C_A1114_v1.md#statement) checked in [R1068](Yin_R_A1068_v1.md#finding) is a positive injective integral scalar and satisfies C1114 (1) for every sufficiently large real parameter.
Taking \(u=e^{-2v}/\lambda^2<1\) in (4) and using \(qu/3\le e^{-v}\) for large \(v\) gives
\[
 \tau\mathbf1_{(0,e^{-v}]}(qH)
 \ \ge\ \tfrac14\tau\mathbf1_{(0,u]}(C)
 \ =\ \tfrac1{4D}\tau\mathbf1_{(0,e^{-v}]}(X)
 \ \ge\ \tfrac{a_0}{4D} v^{-1+10^{-10}} .
\]
Here \(a_0>0\) is the input constant.
Integration in \(v\) gives the divergent negative logarithmic moment, and (7) gives injectivity.
Both additional factors have finite presentations from their finite groups and acting generators.
Every finite subgroup projects to groups of exponent dividing two in all factors and therefore has exponent dividing two itself, which implies commutativity.

I found no missing substantive source at the uses above.
I relied on the earlier findings for the unchanged inputs, including the [finite trace determinant rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [embedding preserving torsion orders](../literature/Chi14/readme.md#yin), at their recorded scopes without a new audit of the external proofs.
This finding concerns the specified extensions and individual lifts of collected terms.
It leaves the general torsion-free questions in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../../tasks/Yin_T_A0006_v2.md#contract) undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1908 v1 submission](../../claims/Yin_C_A1908_v1.md#decision-initial) | Fixed proposal and the five selected inputs. |
| [Finding](#finding) | [C1908 v1 statement](../../claims/Yin_C_A1908_v1.md#statement) | All parameters, both logarithms, kernels, spectral inequality, arbitrary collected lifts, matrix tests, bounds and example. |
| [Finding](#finding) | [C1908 v1 argument](../../claims/Yin_C_A1908_v1.md#argument) | Whole proof from the character cycle through the matrix specialization and the divergent tail. |
| [Finding](#finding) | [C1907 v1](../../claims/Yin_C_A1907_v1.md#decision-reviewed-conjugate-involutions) | Coordinate projections, unitary compression, scalar law and recovery, finite normal group, coefficient and denominator bounds. |
| [Finding](#finding) | [C1900 v1](../../claims/Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | Identity block in the finite coset representation over the actual subgroup division closure. |
| [Finding](#finding) | [C132 v1](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Specialization of constant affiliated elements in a central cyclic extension. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full determinant, shears and inequality (2) for the polynomial on the split height group. |
| [Finding](#finding) | [C1114 v1](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional positive injective integral scalar, estimate (1), finite presentation and finite subgroup restriction. |
