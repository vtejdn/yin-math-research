---
author: Yin
---
# Chen's cyclic shifts with coefficients of small determinant

On 13 December 2026 Yin asked whether [Chen's probability construction](../audits/literature/Che26/Yin_U001.md#che26-u001) could turn the [torsion-free examples of determinant below one](../claims/Yin_C_A0434_v1.md#statement) into one injective integral matrix of determinant zero for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The main agent checked the following arguments for that question.
They have not had independent review.

The random exponent below gives a bounded injective operator of determinant zero but loses finite support.
For a fixed matrix polynomial in Chen's two letters, one positive ordinary determinant at a finite period bounds the determinants below at all multiples of that period.
A separate argument for group extensions reduces a possible failure to the coefficient group under a division ring hypothesis.
None of these arguments supplies the required integral matrix.

## Conventions and inputs

Use the group trace and the unnormalized matrix trace, denoting their product by \(\operatorname{tr}\).
For a bounded square matrix put
\[
  L_\epsilon(T)=\tfrac12\operatorname{tr}\log(T^*T+\epsilon I),
  \qquad L(T)=\lim_{\epsilon\downarrow0}L_\epsilon(T),\qquad \Delta(T)=e^{L(T)}.
\]
This ordinary determinant is zero on a matrix with nonzero kernel.
For an injective matrix \(L(T)=\mathcal P_G(T)\) in the [convention of A0006](../tasks/Yin_T_A0006_v2.md#contract), including the value \(-\infty\).
In particular \(L(T)>-\infty\) implies both injectivity and determinant class.

Take a fixed torsion-free coefficient group \(K\) and an invertible \(B\in M_k(\mathbb ZK)\) in the sense that \(B^{-1}\in M_k(\ell^1 K)\), with \(d=\Delta_K(B)\in(0,1)\).
For example [C463, (3)](../claims/Yin_C_A0463_v1.md#statement) gives \(k=2,d=2/3\) subject to its stated external input.
The comparison estimates below do not require that construction.

## What a random exponent realizes

The subgroup \(W=(\bigoplus_{j\in\mathbb Z}\mathbb Z e_j)\rtimes\mathbb Z\) in Chen's \(\Gamma_p\) supplies independent Haar coordinates \(Z_j\) on the dual of its abelian base.
Use Chen's variables \(Y_j=\log|1-Z_j|\), now stopping at
\[
  N=\min\{j\ge1:Y_j>Y_0\}.
\]
The variables have a continuous common law, so the probability that \(Y_0\) is the largest of the first \(m+1\) observations is \(1/(m+1)\).
Thus \(\Pr(N>m)=1/(m+1)\), \(N<\infty\) almost surely and \(\mathbb E N=\infty\).

Put \(D=\min(|B|,I)\) by spectral calculus.
Then \(D\) is an invertible positive contraction and \(L(D)\le \log d<0\).
In the matrix algebra over the group von Neumann algebra of the torsion-free group \(K\times\Gamma_p\), define
\[
  V=\sum_{m\ge1}D^m\otimes\mathbf 1_{\{N=m\}} .
\]
The orthogonal projections on the second factor sum strongly to the identity, so the sum is a bounded contraction and has trivial kernel.
By integration of the nonnegative function \(-\log\) on the contraction spectrum,
\[
  -L(V)=(-L(D))\sum_{m\ge1} m\,\Pr(N=m)=\infty .
\]
For the truncation \(N\wedge M\) the multiplier of \(L(D)\) is exactly \(\sum_{j=1}^M 1/j\).

There is a direct test excluding even complex finite support for \(V\).
Take the matrix trace and the group trace on \(K\), leaving the abelian base variables.
If \(V\) had finite support, the resulting function would depend on only finitely many coordinates, by uniqueness of the group Fourier coefficients.
In fact it equals \(\operatorname{tr}_K(D^N)\), with the matrix trace included.
The values \(\operatorname{tr}_K(D^m)\) decrease strictly since \(D\) is invertible and has positive spectral mass below one.
For any \(j\ge0\), on the positive-probability event \(N>j\), knowing \(Z_0,\ldots,Z_j\) still gives conditional probabilities strictly between zero and one for \(N=j+1\) almost surely.
The negative-index coordinates are independent of this experiment.
This rules out measurability with respect to any finite set of coordinates.
In particular the random exponent has not been implemented by a group-ring matrix.

<a id="integral-powers"></a>
### The original integral powers are unbounded

In fact \(\|B^n\|\to\infty\) in operator norm for any \(B\in M_k(\mathbb ZK)\) invertible as a bounded operator with \(\Delta(B)<1\).
Thus replacing \(D^m\) by \(B^m\) on the same events would even lose boundedness.

By [Haagerup and Schultz, Theorem 8.1(a)](../audits/literature/HS09/Yin_U001.md#hs09-u001), \(R_n=|B^n|^{1/n}\) converges strongly to a positive operator \(R\).
To apply the factor version, embed \(K\) in \(K*\mathbb F_2\).
Every nonidentity element of \(\mathbb F_2\) already has infinitely many conjugates in \(\mathbb F_2\).
For a reduced word with a \(K\)-syllable, conjugation by powers of a free generator gives unbounded lengths in the free letters at the ends.
Thus the free product has infinite nontrivial conjugacy classes, and its group von Neumann algebra and its matrix amplification are type \(\mathrm{II}_1\) factors.
The subgroup space reduces \(B\) and its adjoint, hence also the roots and their strong limit.

The spectra of the roots lie in the common interval \([\|B^{-1}\|^{-1},\|B\|]\).
Strong convergence therefore gives convergence of their logarithms by polynomial approximation.
Evaluating the matrix trace on the identity vectors and using [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) gives
\[
        \operatorname{tr}\log R
           =\lim_n n^{-1} L(B^n)=\log\Delta(B)<0 .
\]
There are numbers \(0<r<s<1\) and a nonzero vector \(\xi\) in the spectral subspace of \(R\) for \([0,r]\).
If \(\|B^{n_j}\|\le C\) along a subsequence, apply a continuous cutoff \(h\) valued in \([0,1]\), equal to one on \([0,r]\) and zero above \(s\).
Since \(h(R_{n_j})\xi\to\xi\),
\[
 \|B^{n_j}\xi\|\le s^{n_j}\|\xi\|+
                   C\|(I-h(R_{n_j}))\xi\|\longrightarrow0.
\]

On the other hand, write \(B^{n_j}=\sum_i C_{i,j}\lambda(g_{i,j})\) with distinct group elements and nonzero integer matrices.
The sum of the squares of all coefficients is \(\operatorname{tr}((B^{n_j})^*B^{n_j})\le k C^2\).
Pass to a subsequence with a fixed number of terms and fixed coefficient matrices.
Pass again so that each relative element \(g_{i,j}^{-1}g_{l,j}\) is constant or leaves every finite subset of \(K\).
Group the indices according to constant relative elements, an equivalence relation.
Factoring the left translation by one representative in each class gives
\[
             B^{n_j}=\sum_a \lambda(h_{a,j})Q_a
\]
with fixed matrices \(Q_a\) over the integral group ring.
Relative translations between distinct classes tend weakly to zero, first on finite-support vectors and then on all vectors by density.
It follows that \(\lim_j\|B^{n_j}\xi\|^2=\sum_a\|Q_a\xi\|^2\).
Consequently all \(Q_a\xi=0\), contradicting injectivity of \(B^{n_j}\).
This excludes every bounded subsequence.

## Two direct combinations

Let \(n=p^r\) and \(f_r=1-(1-b)t_r\) in \(\Gamma_p\).
In the direct product with \(K\), [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and Chen's computation give
\[
  L((B\otimes 1)(I_k\otimes f_r))
     =\log d+\frac{k}{2n}\mathbb E\left|\sum_{j=1}^n Y_j\right|
     \longrightarrow\log d .
\]
This is a fixed-size integral family with bounded coefficient norm and eventually negative logarithmic determinant.
The negative contribution stays finite.

For the additive coupling \(B\otimes1-I_k\otimes(1-b)t_r\), the logarithmic determinant is at least zero.
Indeed, total exponent on Chen's abelian base generated by the translates of \(b\) is a homomorphism to \(\mathbb Z\).
The term \(bt_r I_k\) alone has degree one and is unitary.
Use the following estimate for the highest degree.

### A bound from an extremal coefficient

For an analytic matrix polynomial \(P(z)\) in a finite tracial von Neumann algebra, \(L_\epsilon(P(z))\) is smooth and subharmonic.
With \(S=P^*P+\epsilon I\), trace cyclicity gives
\[
  2\partial_{\bar z}\partial_z L_\epsilon(P)
    =\operatorname{tr}\bigl(S^{-1}P'^*(I-PS^{-1}P^*)P'\bigr)\ge0 .
\]
Indeed the first derivative of \(\operatorname{tr}\log S\) is \(\operatorname{tr}(S^{-1}\partial S)\) by the resolvent integral for the logarithm and cyclicity.
The middle factor is \(\epsilon(PP^*+\epsilon I)^{-1}\).

For a group homomorphism to \(\mathbb Z\), multiplication of degree \(j\) terms by \(z^j\) for \(|z|=1\) preserves the trace and the singular-value law, by diagonal unitary conjugation on the group basis.
If \(T=\sum_{j=a}^c T_j\) is a finite sum of homogeneous pieces, apply the disk mean inequality to \(\sum_{j=a}^c z^{j-a}T_j\) and to the polynomial with reversed degrees.
Passing to the limit gives
\[
                  L(T)\ \ge\ \max\{L(T_a),L(T_c)\}.                 \tag{1}
\]
This argument also works for bounded homogeneous coefficients in the group von Neumann algebra.
An extremal weak isomorphism of positive determinant already excludes determinant zero, even when the remaining coefficients do not commute with it.

<a id="period-comparison"></a>
## Comparison at different periods

Let \(H_n=\mathbb Z^n\rtimes\langle t\rangle\) with \(t x_i t^{-1}=x_{i+1}\) and indices modulo \(n\), now also allowing \(n=1\).
Take any fixed finite matrix polynomial \(P\) in the two group letters \(b,t\) and their inverses, with coefficients in \(M_k(\mathbb C K)\).
The coefficients commute with the two letters in the direct product and may fail to commute with one another.
Let \(T_n=P(x_0,t)\) on \(K\times H_n\).
There is a finite \(D(P)\), independent of \(m,n\), with
\[
        L_\epsilon(T_n)\ge L_\epsilon(T_m)-D(P)\log 2
        \qquad(m\mid n,\ \epsilon>0).                               \tag{2}
\]
For \(P=A+Et+Fbt\) one can take \(D(P)=k\), even if all three coefficient matrices are singular.
For injective \(T_m\) of positive determinant, (2) implies injectivity and
\(\Delta(T_n)\ge 2^{-D(P)}\Delta(T_m)\) at all multiples of \(m\).

### The cost of evaluating one variable

Suppose a Laurent polynomial matrix \(Q(z)\) over \(\mathcal N(K)\) has row exponents in intervals \([l_i,h_i]\) and let \(D_0=\sum_i(h_i-l_i)\).
Include zero in each interval for convenience.
For each fixed \(|w|=1\), with \(dm\) the Haar probability on the circle, we claim
\[
   \int_{\mathbb T} L_\epsilon(Q(z))\,dm(z)
               \ge L_\epsilon(Q(w))-D_0\log 2.                       \tag{3}
\]
Multiplying row \(i\) by \(z^{-l_i}\) preserves the boundary values of \(L_\epsilon\) and makes \(Q\) a polynomial, with row degrees at most \(d_i=h_i-l_i\).
Write \(v=L_\epsilon(Q)\) for this polynomial.
It is subharmonic by the calculation above, bounded below for fixed \(\epsilon\), and satisfies \(v(z)\le C_\epsilon+D_0\log^+|z|\).
Indeed, for \(R=\max(1,|z|)\) the matrix with rows scaled by \(R^{-d_i}\) is uniformly bounded.
Hence \(QQ^*+\epsilon I\le C\operatorname{diag}(R^{2d_i})\).
Apply the operator monotonicity of the logarithm and use equality of the trace laws of \(QQ^*\) and \(Q^*Q\).

The measure \(\mu=(2\pi)^{-1}\nabla^2 v\), with \(\nabla^2\) denoting the planar Laplacian, has total mass at most \(D_0\).
In fact Jensen's formula at zero gives \(\int_0^R\mu(\{|a|<s\})\,ds/s\le C_\epsilon-v(0)+D_0\log R\) for \(R>1\).
For any fixed radius \(r>0\), bound the integral from \(r\) to \(R\) below by \(\mu(\{|a|<r\})\log(R/r)\) and let \(R\) tend to infinity.

Apply the Poisson–Jensen formula on the disk of radius \(R>2\) at \(w\) and subtract its average on the unit circle.
The harmonic boundary terms differ by \(O_\epsilon((1+\log R)/R)\), since the Poisson kernel at \(w\) differs from its value at zero by \(O(1/R)\).
For \(|a|<R\) the difference of the logarithmic kernels is
\[
    \log\frac{|w-a|}{\max(1,|a|)}-\log|1-\bar a w/R^2|
                  \le\log 2-\log(1-1/R).
\]
This follows by averaging \(\log|R(z-a)/(R^2-\bar a z)|\) on the unit circle.
Integrate against \(\mu\) and let \(R\) increase to infinity to get (3).

### Repeating the shorter period

Fourier transform the subgroup generated by the \(x_j\) and \(t^n\), using coordinates \(z_j,u\) of modulus one.
For left convolution, write group elements as \(t^j a\) with \(a\) in this abelian subgroup.
Then \(t\) becomes the cyclic shift \(S_n(u)\) with last weight \(u\), and \(x_0\) becomes the diagonal with entries \(z_{-j}\).
The trace on the resulting matrices of size \(nk\) over \(\mathcal N(K)\) must be divided by \(n\) and averaged over the torus.
Indeed the \(n\) coset vectors have equal diagonal states on left convolution operators, by right translation.
This also applies after regularization.

To count the degrees before imposing periodicity, move all occurrences of \(t\) in each word to the right, writing it as
\[
                \prod_{h\in\mathbb Z}(t^h b t^{-h})^{a_h}\,t^l
\]
in the group with commuting translates of \(b\).
For each matrix row \(i\) and index \(h\) let \(d_{ih}\) be the width of the range of \(a_h\) across the terms of that row, including zero.
Then \(D(P)=\sum_{i,h}d_{ih}<\infty\).
In block row \(j\) of the fiber, the exponent of \(z_s\) is the sum of the \(a_h\) with \(h-j\equiv s\bmod n\).
Thus for each fixed \(z_s\) the sum of the row widths over all \(j,i\) is at most \(D(P)\), since each \(h\) occurs for only one \(j\).
In particular only \(h=0\) occurs with possibly nonzero exponent in \(A+Et+Fbt\), and that exponent is zero or one.

At fixed \(u\), apply (3) successively to the \(n\) independent phases with prescribed values \(z_s=w_{s\bmod m}\).
The total cost after division by \(n\) is at most \(D(P)\log 2\).
Now average the prescribed phases \(w_0,\ldots,w_{m-1}\) independently and average \(u\).
For the periodic diagonal the representation splits on the eigenspaces of \(S_n(u)^m\).
For each root \(v^{n/m}=u\) there is one block with the shorter diagonal and shift \(S_m(v)\).
Indeed the eigenspace has one dimension for each residue modulo \(m\), and a vector in residue zero and its first \(m-1\) translates give the required basis.
The uniform average over those roots followed by the Haar integral in \(u\) is the Haar integral in \(v\).
This proves (2), including its normalization.

In Chen's group the letters \(b,t_r\) generate \(H_{p^r}\), so subgroup trace preservation applies to every such evaluation.
The estimate rules out convergence to zero through positive determinants along these periods for a single fixed \(P\).
It also holds for the limit in which \(t\) shifts an infinite family of independent lamps.
Indeed each fixed word has the same value of its identity indicator in \(H_n\) and in \(\mathbb Z\wr\mathbb Z\) for all sufficiently large \(n\), since distinct indices in a fixed finite set survive reduction modulo \(n\).
Uniform boundedness and polynomial approximation of the regularized logarithm give convergence of \(L_\epsilon\) along multiples of \(m\).
Only after this limit do we let \(\epsilon\) decrease to zero.
The assertion requires a positive ordinary determinant at some finite period and does not apply to arbitrary changing templates.

<a id="cyclic-extensions"></a>
## Reduction for extensions with quotient \(\Gamma_p\)

Suppose \(K\) has the following two properties.

1. The division closure \(D_K\) of \(\mathbb Q K\) inside the affiliated ring \(\mathcal U(K)\) is a division ring.
2. Every injective square integral group-ring matrix over \(K\) has positive determinant.

Then both properties pass to any extension
\[
                 1\longrightarrow K\longrightarrow G
                   \longrightarrow \Gamma_p\longrightarrow 1 .       \tag{4}
\]
There is no direct product or commutation hypothesis in (4).
For torsion-free \(K\), complex strong Atiyah implies the first hypothesis by the [division ring criterion](Yin_L_A0001_v1.md#formulation-and-algebraic-interface) and restriction to rational coefficients.
The second hypothesis allows determinants strictly between zero and one.
We do not assume that either hypothesis has been established on the specific nonsofic groups in C434 or C463.

<a id="log-integrable-ring"></a>
### Integrability of affiliated inverses

For a finite tracial von Neumann algebra let \(\mathscr L\) consist of affiliated operators \(X\) for which \(\operatorname{tr}\log^+|X|<\infty\), taking the positive part of the logarithm to be zero at zero.
This is a ring.
Indeed write \(b_X(s)=\operatorname{tr}\mathbf 1_{(s,\infty)}(|X|)\).
Then
\[
   b_{X+Y}(2s)\le b_X(s)+b_Y(s),\qquad
   b_{XY}(s^2)\le b_X(s)+b_Y(s).
\]
For the sum intersect the two spectral subspaces for \([0,s]\).
For the product restrict the small spectral subspace of \(Y\) to vectors whose \(Y\)-images lie in the small subspace of \(X\).
The extra codimension is at most \(b_X(s)\) by polar decomposition of the map into the large spectral subspace of \(X\).
On each chosen subspace the relevant operator is bounded by the displayed threshold, so the spectral subspace above that threshold has trivial intersection with it.
This gives the inequalities by the trace dimension formula.
Integration using \(\operatorname{tr}\log^+|X|=\int_1^\infty b_X(s)\,ds/s\) proves the assertion.
The same condition for a finite matrix is equivalent to the condition on every entry, by multiplying by matrix units and taking sums.

A bounded injective square operator in a finite tracial algebra has dense range by polar decomposition.
Its affiliated inverse belongs to \(\mathscr L\) exactly when its ordinary determinant is positive, since the singular values of the inverse have the reciprocal distribution.
Thus assumption 2 also applies to injective rational matrices after clearing a common denominator.
Every element of \(D_K\) is in \(\mathscr L\).
Indeed a finite rational expression has a [Schur realization](../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations)
\[
                      a=D-CL^{-1}B
\]
with rational group-ring blocks and \(L\) invertible in affiliated matrices.
Here one uses the constant case of the realization, which only involves rational operations on the original blocks.
The bounded block \(L\) is injective, so \(L^{-1}\in\mathscr L\) by assumption 2.
This applies also to the inverse of each nonzero \(a\) by assumption 1.

### One infinite cyclic quotient

Let \(J/K\cong\mathbb Z\), choose a lift \(t\) of its generator and put \(\alpha(a)=tat^{-1}\).
The inclusion of the subgroup preserves the trace and spectral calculus, including the affiliated operations.
Conjugation preserves \(D_K\) by normality and the definition of division closure.

Every nonzero formal skew Laurent polynomial over \(D_K\) evaluates to an affiliated unit in \(\mathcal U(J)\) with inverse in \(\mathscr L\).
After multiplying on the right by a power of \(t\), it suffices to treat \(a(t)=\sum_{j=0}^h a_jt^j\) with \(a_0\ne0\).
Realize \(a_j=D_j-C_j L_j^{-1}B_j\) as above, and form the bounded rational matrix
\[
 T=
 \begin{pmatrix}
    \sum_j D_jt^j & C_0 & C_1 & \cdots & C_h\\
    B_0          & L_0 & 0 & \cdots &0\\
    B_1t         &0& L_1 & \cdots &0\\
    \vdots       &\vdots&\vdots&\ddots&\vdots\\
    B_ht^h       &0&0&\cdots&L_h
 \end{pmatrix}.
\]
Its degree-zero part \(T_0\) has Schur complement \(a_0\) over the invertible block \(\bigoplus L_j\).
Thus \(T_0\) is injective over \(K\) and \(L(T_0)>-\infty\).
By (1), \(L(T)\ge L(T_0)\), so \(T^{-1}\) exists in affiliated matrices and belongs to \(\mathscr L\).
The Schur complement of \(T\) is \(a(t)\), whose inverse is the upper left entry of \(T^{-1}\).
Also \(a(t)\in\mathscr L\) by the ring property.
This proves both the claim about inverses and faithfulness of evaluation of the skew Laurent ring.

For completeness this skew Laurent ring has common nonzero right multiples of any two nonzero elements.
First shift each element on the right to a polynomial.
For polynomials \(f,g\) of degrees \(a,b\), the map \((u,v)\mapsto fu-gv\) on right coefficient spaces of degrees at most \(b,a\) is right \(D_K\)-linear.
Its source has dimension \(a+b+2\) and its target has dimension \(a+b+1\).
The leading coefficient rule for the automorphism \(\alpha\) excludes zero divisors, so a nonzero kernel vector gives \(fu=gv\ne0\).
It follows that the right fractions inside \(\mathcal U(J)\) form a division ring.
Indeed common right multiples give common denominators for sums and rewrite \(q^{-1}r\) as \(uv^{-1}\) when \(qu=rv\ne0\).
Inversion just exchanges numerator and denominator for a nonzero fraction.

All these fractions are in \(\mathscr L\) by the preceding calculation.
They contain \(\mathbb Q J\) and lie in \(D_J\), since \(D_K\) lies there and every denominator has an affiliated inverse.
Conversely the fraction division ring contains \(D_J\) by closure under inverses.
For an injective square matrix over \(\mathbb ZJ\), Gaussian elimination over \(D_J\) cannot leave a zero pivot block, since the original matrix is invertible over \(\mathcal U(J)\).
Its inverse therefore has entries in \(D_J\subset\mathscr L\), giving positive determinant.
This proves both assertions for a cyclic quotient.

### From cyclic quotients to the fixed group

Both hypotheses pass to directed unions of subgroups satisfying them.
For the first, any finite rational expression and its inverse tests are evaluated in some one subgroup, as injectivity is preserved and reflected under the inclusion.
For the second, a finite matrix has finite support and its trace distribution is preserved.
Consequently one may extend by any free abelian quotient, taking inverse images of successively larger finite sets of basis generators and adjoining one generator at a time.
The [description of \(\Gamma_p\)](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) gives a normal series with free abelian factors \(B,E,\mathbb Z\).
Apply the preceding argument to the inverse images of this series in \(G\).
This proves (4).

Thus a counterexample of the form (4) with torsion-free \(K\) would force a failure of complex strong Atiyah on \(K\) or an injective integral counterexample to determinant class on \(K\) itself.
The argument does not treat the reversed extension with a nonsofic quotient, and it gives no quantitative control on general matrix sizes or coefficients.
In particular, the product \(K\times\Gamma_p\) admits the quotient used in (4), whereas the wreath product \((\bigoplus_K\mathbb Z)\rtimes K\) in [C434](../claims/Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) presents the abelian part as the kernel.

## Evidence and remaining question

The search on 13 December 2026 concerned zero determinants in wreath products, determinant class under group extensions and skew Laurent localization.
[WWY26, Theorem 1.3](../audits/literature/WWY26/Yin_U001.md#wwy26-u001) supplied a comparison with a complex-coefficient counterexample and suggested the Jensen and Ore argument.
The proof above uses the regularized derivative and bounded Schur matrices to handle affiliated coefficients.
No priority claim or resolution of general determinant class is inferred from this search.

The useful distinction is between a finite cost per step of a cyclic calculation and an infinite logarithmic expectation under the group trace.
The random exponent has the latter property but uses projections depending on arbitrarily many lamps.
For a finite polynomial in the two Chen letters with independent coefficients, (2) requires any proposed injective determinant-zero limit to lack a positive ordinary determinant at every finite period used for comparison.
For the full group extension (4) the two hypotheses on \(K\) must be addressed before using a more elaborate matrix.
The general torsion-free integral construction remains open in this investigation.
