---
author: Yin
---

# Common diagonal choices and sample-dependent matrix contractions

<a id="statement"></a>
## Matrix lists specified in successive steps

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [conditional exterior test](Yin_C_F0770_v1.md#statement) permits a contraction depending on the entries in a tested rectangle.
A difficulty is to prescribe the scalar coefficients of a second matrix **before** exposing these same entries.
Here we obtain a deterministic sequence of diagonal corrections, allowing the norms and the distances to diagonal perturbations to be tested on the full sample.
The argument through the successive matrix estimate was obtained by a development agent for Yin on 2026-12-27.
We retain its equation numbers.
We include a simultaneous version for families of diagonal spaces and the [consequence for column signals](#signal).

Condition on any fixed initial data.
Use at most \(C n\) independent finite records, with no bound on their individual support sizes, and ignore outcomes of zero probability.
At each of a fixed number of steps \(l=1,\ldots,s\) prescribe a bounded number of complex \(n\)-square matrices \(D_{lj}\) as functions of the records.
Changing one record changes each of them by rank at most \(C\).
The functions may use the preceding **numerical** choices as explained below.
They are specified without seeing the outcomes.
In particular one record can consist of all remaining independent choices of upper entries with a given smaller endpoint.
Fixed entry masks on these letters and their reflections respect the rank hypothesis.

Start at \(X_0=I\).
For a common ridge parameter \(\tau>0\), use the [successive minimizations](#successive-choice) below, selecting any minimizer from the laws at each step.
The numerical choices include the coefficients of the centering and the scalar diagonals \(\theta_{\cdot,lj}\).
The matrices \(X_l\) depend on the sampled records.
Assume [the conditional column bound (102)](#successive) at each step with constants uniform in \(n,\tau\), permitted to depend on earlier fixed construction constants.
Require also the [boundedness at fixed size for the rescaled input](#successive-limit) along a sequence \(\tau\downarrow0\).
Neither assumption requires a uniform lower bound on the positive singular values in the input.

Given an arbitrarily small fixed trace loss \(\zeta>0\), the construction gives (103) at each step, with
\(0<X_l\le X_{l-1},\ t_{li}=\mathbb E(X_l)_{ii}\) and \(T_l=\operatorname{diag}t_l\).
Take the ridge limit separately at each size along a subsequence common to all the finitely many outcomes.
Put
\[
  J=\lim X_s^{1/2} T_s^{-1/2},\qquad
  \widetilde A_{lj}=\lim T_s^{1/2}
              (D_{lj}-\operatorname{diag}\theta_{\cdot,lj}),\qquad
  v(c)^2=\mathbb E\big|J\widetilde A(c)\big|_2^2,\qquad
                    |B|_2=\|B\|_{\rm HS}/\sqrt n ,
\]
where \(\widetilde A(c)\) denotes the linear combination with coefficients \(c\).
Then \(v\) is a deterministic seminorm.
We have \(\|J\|\le C_*,\ \mathbb E\|Je_i\|^2=1\) and on every outcome
\[
                      \|J\widetilde A(c)\|\le C_* v(c).
\]
For each prescribed collection of deterministic diagonal spaces of dimension \(o(n)\) and cardinality \(\exp(o(n))\), with failure probability at most \(e^{-c_* n}\) one has simultaneously
\[
     \#\{k:s_k(J(\widetilde A(c)+L))\ge c_* v(c)\}\ge c_* n
\]
for all \(v(c)>0\) and every \(L\) in the union of the spaces.
The spaces can be chosen from the final numerical data before sampling.
There is no bound on \(L\) within them.
A common sufficiently small fixed \(\delta>0\) even allows dimension \(\le\delta n\) and cardinality \(\le e^{\delta n}\).
All constants are fixed for the indicated bounds and loss, with \(n\) sufficiently large.
The assertion is for each prescribed collection and does not take a union over all possible collections.

We prove the single-step estimate first, including its normalization at positive ridge, then extend it without changing earlier numerical choices.
In the single step the symbol \(v\) uses the constant normalization \(\eta^{-1/2}\) in (99).
In (104) and in the conclusions above we use the unscaled normalized Hilbert–Schmidt mean.

<a id="argument"></a>
<a id="mean"></a>
## Choosing the diagonal before exposing the entries

Let \(D_1,\ldots,D_b\) be \(n\)-square matrices depending on at most \(C n\) independent finite records, with \(b,C\) fixed.
Suppose changing any one record changes each \(D_j\) by rank at most \(C\).
In particular one can take a record to be all choices of the strict upper data with a given smaller endpoint.
This works for any fixed entry masks applied to the physical letters and their reflections, since a record then changes one row and one column.
All expectations and probabilities in the proof are conditional on any old data used to prescribe the family and the laws of the records.

Fix \(0<\lambda<1\), \(0<\eta<1/b\).
For any \(\tau>0\) there are deterministic \(t_i>0,\ \theta_{ij}\in\mathbb C\), and a deterministic positive definite \(b\)-square matrix \(G\).
Put \(T=\operatorname{diag}t\), and write
\[
     A_j=D_j-\operatorname{diag}_i\theta_{ij},\qquad
     A(c)=\sum_j c_j A_j,\qquad
     \mathcal B=[A_1\ \cdots\ A_b]\,(G^{1/2}\otimes I_n).
\]
Define, on the full sample,
\[
      X=(I+\lambda T^{-1}+\mathcal B\mathcal B^*)^{-1},\qquad
      K=X^{1/2}.
\]
These choices satisfy
\[
 \begin{split}
     t_i&=\mathbb E X_{ii},&
     \mathbb E(e_i^*X A_j e_i)&=0,\\
      \mathbb E \operatorname{Tr}(I-X)&\le(\lambda+b\eta)n,&
      \|K T^{-1/2}\|&\le \lambda^{-1/2},\\
      \|K A(c)\|&\le\|G^{-1/2}c\|,&
      \mathbb E |K A(c)|_2^2
               &=\eta\|G^{-1/2}c\|^2-\frac{\tau}{n}\|c\|^2 .
 \end{split}                                                       \tag{98}
\]
Here \(|L|_2^2=n^{-1}\operatorname{Tr} L^*L\).
The quotient \(\theta_{ij}=\mathbb E(e_i^* X D_j e_i)/t_i\) uses the **mean** of the weighted diagonal.
For example if \(D_j=\operatorname{diag}f\, Z\), the numerator uses \(\sum_k X_{ik} f_k Z_{ki}\), with the sum inside the expectation.
This formula is linear on the whole prescribed matrix list for the fixed weights \(X\).

Let \(\mathscr L\) be at most \(e^{\delta n}\) deterministic linear spaces of diagonal matrices, each of dimension at most \(\delta n\), with \(\delta>0\) sufficiently small.
For \(\tau=0\) interpret (98) by the limiting procedure below.
With probability at least \(1-\exp(-c_0 n)\), simultaneously for every \(c\) and every \(L\) in the union of \(\mathscr L\), one has
\[
  \#\{k: s_k(K(A(c)+L))\ge c_0 v(c)\}\ge c_0 n,\qquad
           v(c)^2=\eta^{-1}\mathbb E|K A(c)|_2^2>0.                 \tag{99}
\]
Here (99) is asserted at the ridge limit \(\tau=0\).
At a positive ridge use the same conclusion on
\(\tau\|c\|^2\le\tfrac12\eta n\|G^{-1/2}c\|^2\).
In all cases \(\|K A(c)\|\le\sqrt2\,v(c)\) in the indicated range.
The constants depend only on \(b,C,\lambda,\eta\).
In particular the spaces can include a separate span of the functions
\(1,q_{\cdot p,j} f_\alpha\)
multiplied by any one prescribed diagonal unitary for each \(p,j\).
There is no bound on the coefficients in these spans, nor a lower bound on their conditioning.
The uncontracted spaces must be known before the independent records.

<a id="mean-choice"></a>
### The stationary identities and the ridge limit

Use the [objective (72) for the diagonal completion](Yin_C_F0771_v1.md#ridge), with a separate \(X\) for each outcome of positive probability, a common \(G\) and common scalars \(\theta_{ij}\).
Replace \(\operatorname{Tr}X-\log\det X\) and the last sum by their expectations and use the term \(\lambda\sum_i\log\mathbb E X_{ii}\) in place of the previous coordinate term.
In full the objective is
\[
  \mathbb E(\operatorname{Tr}X-\log\det X)
     +\lambda\sum_i\log\mathbb E X_{ii}
     -\eta n\log\det G+\tau\operatorname{Tr}G
     +\mathbb E\sum_i\operatorname{Tr}(G A_i^* X A_i)
\]
where in this display \(A_i\) is the matrix of columns \(A_j e_i\) over \(j\).
At fixed \(X,G\) the minimizing diagonal is the quotient just given, by taking the weighted normal equations.
The common invertible \(G\) cancels from these equations.
The reduced objective is continuous, and coercive on the positive definite matrices at this fixed size.
Indeed concavity of the logarithm and Hadamard's inequality give the lower bound
\(\mathbb E(\operatorname{Tr}X-(1-\lambda)\log\det X)\)
for the terms in \(X\) preceding the last sum.
There are finitely many outcomes and each has positive probability.
Differentiation at a minimum in the separate \(X\)'s gives the displayed formula for \(X\).
In the \(G\) variable it gives
\[
       \tau I+\mathbb E\big(\operatorname{Tr}(A_j^*X A_k)\big)_{jk}
                                     =\eta n G^{-1}.
\]
The two matrix equations imply (98) by multiplication and traces, since
\(\mathbb E\operatorname{Tr}(X T^{-1})=n\).

For the limit it suffices to retain \(T,X,\theta\) at each positive ridge, and to use the **Gram form** \(v(c)^2=\eta^{-1}\mathbb E|K A(c)|_2^2\) afterwards.
There is a minor issue at small \(t_i\), since a quotient defining \(\theta_{ij}\) could diverge.
Here is an equivalent formulation avoiding that issue.
Use as raw data the original \(D_j\) and the rescaled completion
\(\widehat\theta_{ij}=\sqrt{t_i}\theta_{ij}\).
Use \(J=K T^{-1/2}\) and
\[
       \widehat A_j=T^{1/2}D_j-\operatorname{diag}\widehat\theta_{\cdot j}.
\]
Thus \(J\widehat A_j=K A_j\).
We have
\[
          |\widehat\theta_{ij}|^2\le\mathbb E\|K D_j e_i\|^2,\qquad
          \|J\|\le\lambda^{-1/2},\qquad
          \mathbb E\|J e_i\|^2=1 .                                  \tag{100}
\]
The first inequality is Cauchy–Schwarz in the weighted columns.
Take a convergent subsequence of \(T,\widehat\theta,J\) at this size on all outcomes.
Use \(K=J T^{1/2}\) in the limit.
The normalized matrices are \(J\widehat A(c)\), and a raw diagonal \(L\) in rescaled coordinates is tested as \(J(\widehat A(c)+L)\).
All estimates involving \(K A\) at zero ridge mean this product \(J\widehat A\), even if some \(t_i=0\).
We prove (99) directly for the rescaled coordinates with any prescribed spaces there.
Taking \(L=T^{1/2}L_0\) gives the original interpretation wherever the unscaled notation makes sense.

<a id="mean-concentration"></a>
### Concentration of the regularized products

For a fixed \(c\) with \(\|G^{-1/2}c\|\le1\) and any deterministic diagonal \(L\) of norm at most one, the normalized traces of
\[
          A(c)^*X A(c),\qquad
           L^* J^*J L,\qquad L^* J^* K A(c)                         \tag{101}
\]
are concentrated at their means within any fixed tolerance \(u>0\), except with probability at most \(6\exp(-c_u n)\) after adjusting the constant.
For the complex trace apply the real estimate separately to its two parts.
The norms are bounded by (98)–(100).
A change in a single record alters each matrix in (101) by bounded rank.
Indeed the difference of the two inverses \(X\) has bounded rank by the resolvent identity, without a lower bound on how small \(T\) can be.
In the last two products use
\(J^*J=T^{-1/2}X T^{-1/2}\)
and \(J^*K=T^{-1/2} X\).
The normalized traces therefore change by at most \(C_1/n\), by bounding the absolute trace by rank times operator norm.
The exponential bound follows by exposing the independent records in order.
The conditional expectation martingale for the normalized trace has increments in intervals of length at most \(C_1/n\).
The log moment generating function of a centered variable in an interval of length \(a\) has value and first derivative zero at the origin and second derivative at most \(a^2/4\), the variance bound under each exponential tilt.
This proves the bound \(\exp(s^2a^2/8)\) on its exponential moment at parameter \(s\).
Multiplication of these bounds and optimization in \(s\) gives the assertion.
The same concentration holds for \(\operatorname{Tr}X/n\).
The means of the middle and last traces in (101) are respectively \(|L|_2^2\) and zero.

The bounded rank differences pass to the limits of the three product matrices in (101) by closedness.
At zero ridge use \(J\widehat A(c)\) in these products for \(v(c)\le1\).
The norm bounds follow from (98) with the ridge term tending to zero at fixed \(c,n\).
There are finitely many outcomes and every coefficient is in a fixed-dimensional space, so identities for all \(c\) follow by taking the limit on the matrices of the forms.
Thus the martingale argument also applies directly at the limit, including for any deterministic choice of diagonal spaces made **after** the limiting numerical data have been obtained.

<a id="mean-unbounded"></a>
### Deleting the large coordinates of a competing diagonal

Normalize \(\|G^{-1/2}c\|=1\) at positive ridge, or \(v(c)=1\) at zero ridge.
Write \(B=J\widehat A(c)\), so \(\|B\|\le1\) and \(\mathbb E|B|_2^2\ge\eta/2\).
For a zero direction of \(v\) at the limit, \(J\widehat A(c)=0\) at every outcome of positive probability.
One can therefore use the quotient by this null space in the normalization.

Fix \(0<\epsilon<\eta/16\) and a large fixed \(M\).
Within the indicated diagonal spaces the sets
\[
                 S(L)=\{i: |L_{ii}|>M\}
\]
have at most \(\exp(O(\delta n\log(2/\delta)))\) possibilities by [the sign bound (S)](Yin_C_F0773_v2.md#signs).
Indeed use real and imaginary coordinates in each space and the degree two inequalities in their squared moduli, allowing the threshold as another variable.
The extra variable for weak signs and the union of the spaces fit the same bound at sufficiently large sizes.
Every exponential concentration rate used here is chosen for the fixed trace tolerances first, and \(\delta\) is chosen sufficiently small afterwards.
Test the middle trace of (101) at the coordinate projections of all these sets.
For \(|S|\ge\epsilon n\) this gives
\[
                    \|J\pi_S\|_{\rm HS}^2\ge |S|/2
\]
simultaneously with exponentially small failure.
Since \(\|J\|\le\lambda^{-1/2}\), this guarantees at least \(c_{\lambda,\epsilon} n\) singular values of \(J\pi_S\) above a fixed positive constant.
On the columns \(S\) of \(J L\) they are multiplied at least by \(M\), by the singular value inequality for right multiplication by an invertible matrix.
Take \(M\) sufficiently large that subtracting the norm-one \(B\) retains the required lower bound.

On the complement of any such \(S\) test the last trace of (101) for the corresponding restricted diagonal space and all its elements of sup norm at most \(M\).
The concentration is uniform by a net of size \(\exp(O(\delta n))\) for any fixed tolerance in this normed space, using the bound on \(\|J\|\).
For the coefficient \(c\) use the same argument on its unit ball for the stated normalization, using the norm bound on \(B\).
For instance a maximal separated set at mesh \(a\) of the real unit ball of a space of dimension \(r\) has size at most \((1+2/a)^r\) by disjoint balls of radius \(a/2\).
The first trace is similarly uniform.
Consequently, if \(|S|<\epsilon n\), then except with exponentially small failure
\[
      |(B+J L)\pi_{S^c}|_2^2
          \ge |B|_2^2-\epsilon
                 -2\left|n^{-1}\operatorname{Tr}
                                 (\pi_{S^c} L^* J^* B)\right|
          \ge\eta/4
\]
by taking the two trace tolerances sufficiently small.
The loss \(\epsilon\) uses \(\|B\|\le1\).
The operator norm on these restricted columns is at most \(1+M/\sqrt\lambda\).
This gives a positive fraction of singular values above a fixed positive threshold.
Restriction of input columns can only decrease each singular value.
Combining the two cases proves (99), by homogeneity.
All statements here permit a choice of \(L\) depending arbitrarily on the fresh records **inside** one of the specified spaces.
No union over the entries of the matrix \(K\) has been taken.

<a id="successive"></a>
## Successive corrections with a common final matrix estimate

The diagonal choice in (98) can be used repeatedly, with new profiles computed from the **old** diagonal choices only.
For instance one can form a new list of entry masks using a preceding diagonal.
We describe the inductive statement precisely because simply recalculating the old diagonals after adjoining the new matrices would not preserve the recurrence.

Fix a number of steps and a bound on the number of matrices at each step.
Use the independent finite records of [the preceding estimate](#mean).
The following numerical choices are conditional on the original old data, even at the last step.
We start with \(X_0=I,\ t_{0i}=1\).
At step \(l\) prescribe a finite bounded-length list \(D_{lj}\) of matrices, possibly using the preceding numerical choices.
The rank change on modifying one record must be bounded uniformly at each step, with the numerical choices held fixed.
Assume also
\[
               \sup_{i,j}\mathbb E\|X_{l-1}^{1/2} D_{lj}e_i\|^2
                          \le C .                                  \tag{102}
\]
One can use a separate fixed \(C\) at each step depending on all previous fixed constants.
The dependence on the preceding choices in (102) is allowed, but the matrices as functions of the records must be specified before those records are sampled.
The letter \(l\) in this section denotes a step.

At ridge \(\tau>0\) the construction supplies
\[
         0<X_l\le X_{l-1},\qquad
         t_{li}=\mathbb E(X_l)_{ii},\qquad T_l=\operatorname{diag}t_l,
           \qquad A_{lj}=D_{lj}-\operatorname{diag}\theta_{\cdot,lj}.
\]
The matrices \(X_l\) depend on the records.
All \(T_l\) and diagonals \(\theta_{\cdot,lj}\) are numerical choices made in advance.
For arbitrarily small fixed total loss \(\zeta\) we can require
\[
 \begin{split}
       \operatorname{Tr}(I-T_l)&\le\zeta n,&
       \|X_l^{1/2}T_l^{-1/2}\|&\le C_l,&
            \max_{i,j}\sqrt{t_{li}}\,|\theta_{i,lj}|&\le C_l
 \end{split}                                                       \tag{103}
\]
with fixed constants allowed to grow through the bounded number of steps.
The small losses at the successive steps can depend on the preceding constants.

Write \(A(c)\) for any combination of the full list of all \(A_{lj}\) through the last step \(s\), and set
\[
            v(c)^2=\mathbb E|X_s^{1/2} A(c)|_2^2.
\]
For the full original coefficient list the following conclusion (104) is at zero ridge, with the rescaled convention below.
At a positive ridge we use the retained directions and the approximation (107).
Then there are fixed \(c_*,C_*>0\) such that
\[
 \begin{split}
        \|X_s^{1/2}A(c)\|&\le C_* v(c)\quad\text{on every outcome},\\
        \#\{k:s_k(X_s^{1/2}(A(c)+L))\ge c_*v(c)\}
                       &\ge c_*n\qquad(v(c)>0)
 \end{split}                                                       \tag{104}
\]
where the second assertion holds with failure probability at most \(\exp(-c_* n)\) simultaneously for all \(c\) and \(L\) in any prescribed union of diagonal spaces with the stated dimension and cardinality bounds.
The spaces can be chosen from the **completed list of numerical choices**.
No union over all possible such collections is claimed.
This assertion is for all sufficiently large \(n\).

<a id="successive-choice"></a>
### Projection on the earlier matrix directions

Use the following inductive description at a positive ridge.
Keep a list \(H_1,\ldots,H_a\) of normalized matrix directions, initially empty.
They have bounded rank changes when one record changes.
Write \(H(u)=\sum u_k H_k\).
With \(X_-=X_{l-1}\), suppose that
\[
    \|X_-^{1/2}H(u)\|\le C_-\|u\|
\]
on every outcome, and that the second assertion of (104) holds for \(X_-,H(u)\) with size \(\|u\|\) in place of \(v(c)\).
This inductive property is for any prescribed collection of diagonal spaces, with constants uniform over the collection subject to the given dimension and cardinality bounds.
For each fixed deterministic choice \(u,L\) it gives, in particular,
\[
         \mathbb E |X_-^{1/2}(H(u)+L)|_2^2\ge c_-\|u\|^2 .          \tag{105}
\]
For (105) use just the span of that \(L\) and take \(n\) sufficiently large.
The assertion holds also for \(L\) of arbitrarily large norm.

Suppress the step in the new matrices \(D_j\).
Use (98) with the following changes to its objective.
Replace \(\mathbb E\operatorname{Tr}X\) by \(\mathbb E\operatorname{Tr}(X_-^{-1}X)\).
Vary also a common matrix \(P\) of scalar coefficients and use residuals
\[
       R_j=D_j-H(Pe_j)-\operatorname{diag}\theta_{\cdot j}
\]
in the last sum.
These \(R_j\) are the residuals for the minimization.
The minimum exists.
For fixed \(X,G\) the last variables minimize a positive quadratic least squares problem in a finite-dimensional image.
The projection is common across the new columns and is independent of \(G\), since \(G\) is invertible.
The image of the earlier directions is independent modulo the diagonals by (105).
The Gram inverse on this fixed image is continuous on the positive definite matrices, and coercivity follows exactly as for (98) since \(X_-^{-1}\ge I\).

Use \(X=X_l,\ T=T_l\) at the minimum.
Write \(\mathcal R=[R_1\ \cdots\ R_b]\,(G^{1/2}\otimes I)\), with \(b\) the current number of new matrices.
The stationary equations are
\[
 \begin{split}
     X&=(X_-^{-1}+\lambda T^{-1}+\mathcal R\mathcal R^*)^{-1},\\
     \mathbb E(e_i^* X R_j e_i)&=0,\qquad
                   \mathbb E\operatorname{Tr}(H_k^* X R_j)=0,\\
     \tau I+\mathbb E(\operatorname{Tr}(R_j^* X R_k))_{jk}
                              &=\eta n G^{-1}.
 \end{split}                                                       \tag{106}
\]
Here \(\lambda,\eta\) are chosen anew at the step.
The inverse \(X^{-1}\) and \(X\) have bounded rank changes since \(X_-^{-1}\) does and all numerical coefficients are common across the outcomes.
The comparison contraction \(V=X^{1/2}X_-^{-1/2}\) satisfies
\[
   \mathbb E \operatorname{Tr}(I-V^*V)\le(\lambda+b\eta)n,\qquad
       \|X^{1/2}T^{-1/2}\|\le\lambda^{-1/2}.
\]
The trace bound follows from (106) as for (98).
It also bounds \(\mathbb E\operatorname{Tr}(X_--X)\), since \(0<X_-\le I\).
This proves the first two estimates of (103) by addition.

The normalized trace of \(V^*V\) is concentrated about its expectation to any fixed precision with exponential failure.
To justify the rank argument here one should avoid a difference of two variable square roots.
Use the similar matrix \(X X_-^{-1}\), or equivalently the generalized eigenvalues of \(X_-^{-1}\) relative to \(X^{-1}\).
They lie in \([0,1]\).
Changing one record changes the positive inertia index of \(X_-^{-1}-t X^{-1}\) by at most a fixed constant for each \(t\), by restricting the quadratic forms to the kernel of the difference.
Integrating these counts over \([0,1]\) gives the bounded change of the trace.
The martingale proof of [the concentration estimate](#mean-concentration) applies.

Choose \(\lambda,\eta\) sufficiently small compared with the earlier singular value count.
With exponentially small failure the number of singular values of \(V\) below \(1/2\) is then less than half that count, by its trace deficit.
It follows that the earlier lower bound survives multiplication by \(V\), with decreased constants.
Indeed on the complement of the right singular directions below \(1/2\), multiplication by \(V\) is bounded below by \(1/2\), and imposing that the image land there costs at most the dimension of those directions.
Thus (105) holds with \(X\) replacing \(X_-\), with another fixed constant.
This applies to each fixed deterministic \(L\), including choices from the new minimization, without an independence assertion between the two contractions.

For a new column the minimizing property and (102) give
\[
       \mathbb E|X^{1/2}R_j|_2^2\le
          \mathbb E|X^{1/2}D_j|_2^2\le C .
\]
Apply the last version of (105) to \(D_j-R_j\).
It gives \(\|P e_j\|\le C_1\), by the triangle inequality in the expected squared norm.
The diagonal normal equation now gives
\[
     t_{li}|\theta_{ij}|^2
          \le\mathbb E\|X^{1/2}(D_j-H(P e_j)) e_i\|^2\le C_2 .
\]
Here (102) bounds the original column and the operator norm bound on \(H\) controls the earlier combination.
This proves all of (103).

<a id="successive-test"></a>
### Adjoining the new directions

On the new coefficient space let \(M\) be the Gram matrix of
\(\mathbb E|X^{1/2}R(w)|_2^2\), where \(R(w)=\sum_j w_j R_j\).
Take an orthonormal eigenbasis and retain the eigenvectors with eigenvalues \(m_j\ge\tau/n\).
Adjoin the corresponding \(R(w_j)/\sqrt{m_j}\) to the list of normalized directions.
For their combination \(N(v)\) the last equation of (106) and the operator bound in (98) give
\[
         \mathbb E |X^{1/2}N(v)|_2^2=\|v\|^2,\qquad
         \|X^{1/2}N(v)\|\le\sqrt{2/\eta}\,\|v\|.
\]
The discarded part of \(R(w)\) has contracted operator norm at most
\(\sqrt{2\tau/(n\eta)}\,\|w\|\) on every outcome.
All normalized directions still have bounded rank changes regardless of the eigenvalues, because their scalar coefficients are deterministic.

We check the lower bound for \(H(u)+N(v)+L\) with size \(\|(u,v)\|\).
If \(\|v\|\le c\|u\|\) for a sufficiently small fixed \(c>0\), use the surviving earlier bound after \(V\) and the last operator bound on \(N(v)\).
In the other case normalize \(\|v\|=1\), so \(\|u\|\) is bounded by a fixed constant.
Use the [large-coordinate argument](#mean-unbounded) on \(T^{1/2}L\), with \(J=X^{1/2}T^{-1/2}\).
The norms of \(X^{1/2}H(u)\) and \(X^{1/2}N(v)\) are now bounded.
If the set of large coordinates has at least a sufficiently small fixed fractional size, the same restriction to those coordinates gives the lower bound by taking \(M\) in that argument sufficiently large.
Otherwise retain the complement \(S^c\).
In the squared normalized Hilbert–Schmidt norm expand only the square of \(X^{1/2}N(v)\) and its cross term with \(X^{1/2}(H(u)+L)\).
The square of the remaining sum is nonnegative.
On the full square the mean cross term with \(H(u)\) vanishes by (106).
It is concentrated by the same rank argument as for (101), since \(H(u)^* X N(v)\) has bounded norm and bounded rank changes.
Restriction away from \(S\) changes that normalized trace and the squared norm of the new term by at most a fixed constant times \(|S|/n\), by the operator bounds.
For the cross term with the diagonal use (101) on the restricted diagonal as before, with \(N(v)\) in place of \(A(c)\).
Its mean vanishes separately on every coordinate by (106).
The same nets apply uniformly to \(u,v\) and the restricted diagonal, even if the earlier and later profiles have extremely different scales.
The two coefficient vectors have bounded dimension, and the extra log cost for the diagonal nets and sets is \(O(\delta n\log(2/\delta))\) for the specified fixed tolerances.
At the bounded number of steps take the minimum of the resulting allowances for \(\delta\).
The constants in the earlier singular counts are independent of any further decrease in \(\delta\).
Taking the tolerances and the fractional size of \(S\) sufficiently small leaves squared normalized Hilbert–Schmidt norm at least \(1/2\) on the retained columns.
The operator norm there is bounded.
This gives the desired singular count and completes the induction.

<a id="successive-limit"></a>
### Returning to the original coefficients

Each \(A_{lj}\) equals its residual in (106) plus a bounded combination of previously retained directions.
Its residual is a bounded combination of the new directions up to the discarded terms just estimated.
Indeed the entries of the unnormalized Gram matrix \(M\) are bounded by (102).
The later contractions only decrease the norm of the discarded terms.
Thus at the end there is a bounded deterministic linear map \(U_\tau\) on the original coefficient list such that
\[
     \|X_s^{1/2}(A(c)-H_{\rm end}(U_\tau c))\|
                          \le C\sqrt{\tau/n}\,\|c\| .                \tag{107}
\]
The number of retained directions may be fixed along a subsequence.
Their contracted operator norms are bounded, and the final lower bound for the retained list, applied with zero diagonal and then averaged, shows that
\[
       c_1\|U_\tau c\|-C\sqrt{\tau/n}\,\|c\|
              \le v(c)\le C_1\|U_\tau c\|+C\sqrt{\tau/n}\,\|c\|.
\]

Take the ridge limit at fixed \(n\) and finitely many outcomes.
Use the old numerical lists with convergent subsequences, as well as \(U_\tau\).
The rescaled raw data are
\[
      J_s=X_s^{1/2} T_s^{-1/2},\qquad
      \widetilde D_{lj}=T_s^{1/2}D_{lj},\qquad
      \widetilde A_{lj}=\widetilde D_{lj}
                   -\operatorname{diag}_i\sqrt{t_{si}}\theta_{i,lj}.
\]
For the limit here assume \(\widetilde D_{lj}\) bounded at the given size along the ridges.
This boundedness is the extra assumption in the statement.
All other displayed quantities are bounded by (103), since \(t_{si}\le t_{li}\).
Use \(J_s\widetilde A(c)\) for \(X_s^{1/2}A(c)\) at the limit and allow an arbitrary deterministic diagonal space in these rescaled coordinates.
The conclusions of (107) and the bounds on the retained list prove (104).
In detail, for any prescribed final rescaled diagonal space use its preimage under \(T_s^{1/2}\) at each positive ridge.
These are deterministic spaces of the same dimensions.
Pass along a subsequence for which the set of successful outcomes for the uniform singular count is fixed, possible since the experiment has finite support at this size.
Then take the limit in the singular values using (107), for each fixed coefficient and rescaled diagonal.
The same fixed set works for all of them.
The numerical limit itself was taken before specifying the diagonal spaces and does not change upon this further subsequence.
The first bound of (104) holds on all outcomes by (107) and the lower bound on \(v(c)\).
This finishes the matrix estimate.

<a id="signal"></a>
## A second signal in the diagonal

Here is a version allowing a unit diagonal change on the right and a separate large set test.
Fix \(\alpha>0\).
Use the same type of prescribed collections of diagonal spaces, each with a prescribed diagonal unitary \(U\).
A space may be repeated with different such matrices, counting each pair in the cardinality.
For \(L\) in its space suppose that
\[
           \#\{i: |L_{ii}|\ge z\}\ge\alpha n,\qquad z\ge0 .
\]
Then there are at least \(c n\) singular values of
\[
                         J(\widetilde A(c')U+L)
\]
above or equal to \(c\max(v(c'),z)\) whenever this maximum is positive.
This holds simultaneously for the collection, the indicated diagonals, thresholds and coefficient vectors, with failure probability at most \(e^{-c n}\).
Here \(c>0\) is fixed, \(0<\alpha\le1\), and \(\delta>0\) can be decreased depending also on \(\alpha\).

Indeed if \(v(c')\ge c_1 z\) for a fixed \(c_1>0\), multiply on the right by \(U^*\) and use (104) with the spaces multiplied by \(U^*\).
For the opposite inequality use the sets \(S\) of indices in the large set test.
The sign count and the normalized trace argument for \(J^*J\) give
\(\|J\pi_S\|_{\rm HS}^2\ge |S|/2\) for all these sets simultaneously with exponentially small failure.
For the latter assertion the bounded rank differences pass to the final Gram matrix by closedness as in (101), since \(X_s\) has bounded rank changes at each positive ridge.
Here the deterministic factor \(T_s^{-1/2}\) multiplying \(X_s\) on both sides at that ridge need not be bounded.
The norm of the resulting Gram matrix is bounded.
Since \(\|J\|\le C_*\), the columns of \(JL\) on \(S\) have a fixed positive fraction of singular values above \(c_2 z\) by the same restriction argument.
The first term has norm at most \(C_* c_1 z\).
Taking \(c_1<c_2/(2 C_*)\) proves the assertion.
An additional change of rank \(r\) on the final product can decrease any of the displayed counts by at most \(r\), by restricting input subspaces to the kernel of that change.

The numerical sizes \(v\) and the raw functions of the records are specified from the laws, before the sampled choices.
The estimate is a probability assertion on the full product.
Use on a fresh rectangle still requires verifying the raw column spans, the restoration bound and the order of the available records in the conditional exterior test.

## Current assessment

[Selected decision](#decision-mean-matrix-reviewed)

## Assessment history

### Decision mean-matrix-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:58 |
| status | open |
| reason | The construction uses numerical choices from the laws at every step and allows outcome-dependent left contractions. The limit at small diagonal weights and the uniform singular counts require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Successive matrix estimate](#statement) | Common prescribed diagonals, small trace loss, a deterministic seminorm and many singular values modulo each prescribed family of competing diagonals. |
| argument | [Single step](#argument) | One numerical choice of diagonals for all outcomes and normalization at positive ridge. |
| argument | [Stationary identities](#mean-choice) | Expected objective, coordinate equations and interpretation when a limiting weight is zero. |
| argument | [Trace concentration](#mean-concentration) | Bounded changes of rank at all scales. |
| argument | [Large coordinates](#mean-unbounded) | Arbitrary diagonal coefficients in the indicated spaces, including exponential family sizes. |
| argument | [Successive steps](#successive) | Dependence of later inputs on earlier numerical choices and uniform bounds. |
| argument | [Projection](#successive-choice) | Normal equations on earlier directions and preservation of their singular counts. |
| argument | [New directions](#successive-test) | Retention and addition of the new signals. |
| argument | [Ridge limit](#successive-limit) | Common rescaling, possibly zero weights and transfer to the original coefficient list. |
| argument | [Two signals](#signal) | Right unitary multipliers and a diagonal large on a prescribed fraction of sites. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| support | [conditional exterior test](Yin_C_F0770_v1.md#statement) | Scope of the intended conditional application only. |
| dependency | [objective (72) for the diagonal completion](Yin_C_F0771_v1.md#ridge) | Objective used as the deterministic starting point. |
| dependency | [the sign bound (S)](Yin_C_F0773_v2.md#signs) | Dimension-dependent sign count including zero to count large-coordinate sets. |

### Decision mean-matrix-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:06 |
| status | proved |
| reason | Independent review verifies the minimizations, finite-record concentration, successive normalization and separate large-coordinate signal. I made the zero-ridge scope of (104) explicit as checked there. No uniform assertion for the full list at positive ridge is used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Successive matrix estimate](#statement) | Common prescribed diagonals, small trace loss, a deterministic seminorm and many singular values modulo each prescribed family of competing diagonals. |
| argument | [Single step](#argument) | One numerical choice of diagonals for all outcomes and normalization at positive ridge. |
| argument | [Stationary identities](#mean-choice) | Expected objective, coordinate equations and interpretation when a limiting weight is zero. |
| argument | [Trace concentration](#mean-concentration) | Bounded changes of rank at all scales. |
| argument | [Large coordinates](#mean-unbounded) | Arbitrary diagonal coefficients in the indicated spaces, including exponential family sizes. |
| argument | [Successive steps](#successive) | Dependence of later inputs on earlier numerical choices and uniform bounds. |
| argument | [Projection](#successive-choice) | Normal equations on earlier directions and preservation of their singular counts. |
| argument | [New directions](#successive-test) | Retention and addition of the new signals. |
| argument | [Ridge limit](#successive-limit) | Common rescaling, possibly zero weights and transfer to the original coefficient list. |
| argument | [Two signals](#signal) | Right unitary multipliers and a diagonal large on a prescribed fraction of sites. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| support | [conditional exterior test](Yin_C_F0770_v1.md#statement) | Scope of the intended conditional application only. |
| dependency | [objective (72) for the diagonal completion](Yin_C_F0771_v1.md#ridge) | Objective used as the deterministic starting point. |
| dependency | [the sign bound (S)](Yin_C_F0773_v2.md#signs) | Dimension-dependent sign count including zero to count large-coordinate sets. |
| review | [Independent review](../audits/reviews/Yin_R_F0782_v1.md#finding) | Independent review of successive common diagonal choices, singular counts and the zero-ridge requirement. |
