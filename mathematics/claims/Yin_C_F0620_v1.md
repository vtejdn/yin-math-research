---
author: Yin
---

# Disk moments for nested expressions and the role of weak convergence

<a id="statement"></a>
## Three input classes

Fix a square expression \(F\) of order \(m\) in \(g\) selfadjoint letters with arbitrary finite nesting of [rectangular Moore–Penrose inverses](Yin_C_F0619_v1.md#statement).
Use the evaluation on all finite inputs, writing \(\mu_n\) for the eigenvalue probability with mass \(1/(mn)\) per occurrence at size \(n\), and \(\mu\) for the Brown probability at the free standard semicirculars with normalized trace.
Write \(U_\lambda(w)=\int\log|w-z|\,d\lambda(z)\) and \(D_a=\{|w|<a\}\).
Consider [ordinary disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes)
\[
       \mathbb E\|U_{\mu_n}-U_\mu\|_{L^q(D_a)}^r\to0,
           \qquad 1\le q<\infty,\quad 0<r<\infty,\quad a>0.             \tag{1}
\]
Use any coupling across sizes and three choices of input class.

* Use the fixed centered finite-variance laws of the nested theorem.
* Use the [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) with bounded average raw diagonal second moment in each color.
* Use the same arrays under (L-off), (D-trunc) with no further requirement in the unrestricted case.
  More generally fix a semialgebraic set \(\mathcal A\subseteq\mathbb R^g\) containing zero and impose
\[
           \frac1n\sum_i\mathbb E\operatorname{dist}
                  \big((W_{j,ii})_{j=1}^g,\mathcal A\big)^2\to0
\]
  in the normalized coordinates.
  The unrestricted case is \(\mathcal A=\mathbb R^g\).

For the first two classes put \(\mathcal A=\{0\}\) in the following deterministic test.
For the third use the indicated set.
We require
\[
       \sup_{\substack{X=A+Y\\ \max_j\|Y_j\|<t}}\rho(F(X))
                           <\infty\qquad\text{for each }t>0,           \tag{2}
\]
over all finite Hermitian tuples, with \(A\) commuting and its joint values in \(\mathcal A\).
Here \(\rho\) denotes spectral radius, and operator norms are used for the inputs.
This is the [finite test on every rank stratum](Yin_C_F0615_v1.md#statement).
When it holds, take the least exponent \(\gamma\ge0\) in the corresponding polynomial radius bound.

For each choice of class the following are equivalent.

1. For some \(q,r\) in the stated ranges, (1) holds on **every disk** for all inputs in the class.
2. The same holds for all the indicated \(q,r\).
3. Condition (2) holds and for all inputs in the class \(\mu_n\Rightarrow\mu\) in probability.

For fixed laws weak convergence already holds almost surely, and even (1) on one disk for one pair as a universal guarantee is equivalent to (2).
For the other classes the equivalence leaves the weak question separate.
When (2) holds for a class, on **each** of its arrays weak convergence in probability is equivalent to (1) for all parameters, and almost sure weak convergence is equivalent to almost sure convergence in all the ordinary disk norms.
These equivalences use disk convergence on all disks.
Neither implication requires a lower bound on the probability of avoiding singularities.

<a id="tests"></a>
## Continuous tests

Under (2) the target has compact support.
On each array with weak convergence in probability take a continuous nonnegative nondecreasing envelope \(b\) on \([0,\infty)\), continuous real \(f\) with \(|f(z)|\le C_f(1+b(|z|))\), and \(I_n(f)=\int f\,d(\mu_n-\mu)\).
For \(\gamma>0\) the following bounds suffice.

| Conclusion | Fixed laws | Either array class |
| --- | --- | --- |
| \(I_n(f)\to0\) almost surely for the class on one event, assuming almost sure weak convergence | \(b(t)=O(t^{1/\gamma})\) | \(\displaystyle\int_1^\infty b(t)^2t^{-1-2/\gamma}\,dt<\infty\) |
| Convergence in probability or against the mean probabilities | \(b(t)=O(t^{2/\gamma})\) | \(b(t)=O(t^{2/\gamma})\) |
| \(\mathbb E\lvert I_n(f)\rvert^r\to0\) at \(r>0\) | \(b(t)^{\max(1,r)}=O(t^{2/\gamma})\) | \(b(t)^{\max(1,r)}=O(t^{2/\gamma})\) |

For \(\gamma=0\) these conclusions hold for every continuous \(f\) without growth restrictions.
For positive exponents these bounds are sharp uniformly by exponent for the first two classes and for the unrestricted third class with at least two colors.
They need not be best for any given \(F\).
In particular every finite power of the positive logarithm is admissible under (2) and the respective weak hypothesis.

<a id="argument"></a>
## Reduction to a single rectangular inverse

The [graph equations](Yin_C_F0619_v1.md#argument) write \(F(X)=C_* A_*(X)^\dagger B_*(X)\) on every finite tuple, including all singular inputs.
Apply the [commuting part estimate](Yin_C_F0618_v1.md#statement) with \(D=0,\ C=-C_*,\ Q=A_*,\ B=B_*\) and the given \(\mathcal A\).
The finite spectral exponent is that of \(F\) since the two formulas agree on the entire finite domain.
Thus under (2) for every \(X=A+Y\) in the test the empirical probability \(\nu_X\) of \(F(X)\) satisfies
\[
  \int\log^+\frac{|z|}{C_1 u^\gamma}\,d\nu_X(z)
          \le\frac{C_2}{mn}\sum_{j,l}\log^+
                        \frac{s_l(Y_j)}u\qquad(u\ge1).                 \tag{3}
\]
The graph equations concern finite ranks alone.
The free target remains that of the original expression.

For compactness of the target choose bounded fair sign raw upper laws, with zero diagonals, in the fixed-law theorem.
The [bounded entry estimate](Yin_C_F0581_v1.md#edge) gives almost sure eventual boundedness of the input operator norms, by a unit sphere net and summable tails for each color.
Using \(A=0\) in (2) bounds the eigenvalues on these sizes.
The [all-size weak limit](Yin_C_F0619_v1.md#plane) for this auxiliary example gives the claimed free support.
If \(\gamma=0\) the uniform bound on the entire finite domain suffices.

<a id="transfer"></a>
## Transfer on each input sequence

For the first two models use \(A=0\).
For the third use the [residual diagonal choice](Yin_C_F0613_v1.md#transfer).
In each site choose the first member of a countable dense subset of \(\mathcal A\) within the distance plus \(1/n\) of the actual diagonal vector.
The resulting \(A\) is diagonal, the residual \(Y\) has unchanged strict upper entries, and
\[
                      \frac1n\sum_i\mathbb E|Y_{j,ii}|^2=o(1).
\]
The same estimate holds in the first two models since the sum without \(1/n\) is bounded.
In each color the residual diagonal entries are independent across sites and independent of all strict uppers.

Apply the [convex comparison](Yin_C_F0593_v1.md#transfer) to (3) at \(u=e^t\) when \(\gamma>0\).
It transfers the excess above \(t\) of any increasing convex function of the positive input log singular values to the excess in \(\gamma^{-1}\log^+(|z|/C_1)\), with the corresponding constant factor.
For example apply the comparison to \(y\mapsto (G(y)-G(t))_+\).
The [bounds on the residual singular lists](Yin_C_F0613_v1.md#transfer) require exactly the within-color independence, upper Lindeberg condition and residual second moment just checked.
They give the mean \(2/\gamma\) tails and, on arrays, almost sure tails for the displayed integral condition by the dyadic majorant.
The [fixed-law first power](Yin_C_F0393_v1.md#paths) also gives the almost sure \(1/\gamma\) tail for fixed laws.
Hence, given weak convergence in probability, continuous cutoffs give convergence in probability, in absolute mean and against the mean probabilities in the second row.
Indeed the bounded errors for each cutoff converge to zero in probability, hence in all finite positive moments.
For the third row use Jensen on the tails when \(r\ge1\) and convergence in absolute mean when \(r<1\).
With almost sure weak convergence, the almost sure tail events give the first row.
For \(\gamma=0\) use the compact bound in all cases.

The [centered kernel](Yin_C_F0510_v1.md#centering) gives a bounded continuous map \(y\mapsto \log|\cdot-y|-\log^+|y|\) from the plane into \(L^q(D_a)\), tending to zero at infinity.
Consequently weak convergence in probability gives convergence in probability of the centered potentials in this norm and, by uniform boundedness, convergence of their errors in every positive finite moment.
One may apply the deterministic assertion on almost surely converging subsubsequences of each subsequence.
The scalar integrals of \(\log^+|y|\) converge in all such moments by the preceding estimates.
This proves (1), and the same argument gives the pathwise assertion under almost sure weak convergence.
Use countably many integer disk radii, integer norm exponents and integer log powers for simultaneous assertions.

Conversely, from (1) at fixed \(q,r\) on every disk take from each subsequence a further subsequence with almost sure convergence in norm on all positive integer disks by Markov's inequality and diagonal selection with summable errors.
The distributional Laplacian gives vague convergence there.
Since \(\mu\) is a probability this gives weak convergence, proving weak convergence in probability on the original sequence.
The direct pathwise implication also holds.

<a id="necessity"></a>
## Failure of the radius test

In the first two classes, use the [atomic witness argument](Yin_C_F0616_v1.md#atoms).
That argument needs a bounded sequence at one size with unbounded output eigenvalues, the direct sum property of the expression and a finite free positive log moment.
The first follows from failure of the finite test, the second by the operation rules including the singular bases, and the third from the nested theorem.
Thus a common pair of fixed centered atomic upper and diagonal laws with every positive moment finite makes every disk error moment infinite at every sufficiently large size.
For any prescribed unbounded envelope \(b\) one can simultaneously force the infinities in (2) of that witness result for all logarithmic powers and \(b\).
In particular even one universal disk moment on one disk forces (2).

For the third class suppose there is a size \(d\) at which some fixed bound \(t\) on the perturbations allows unbounded output eigenvalues.
This follows again by the finite test.
Simultaneous diagonalization of the commuting part preserves eigenvalues of \(F\) since all its operations commute with common unitary conjugation on the sites.
Thus each normalized strict upper coordinate has modulus less than \(t\), and each diagonal vector is within \(\sqrt g\,t\) of \(\mathcal A\).
As in the [deterministic diagonal construction](Yin_C_F0613_v1.md#necessity), for each \(n\ge d\) take one witness with eigenvalue \(z_n\) satisfying \(\min(\log^+|z_n|,b(|z_n|))>\exp(n^5)\).
Pad by zero and take the normalized diagonals of that tuple deterministically.
Only \(d\) sites can have nonzero diagonal data, so both diagonal conditions hold.

Give each prescribed strict upper coordinate in raw units, and its negative, an atom of weight \(\epsilon 2^{-n}/n^4\) each in one common upper law over all colors and sizes.
The total weights and the second moment can be made smaller than \(1/2\) by choosing \(\epsilon>0\) small, since at most \(gn^2\) coordinates have to be prescribed at \(n\), of modulus at most \(t\sqrt n\).
Complete by a symmetric pair of atoms to make the second absolute moment one.
The fixed independent upper draws satisfy (L-off).
The event of hitting every prescribed value at size \(n\) has probability at least \(\exp(-C n^3)\) eventually.
On this event the eigenvalue persists and the positive log moment of the finite measure is at least \(\exp(n^5)/(mn)\).
The centered kernel bound, the reverse triangle inequality and finiteness of the free log moment give divergence to infinity in (1) for every \(a,q,r\).
The same lower bound with \(b\), or with exponent \(\alpha n^5\) for the \(\alpha\)-th log power, gives divergence of every positive moment of those finite test integrals.
This proves necessity in all three classes.

<a id="sharpness"></a>
## Scope of sharpness

For the first two classes use the [cyclic power realizations](Yin_C_F0593_v1.md#transfer).
For the unrestricted third class use the [two-color realizations](Yin_C_F0613_v1.md#sharpness) and their [many-site and pathwise examples](Yin_C_F0613_v1.md#many).
These have everywhere invertible finite denominators and boundedly invertible free denominators, so every indicated output and the exponent agree for the present prescription.
They have almost sure weak convergence by the [exact array theorem](Yin_C_F0592_v1.md#statement).
Thus the sharpness examples obey the weak hypotheses of the table.
The equivalences above do not establish weak convergence for general nested expressions on singular arrays.

## Current assessment

[Selected decision](#decision-classes-reviewed)

## Assessment history

### Decision classes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:30 |
| status | open |
| reason | The transfers and atomic failures with three different sets of hypotheses, and the precise role of the weak question, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Universal disk moments in three input classes and their equivalences on individual arrays under the deterministic condition. |
| argument | [Reduction](#argument) | Whole proof starting with one rectangular graph system and the compact free support. |
| support | [Tests](#tests) | Growth envelopes under the indicated weak hypotheses. |
| support | [Transfer](#transfer) | Centered kernels, singular lists and the reverse implication from disk convergence. |
| support | [Necessity](#necessity) | Fixed common atoms and deterministic array witnesses. |
| support | [Sharpness](#sharpness) | Scope and examples for the rows of the table. |
| dependency | [rectangular Moore–Penrose inverses](Yin_C_F0619_v1.md#statement) | Full fixed-law theorem, evaluation, positive log moment and input convention. |
| support | [ordinary disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question on uncentered disk moments. |
| support | [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular array model with the two qualitative conditions. |
| dependency | [finite test on every rank stratum](Yin_C_F0615_v1.md#statement) | Finite bound and exponent on all strata of the chosen expression. |
| dependency | [graph equations](Yin_C_F0619_v1.md#argument) | A single rectangular inverse valid at each tuple for every nested expression. |
| dependency | [commuting part estimate](Yin_C_F0618_v1.md#statement) | The deterministic tail inequality with the same perturbation norm and joint set. |
| dependency | [bounded entry estimate](Yin_C_F0581_v1.md#edge) | Bounded sign input norms for an auxiliary example. |
| dependency | [all-size weak limit](Yin_C_F0619_v1.md#plane) | Compact target support from a bounded auxiliary example. |
| dependency | [bounds on the residual singular lists](Yin_C_F0613_v1.md#transfer) | Independence of residuals and mean and pathwise estimates for the lists. |
| dependency | [cyclic power realizations](Yin_C_F0593_v1.md#transfer) | Convex comparison and sharpness by exponent via cyclic powers. |
| dependency | [fixed-law first power](Yin_C_F0393_v1.md#paths) | First powers of individual singular lists on fixed-law paths. |
| dependency | [centered kernel](Yin_C_F0510_v1.md#centering) | Continuity after subtraction, weak limit and the converse. |
| dependency | [atomic witness argument](Yin_C_F0616_v1.md#atoms) | Common atomic laws for a finite witness including singular inputs. |
| dependency | [deterministic diagonal construction](Yin_C_F0613_v1.md#necessity) | One witness at each size padded by zeros with bounded distance to the chosen set. |
| dependency | [two-color realizations](Yin_C_F0613_v1.md#sharpness) | Sharpness in the unrestricted commuting case. |
| dependency | [many-site and pathwise examples](Yin_C_F0613_v1.md#many) | Sparse examples in mean and almost surely including the integral threshold. |
| dependency | [exact array theorem](Yin_C_F0592_v1.md#statement) | Weak guarantee for the everywhere exact examples. |

### Decision classes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:35 |
| status | proved |
| reason | The independent review verifies the universal equivalences for the three classes, including the necessity constructions on atoms, and the sharpness of the test bounds by exponent. The all-rank radius test separates ordinary moments from the remaining weak question on arrays. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | Universal disk moments in three input classes and their equivalences on individual arrays under the deterministic condition. |
| argument | [Reduction](#argument) | Whole proof starting with one rectangular graph system and the compact free support. |
| support | [Tests](#tests) | Growth envelopes under the indicated weak hypotheses. |
| support | [Transfer](#transfer) | Centered kernels, singular lists and the reverse implication from disk convergence. |
| support | [Necessity](#necessity) | Fixed common atoms and deterministic array witnesses. |
| support | [Sharpness](#sharpness) | Scope and examples for the rows of the table. |
| dependency | [rectangular Moore–Penrose inverses](Yin_C_F0619_v1.md#statement) | Full fixed-law theorem, evaluation, positive log moment and input convention. |
| support | [ordinary disk moments](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question on uncentered disk moments. |
| support | [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular array model with the two qualitative conditions. |
| dependency | [finite test on every rank stratum](Yin_C_F0615_v1.md#statement) | Finite bound and exponent on all strata of the chosen expression. |
| dependency | [graph equations](Yin_C_F0619_v1.md#argument) | A single rectangular inverse valid at each tuple for every nested expression. |
| dependency | [commuting part estimate](Yin_C_F0618_v1.md#statement) | The deterministic tail inequality with the same perturbation norm and joint set. |
| dependency | [bounded entry estimate](Yin_C_F0581_v1.md#edge) | Bounded sign input norms for an auxiliary example. |
| dependency | [all-size weak limit](Yin_C_F0619_v1.md#plane) | Compact target support from a bounded auxiliary example. |
| dependency | [bounds on the residual singular lists](Yin_C_F0613_v1.md#transfer) | Independence of residuals and mean and pathwise estimates for the lists. |
| dependency | [cyclic power realizations](Yin_C_F0593_v1.md#transfer) | Convex comparison and sharpness by exponent via cyclic powers. |
| dependency | [fixed-law first power](Yin_C_F0393_v1.md#paths) | First powers of individual singular lists on fixed-law paths. |
| dependency | [centered kernel](Yin_C_F0510_v1.md#centering) | Continuity after subtraction, weak limit and the converse. |
| dependency | [atomic witness argument](Yin_C_F0616_v1.md#atoms) | Common atomic laws for a finite witness including singular inputs. |
| dependency | [deterministic diagonal construction](Yin_C_F0613_v1.md#necessity) | One witness at each size padded by zeros with bounded distance to the chosen set. |
| dependency | [two-color realizations](Yin_C_F0613_v1.md#sharpness) | Sharpness in the unrestricted commuting case. |
| dependency | [many-site and pathwise examples](Yin_C_F0613_v1.md#many) | Sparse examples in mean and almost surely including the integral threshold. |
| dependency | [exact array theorem](Yin_C_F0592_v1.md#statement) | Weak guarantee for the everywhere exact examples. |
| review | [Independent review](../audits/reviews/Yin_R_F0624_v1.md#finding) | Independent review of nested disk moments and growth classes with the separate weak convergence hypothesis on arrays. |
