---
author: Yin
---

# Coefficient cancellation in the remaining cyclic Laurent band

## Question and fixed inputs

For the actual triangle group, let \(D=P(c)+W\), where \(P\) is a finite complex Laurent polynomial and \(W\) is an arbitrary complex combination of the twelve transverse letters.
The continuing question is whether
\[
                  \operatorname{ad}_D^3(D^*)=0
                    \quad\Longrightarrow\quad [D,D^*]=0
\]
holds throughout this family.
The accepted [large-degree theorem](../claims/Yin_C_A0095_v9.md#decision-reviewed-large-cyclic-degree) resolves every input whose maximum absolute cyclic exponent is at least nine.
The [full-generator theorem](../claims/Yin_C_A0095_v8.md#decision-reviewed-full-generator-span) resolves degree at most one, since adding a scalar changes neither commutator.
Thus the remaining absolute cyclic degrees are two through eight.
This restriction is a proved reduction of the original arbitrary-Laurent family, not an assumed support cutoff.

The complete two-transverse input, free Laurent components and signed-letter rules are fixed in [C374 v1](../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation).
The complete three-transverse return classification is now organized in [C374 v3](../claims/Yin_C_A0374_v3.md#statement), including every integer parameter, all finite target coordinates and genuine all-integer families.
Its actual assessment and the scope of its reviews belong to that fixed material.
The earlier bounded-pass and exact-entry programs remain at their [J home](../computations/programs/Yin_J_A0005/readme.md#exact-rational-entry-resolution-of-the-e3-affine-classes); the completed classification proof is no longer duplicated in this draft.

## The full equation for the coefficient calculation

Use \(P^\#(z)=\sum_n\overline{P_n}z^{-n}\), \(H_1=[P,W^*]+[W,P^*]\), \(H_2=[W,W^*]\), \(\mathcal P=\operatorname{ad}_P\), and \(\mathcal W=\operatorname{ad}_W\).
The [fixed expansion and six component formulas](../claims/Yin_C_A0095_v9.md#the-projected-commutator-equation) give
\[
\begin{split}
 E&=E_1+E_2+E_3+E_4,\\
 E_1&=\mathcal P^2H_1,\\
 E_2&=\mathcal P^2H_2+(\mathcal P\mathcal W+\mathcal W\mathcal P)H_1,\\
 E_3&=(\mathcal P\mathcal W+\mathcal W\mathcal P)H_2+\mathcal W^2H_1,\\
 E_4&=\mathcal W^2H_2.
\end{split}
\]
The subscripts count transverse factors before collection, not an actual group grading.
For the component \(CtC\cong\mathbb C[x^{\pm1},y^{\pm1}]\),
\[
 (E_1)_t=(P(x)-P(y))^2
       \bigl((P(x)-P(y))v_t-(P^\#(x)-P^\#(y))w_t\bigr),
\]
with \(w_t,v_t\) given in the fixed six-row table.
The full equation allows cancellations between all four projected summands.

## Internal products must be formed before extraction

Let \(\Pi\) project coefficients onto the union of the cyclic and single-transverse double cosets.
It commutes with external left and right Laurent multipliers.
For transverse letters \(p,q\),
\[
              \Pi(pF(c)q)=\sum_{n=-2}^{2}F_n\,\Pi(pc^nq).
\]
In the exact expansion of \(E_2\), the possible internal factors belong to
\[
                       1,\quad P,\quad P^\#,\quad P^2,\quad PP^\#.
\]
One must form each internal product before taking these five coefficients.
For example \((PP^\#)_0=\sum_n|P_n|^2\), and \((P^2)_0\) includes products of opposite exponents throughout the current band.
The external Laurent factors remain intact.
The sharp internal cutoff does not truncate \(P\) itself or replace its genuine adjoint by an independent vector.

For \(E_3\), keep the actual coordinates of every returned \(pc^nqr\) and inverse-placement word.
In particular, cyclic adjacent products give all-integer returns; they are not discarded as high-degree terms.
The fixed four-transverse array \(E_4=\operatorname{ad}_W^3(W^*)\) is not zero merely because the full equation is zero.
The known normality theorem for \(W\) applies only if that separate cubic equation has actually been established.

## Next discriminating calculation

First combine the exact return coordinates with the original coefficient sums and inspect whether the coarse degree bounds in C95 v9 can be sharpened enough to peel another part of the remaining band.
Keep cancellations, zeros and both cyclic exponent directions.
If a finite coefficient certificate is needed, its support is now justified by the degree theorem; it must still imply the genuine complex-adjoint conclusion and retain all failures of any stronger independent-variable test.
A growing word ball, a successful numerical sample, or a failed individual square multiplier would not decide that implication.

Even full normality on this Laurent family would leave arbitrary finite supports in the triangle group and the original all-group domain conjecture open.
The present continuing work concerns coefficient cancellation in the stated residual band, not a claim of A0002 completion.
