---
author: Yin
---

# Singular determinant bounds, conjugate traces and simultaneous congruences for unitary models

A delegated researcher for Yin developed this project deduction on 15 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S34](../strategies/Yin_S_A0034.md#current-question-and-mechanism) and [S25](../strategies/Yin_S_A0025.md#current-question).
We remove a kernel hypothesis in [C636](Yin_C_A0636_v1.md#statement) and examine the dependence on the degree of the field of the models.
With no degree bound, short representatives of powers can force the conjugate traces to vanish.
We also use divisibility of minors of one model at several primes to test whether such models can exist.

## Statement

### Singular limits

For a finite positive measure \(\mu\) on \([0,M]\), \(M\ge1\), put \(P(\mu)=\int_{(0,M]}\log t\,d\mu(t)\).
If measures \(\mu_j\) of mass \(k\) converge weakly to \(\mu\) on this interval, then for every \(0<\varepsilon\le1\),
\[
 \int_{(0,M]}\tfrac12\log(t^2+\varepsilon^2)\,d\mu(t)
     \ \ge\ P(\mu)\ \ge\ \limsup_j P(\mu_j).                         \tag{a}
\]
If \(\inf_j P(\mu_j)>-\infty\), then \(\mu_j(\{0\})\to\mu(\{0\})\).
In particular [C636, (2)–(3)](Yin_C_A0636_v1.md#zero-atom-upper-semicontinuity-and-omitted-zero-microstate-bounds) need no hypothesis on convergence of the normalized nullities.
The conclusion \(\mathcal P_G(X)\ge-C\) from [C636, (5)](Yin_C_A0636_v1.md#positive-probability-anti-concentration-on-random-matrix-microstates) holds also for singular \(X\) under the same norm and moment hypotheses and positive probability bound.

### Denominators and traces

Let \(G\) be a discrete group with a fixed generating tuple \(g_1,\ldots,g_s\) and let \(F_s\) be free on these formal letters.
For an \(m\)-by-\(k\) integral word matrix \(B\) over \(F_s\) let \(L(B)\) be the largest reduced length of a supporting word, zero for the zero matrix.
Use \(\|B\|_{\ell^1}\) for the sum of absolute coefficients over all entries and words, and \(\log^+0=0\).
Use left convolution of \(B(G)\) with the regular group trace summed on matrix diagonals.
Its singular measure is the trace distribution of its absolute value on the input, of mass \(k\).
Write \(\mathcal P_G(B(G))\) for \(P\) of this measure and \(r=\operatorname{rk}_G B(G)\) for its mass off zero.

Take tuples of \(N_j\)-by-\(N_j\) unitary matrices with word values \(U_j(w)\) such that
\[
  \operatorname{tr}_{N_j} U_j(w)\to\mathbf1_{\{w(G)=1\}}
       \quad(w\in F_s),\qquad \operatorname{tr}_N=N^{-1}\operatorname{Tr}_N .
\]
For \(X_j=B(U_j)\), the model singular measure gives each singular value mass \(1/N_j\), counting all \(kN_j\) square roots of Gram eigenvalues with multiplicity.
Write \(r_j=\operatorname{rank}_{\mathbb C}X_j\).

First suppose the entries of the generating tuple belong to \(q^{-1}\mathcal O_{K_j}\) for a fixed positive integer \(q\) and totally real or CM number fields \(K_j\subset\mathbb C\), as in [C636, (6)](Yin_C_A0636_v1.md#cm-field-and-cyclotomic-s-unitary-microstate-complexity-lower-bounds), now allowing arbitrary field degrees.
Let \(\sigma\) run uniformly over all embeddings \(K_j\to\mathbb C\) and write \(P_{j,\sigma}\) for \(P\) of the model singular measure of \(\sigma X_j\).
Then
\[
      \mathbb E_\sigma P_{j,\sigma}\ge -(r_j/N_j)L(B)\log q .          \tag{b}
\]
If a set of embeddings of relative size at least \(c>0\) at each \(j\) gives the regular trace in the limit on average on every word, then \(r_j/N_j\to r\) and
\[
  \mathcal P_G(B(G))
     \ \ge\ -r\bigl(c^{-1} L(B)\log q+(c^{-1}-1)\log^+\|B\|_{\ell^1}\bigr).
\]
In particular take \(c=1/d_+\) when the degrees of the maximal real subfields are bounded by \(d_+\).

Consider the rank condition
\[
        \operatorname{rank}_{\mathbb C}(U_j(w)-I)/N_j\to0
                       \qquad(w(G)=1).                                 \tag{c}
\]
It is equivalent to the following condition on each such \(w\) separately.
On sets of embeddings of relative size bounded below by a positive constant depending on \(w\), the mean squared normalized Hilbert–Schmidt norm of \(\sigma U_j(w)-I\) tends to zero.
Both conditions hold in bounded degree.
Every row and column of each generating matrix has at most \(q^2\) nonzero entries.
At \(q=1\) these matrices are monomial with roots of unity as their nonzero entries, and (c) implies soficity and the integral determinant bound zero.
The example of [C467](Yin_C_A0467_v1.md#statement) prevents dropping (c) from the soficity assertion.

Write \(|g|\) for word length in the chosen generators and \(\ell(g)=\lim_{n\to\infty}|g^n|/n\).
Under (c), for every \(w\) representing an infinite-order \(g\) and every integer \(b\ge1\),
\[
 \limsup_j\sum_{a=1}^b
     \frac{\mathbb E_\sigma|\operatorname{tr}_{N_j}((\sigma U_j(w))^a)|^2}{a}
                 \ \le\ \ell(g)\log q.                                 \tag{d}
\]
At a nonidentity element of finite order the conjugate traces tend to zero uniformly in \(\sigma\).
Consequently under (c), if \(G\) has a sofic quotient \(G/H\) with \(\ell(g)=0\) for all infinite-order \(g\in H\), then
\[
                  \mathcal P_G(B(G))\ge -r L(B)\log q .                \tag{e}
\]
For \(q=2\) there are diagonal models for \(\mathbb Z\) with exact relations whose full conjugate average of the real part of the second normalized trace moment is \(-1/4\) at every step.
Thus (c) alone does not force the original full average to approximate the regular trace.

### Congruences and finite sets of entries

Assume (c) in the arithmetic setting above and take \(r>0\).
For a finite set \(S\) of primes not dividing \(q\) choose positive integers \(a_p,t_p,b_p\).
Suppose \(I_{t_p}\otimes B(G)\) factors through \(b_p\) columns over \((\mathbb Z/p^{a_p}\mathbb Z)G\) for every \(p\in S\).
Then
\[
  \sum_{p\in S}\left(1-\frac{b_p}{t_p r}\right)_+a_p\log p
             \ \le\ L(B)\log q+\log\|B\|_{\ell^1}.                    \tag{f}
\]
The right side is independent of the lengths and heights of the factors.

There is also a projection test, even when the generating matrices have varying unbounded denominators \(q_j\) prime to a fixed prime \(p\), still requiring (c) and regular trace convergence.
For selfadjoint projections \(P,Q\) over \(\mathbb Z[1/D]G\) with \(p\nmid D\), suppose the reduction of \(Q\) factors as \(u\overline P v\) over the group algebra of a finite field of characteristic \(p\), with bars denoting reduction.
Then \(\operatorname{tr}Q\le\operatorname{tr}P\) for the summed regular trace.

Finally suppose only that the tuples are unitary, have the given regular trace limit and have entries from one fixed finite set of complex numbers, possibly transcendental.
Then (c) is automatic and there are a positive integer \(D_0\) and a constant \(C\ge1\), independent of \(B\), such that under the factorization hypotheses of (f) with \(p\nmid D_0\) in place of \(p\nmid q\),
\[
  \sum_{p\in S}\left(1-\frac{b_p}{t_p r}\right)_+a_p\log p
                \ \le\ L(B)\log C+\log\|B\|_{\ell^1}.                 \tag{h}
\]
The estimates concern prescribed models and leave the general questions of A0006 open.

## Argument

### Removing the kernel hypothesis

Put \(a_j=\mu_j(\{0\})\), \(a=\mu(\{0\})\), \(P_j=P(\mu_j)\) and \(h_\varepsilon(t)=\frac12\log(t^2+\varepsilon^2)\).
Testing against \(\max(0,1-t/\delta)\), taking the upper limit and then letting \(\delta\) decrease to zero gives \(\limsup a_j\le a\).
For \(0<\varepsilon\le1\), [C636, (8)](Yin_C_A0636_v1.md#proof-of-zero-atom-upper-semicontinuity-and-omitted-zero-microstate-bounds) applies to any such measure by integrating the pointwise inequality on positive values and accounting for zero separately, giving
\[
  \limsup_j P_j
  \le \int h_\varepsilon\,d\mu-(\limsup_j a_j)\log\varepsilon
  \le \int_{(0,\infty)}h_\varepsilon\,d\mu .
\]
The last inequality uses \(\limsup a_j\le a\) and \(-\log\varepsilon\ge0\).
Let \(\varepsilon\) decrease to zero by monotone convergence after subtracting the integrand from \(\frac12\log(M^2+1)\), proving (a).
Consequently [C636, (5)](Yin_C_A0636_v1.md#positive-probability-anti-concentration-on-random-matrix-microstates) suffices for arbitrary \(X\) under the same norm and moment hypotheses.
From the positive probability event choose a subsequence and realizations satisfying the norm bound and convergence of every fixed moment, by imposing errors at most \(1/l\) on the first \(l\) moments with total failure probability less than \(\delta_0\) at step \(l\).
Weak convergence follows by polynomial approximation on a common compact interval as in C636.
For singular \(X\) the regularized full integral in the probabilistic limit includes \(a\log\varepsilon\).

Conversely, if every \(P_j\ge-C\) with \(C\ge0\), then \(a_j\to a\).
In fact the total mass is \(k\), and on \([0,M]\) with \(M\ge1\),
\[
 \mu_j((0,\delta])\le
    (C+k\log M)/\log(1/\delta) \qquad(0<\delta<1).
\]
The integral of \(\max(0,1-t/\delta)\) against \(\mu_j\) is at most \(a_j\) plus the displayed upper bound.
Letting \(j\) tend to infinity along a subsequence realizing the lower limit and then letting \(\delta\) decrease to zero gives \(a\le\liminf a_j\).
Both arguments apply unchanged to finite probability mixtures of the measures.

### Two arithmetic comparisons

Recall from [C636](Yin_C_A0636_v1.md#proof-of-cm-field-and-cyclotomic-s-unitary-complexity-lower-bounds) that all embeddings of \(K_j\) commute with complex conjugation.
Thus the conjugate tuples are unitary and \(q\) also clears the inverses of all generating matrices.
All the singular measures lie on the common interval with \(M=\max(1,\|B\|_{\ell^1})\).
The power moments of the Gram matrices are finite linear combinations of normalized word traces, with coefficients independent of \(j\).
Consequently the model singular measures in the given embedding converge weakly to the group singular measure by approximating continuous functions on that interval by polynomials in \(t^2\).
The same reasoning applies to any averaged family of embeddings whose averaged word traces converge to the regular trace.

For (b) apply the norm product calculation of [C636, (9)–(10)](Yin_C_A0636_v1.md#proof-of-cm-field-and-cyclotomic-s-unitary-complexity-lower-bounds) before taking limits.
The nonzero singular product for \(q^{L(B)}X_j\), squared, is up to sign the lowest nonzero characteristic coefficient of its Gram matrix.
It is an algebraic integer with positive conjugates, since conjugation commutes with every embedding and rank is invariant by the minor test.
Its field norm is at least one, also when the product is empty.
Taking logarithms of that norm and dividing by \(2N_j[K_j:\mathbb Q]\) gives (b), since each of the \(r_j\) nonzero singular values gains a factor of \(q^{L(B)}\) under clearing.
This argument works for any matrices over \(K_j\) cleared by one integer, with the logarithm of that integer in place of \(L(B)\log q\) and the corresponding model size in place of \(N_j\).

For selected sets of embeddings of relative size \(c_j\ge c>0\), the complementary terms in (b) are at most \((r_j/N_j)\log^+\|B\|_{\ell^1}\).
Solving for the selected average bounds it below by
\[
  -\frac{r_j}{N_j}\left(c_j^{-1}L(B)\log q+
                  (c_j^{-1}-1)\log^+\|B\|_{\ell^1}\right).
\]
Replacing \(c_j\) by \(c\) only decreases this lower bound, which remains uniformly finite since \(r_j/N_j\le k\).
Under the averaged trace hypothesis, kernel convergence applies to the selected averages.
The kernel dimension before normalizing is \(kN_j-r_j\) for each embedding, so \(r_j/N_j\to r\).
Inequality (a) proves the determinant bound.
In bounded degree we can use the given embedding and its complex conjugate, counting the two as one for a totally real field.
They have combined weight at least \(1/d_+\), and the group trace on words is real.
This proves [C636, (7)](Yin_C_A0636_v1.md#cm-field-and-cyclotomic-s-unitary-microstate-complexity-lower-bounds) for singular matrices as well.

### A criterion involving only relators at the other embeddings

Suppose that for each relator \(w\) there are sets of embeddings of positive lower relative size \(c_w\) with mean squared normalized Hilbert–Schmidt norm satisfying
\[
    \underset{\sigma\text{ in the set}}{\operatorname{Avg}}
        \operatorname{tr}_{N_j}\bigl((\sigma U_j(w)-I)^*
                                     (\sigma U_j(w)-I)\bigr)
                         \longrightarrow0 .
\]
The sets need not work simultaneously on several words.
For bounded degree the given embedding alone suffices, since the squared norm there equals \(2-2\operatorname{Re}\operatorname{tr}_{N_j}U_j(w)\).
For the general case, (b) and the complement bound give a uniform lower bound for the mean omitted-zero logarithm on this set for \(B=w-1\).
The averaged singular measures tend to \(\delta_0\) by the displayed second moment.
Thus the averaged normalized nullity tends to one, and every embedding has exactly the same nullity.
Conversely (c) gives the second moment convergence on the entire embedding set, since all the operator norms of these differences are bounded by two.
In particular (c) is automatic in bounded degree.

For \(q=1\) every generating matrix is monomial even in varying fields.
A nonzero entry is an algebraic integer of modulus at most one in all embeddings, by unitarity.
Its norm forces all these moduli to be one, and the squared column norm leaves just this one entry.
It is a root of unity by the elementary argument of Kronecker, as recorded by [Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1).
Indeed the powers of the entry are algebraic integers of bounded degree for this one field, with conjugates still of modulus one.
Their monic minimal polynomials have integer coefficients bounded by the binomial bounds on elementary symmetric functions.
Only finitely many values are possible, so two powers agree.
In general the same norm argument and the arithmetic-geometric mean inequality give at most \(q^2\) nonzero entries per row or column, by averaging the squared moduli of the entries multiplied by \(q\).

If \(q=1\) and (c) holds, \(G\) is sofic.
For the monomial tuple take the permutation action on basis vectors multiplied by the finite cyclic group of all phases generated at that step, as in [C467, (6)](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace).
Let \(p_j(w)\) be the fixed fraction, equal to the proportion of diagonal entries equal to one.
The sum of the lengths of permutation cycles of length at least two is at most twice their contribution to the rank of \(U_j(w)-I\), since the fixed space on each cycle has dimension at most one.
Each remaining diagonal entry different from one contributes one to this rank.
Thus (c) implies \(p_j(w)\to1\) for identity words.
For words with nontrivial image \(2p_j(w)-1\le\operatorname{Re}\operatorname{tr}_{N_j}U_j(w)\to0\).
The Cartesian powers and finite word tests in [C467](Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) give soficity using [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001), hence the integral bound zero by [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001).

The [selected characters in C467, (4)](Yin_C_A0467_v1.md#selected-characters) give \(q=1\) models in variable cyclotomic fields for a nonsofic group.
Thus in this case some relator must fail (c), even though (6) of C636 holds in the chosen embeddings.
These models also show that a model logarithm can tend to minus infinity as singular values enter the kernel in the limit.
Neither fact refutes determinant class on that group.

### Word length and the mean squares of the conjugate traces

Suppose (c) holds.
Write \(|g|\) for word length in the chosen generators and \(\ell(g)=\lim_{m\to\infty}|g^m|/m\).
This limit is the infimum by subadditivity, since division of \(m\) by any fixed positive integer gives the corresponding upper limit bound with a bounded remainder cost.
Let \(w\) represent an infinite-order element \(g\).
To prove (d), take the normalized eigenvalue distribution on the unit circle of
\[
  V_{j,\sigma}(v)=\sigma U_j(v)\otimes\overline{\sigma U_j(v)}
\]
at \(v=w\), averaged over \(\sigma\), and call it \(\nu_j\).
It is a probability measure and its \(a\)-th moment is the nonnegative average in (d).
Pass first to a subsequence realizing the upper limit in (d) and then to a weak limit \(\nu\) of \(\nu_j\) on the compact circle.

In the original embedding the measures of \(V_{j,\mathrm{id}}(w)\) tend to Haar probability, since every nonzero power has normalized trace tending to zero by the infinite order of \(g\).
Here and below the moments of all integer powers determine weak convergence by trigonometric polynomial approximation.
In particular the normalized multiplicity of one tends to zero, by a continuous cutoff around one.
This multiplicity is the same at every embedding, since the rank of \(I-V_{j,\sigma}(w)\) is invariant.
The comparison (b) for \(I-V_{j,\sigma}(w)\), with clearing integer \(q^{2|w|}\) and model size \(N_j^2\), gives a uniform lower bound on its averaged omitted-zero logarithm.
Applied to the pushforward by \(z\mapsto|1-z|\), the kernel convergence argument therefore gives \(\nu(\{1\})=0\).

Now fix \(m\ge1\) before taking the matrix limit.
Put \(h=\lfloor m/2\rfloor\) and \(l_m=\max_{0\le i\le m}|g^{i-h}|\).
For \(0\le i\le m\) choose a shortest word \(v_i\) representing \(g^{i-h}\).
Consider
\[
  T_{j,\sigma,m}=\sum_{i=0}^m(-1)^i\binom mi V_{j,\sigma}(v_i).
\]
Its difference from \((I-V_{j,\sigma}(w))^m V_{j,\sigma}(w)^{-h}\) has rank \(o(N_j^2)\) uniformly over \(\sigma\).
Indeed the relation \(v_i w^{h-i}\) gives rank \(o(N_j)\) for the corresponding difference of the original matrices by (c), unchanged under embeddings.
Expanding a difference of two tensor products gives the bound twice \(N_j\) times this rank, and the number of terms is fixed.
Both matrices have norm at most \(2^m\).
Consequently their averaged singular measures have the same weak limit, the pushforward of \(\nu\) by \(z\mapsto |1-z|^m\).
For each fixed power of the Gram matrices the difference has normalized trace tending to zero by telescoping, using the rank bound and the fixed norm bound.
Polynomial approximation gives the assertion.

Only \(q^{2l_m}\) is needed to clear \(T_{j,\sigma,m}\).
Thus (b), followed by the singular limit inequality, gives
\[
       m\int_{\mathbb T}\log|1-z|\,d\nu(z)
                    \ \ge\ -2l_m\log q .
\]
There is no omitted atom at one.
Since \(2l_m/m\to\ell(g)\), the integral is at least \(-\ell(g)\log q\).
Indeed the largest absolute exponent is \(\lceil m/2\rceil\), the lengths agree on opposite exponents, and \(|g^i|\le(\ell(g)+\varepsilon)i\) for all sufficiently large \(i\), leaving only finitely many fixed lengths.

For \(0<r<1\) the power series for the logarithm converges absolutely and \(|1-rz|^2=(1-r)^2+r|1-z|^2\).
Consequently
\[
  \sum_{a=1}^b\frac{r^a}{a}\int z^a\,d\nu(z)
  \ \le\ -\int\log|1-rz|\,d\nu(z)
  \ \le\ \ell(g)\log q-\tfrac12\log r ,
\]
where the first inequality uses nonnegativity of every moment.
Letting \(r\) increase to one proves (d).

For \(g\ne1\) of finite order \(s\) the conjugate traces tend to zero uniformly in \(\sigma\).
Indeed (c) for \(w^s\) puts all but \(o(N_j)\) eigenvalues among the \(s\)-th roots of unity.
In the original embedding each such root has multiplicity \(N_j/s+o(N_j)\) by finite Fourier inversion of the first \(s\) moments, with powers from zero to \(s-1\).
An embedding extends to the splitting field after adjoining the roots, permuting them and preserving the corresponding characteristic polynomial multiplicities.
The sum of the \(s\)-th roots is zero and the remaining eigenvalues all have modulus one, proving the assertion.

### A consequence for determinant class

Under the hypotheses of (e), take permutation tuples for \(G/H\) with word traces tending to the regular trace by [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001).
Tensor each \(U_j\) with the corresponding permutation tuple.
For \(w(G)\notin H\) the permutation factor gives limiting trace zero at every embedding, uniformly.
For \(w(G)=1\) both factors have traces tending uniformly to one by the quotient test and (c).
For nonidentity \(w(G)\in H\) of finite order use the preceding multiplicity calculation.
For the remaining words apply (d) with \(b=1\) and Cauchy–Schwarz.
Thus the uniform average over the embeddings of the tensor tuples gives the regular trace on every word.
The permutation factor does not increase \(q\), so the selected-average estimate with \(c=1\) gives (e).
For any given matrix over the group, one may take shortest words for all its labels in this estimate.
For \(q>1\) this method still charges their lengths.
This uses just one tensor factor for the quotient, whereas arbitrary tensor powers of the original tuples would charge the denominator once per copy.
For \(q>1\) the argument does not prove (c) from the original single-embedding hypothesis in unbounded degree, nor does (d) by itself suppress an infinite-order word of positive stable length.

### A biased average even for an exact representation of the integers

The following test of the limitation of (d) uses \(G=\mathbb Z\) with its standard generator, \(q=2\), and diagonal unitary matrices.
Let \(n_j=2^{j+3}\) for \(j\ge1\).
For each of the \(j\) points \(e^{\mathrm i\theta}\) in the grid of all \(j\)-th roots of unity choose a sign \(s\) such that \(2\cos\theta-s\in[-1,1]\).
Choose a primitive \(n_j\)-th root \(\zeta\) with real part within \(4\pi/n_j\) of this number, using the evenly spaced odd powers.
Set \(c=2s+\zeta+\zeta^{-1}\) and choose \(z\) satisfying
\[
        2(z+z^{-1})=c
\]
with imaginary part of the same sign as the target when the target is nonreal.
All embeddings have \(-4<\sigma c<4\), so every conjugate of \(z\) has modulus one.
The number \(2z\) satisfies \(u^2-cu+4=0\) and is an algebraic integer.
The simultaneous choices at step \(j\) lie in one CM field.
Indeed start with the maximal real subfield of the \(n_j\)-th cyclotomic field, choose one of the positive elements \(d_0=16-c_0^2\) in the list, and adjoin all the square roots of \((16-c^2)/d_0\).
This leaves a totally real field since these ratios are totally positive.
Adjoining \(\sqrt{-d_0}\) then gives a CM field containing every \(z\) by the quadratic formula.

Use the chosen \(z\)'s as the diagonal entries of \(U_j\).
The chosen real parts approximate the target real parts uniformly, so the imaginary parts also do by uniform continuity of \(t\mapsto\sqrt{1-t^2}\) and the sign choices.
Thus the given embeddings approximate the regular trace and (c) holds exactly.
For each entry the conjugates of \(\operatorname{Re}\zeta\) have mean zero and mean square \(1/2\), since the first and second powers have mean zero over all primitive \(n_j\)-th roots by the geometric sum.
Here the equal multiplicities follow from restriction of embeddings to the real cyclotomic subfield as in [C636](Yin_C_A0636_v1.md#argument).
Therefore
\[
   \mathbb E_\sigma\operatorname{Re}((\sigma z)^2)
    =\tfrac12\,\mathbb E_\sigma(s+\sigma(\operatorname{Re}\zeta))^2-1
    =-\tfrac14 .
\]
The full conjugate average of the real part of the second normalized trace moment is exactly \(-1/4\) for every \(j\), despite the limiting value zero at the given embedding.
This only rules out automatic recovery of the regular trace by the full average on the original models.
Here the sofic quotient can be taken to be the entire group, so (e) remains applicable.

### One bound for all the factorizations

With the data in (f), write \(X_j=B(U_j)\), \(r_j=\operatorname{rank}_{\mathbb C}X_j\) and \(M_j=q^{L(B)}X_j\).
Let \(c_j\) be the product of the nonzero eigenvalues of \(M_j^*M_j\), as in (b).
Fix \(p\in S\).
Lifting both factors to integral word matrices gives an identity on \(G\) after adding a term divisible by \(p^{a_p}\).
Lift the quotient of this difference by \(p^{a_p}\) to another integral word matrix.
Any fixed integral word matrix vanishing on \(G\) has evaluation of rank \(o(N_j)\), since one can group its words by their common images, subtract one representative in each class and apply (c) to the word differences.
Thus over \(\mathcal O_{K_j}[1/q]\),
\[
 I_{t_p}\otimes M_j=Y_{p,j}+p^{a_p}Z_{p,j},\qquad
       h_{p,j}=\operatorname{rank}_{K_j}Y_{p,j}
                         \le b_p N_j+o(N_j).
\]
Here \(Y_{p,j}\) includes the evaluation error as well as the scaled product of the two lifted factors.
Explicitly, if the lifts are \(A,C\) and \(I_{t_p}\otimes B(G)-A(G)C(G)=p^{a_p}Z(G)\), take \(Z_{p,j}=q^{L(B)} Z(U_j)\), putting the scaled product and the difference of the two evaluations in \(Y_{p,j}\).
The limit in \(j\) is taken only after all the data have been fixed.

Each minor of order \(t_pr_j\) on the left belongs to
\(p^{a_p(t_pr_j-h_{p,j})_+}\mathcal O_{K_j}[1/q]\), by expanding in columns since terms with more than \(h_{p,j}\) columns of \(Y_{p,j}\) vanish.
As in the [minor calculation of C606](Yin_C_A0606_v1.md#why-the-strict-tests-are-exact-on-locally-finite-p-groups), summing the squared moduli of these minors gives the product of all nonzero Gram eigenvalues by Cauchy–Binet.
The product is \(c_j^{t_p}\), since this Gram matrix is a direct sum of \(t_p\) copies.
Complex conjugation preserves the localized integer ring, so
\[
        c_j^{t_p}\in p^{2a_p(t_pr_j-h_{p,j})_+}\mathcal O_{K_j}.
\]
Indeed \(c_j\) is already integral and every power of \(q\) is coprime to this power of \(p\), so Bézout's identity removes the localization.
Taking field norms and writing \(d_j=[K_j:\mathbb Q]\) gives
\[
 \operatorname{ord}_p |N_{K_j/\mathbb Q}(c_j)|
      \ \ge\ 2d_j a_p\bigl(r_j-h_{p,j}/t_p\bigr)_+.
\]
For large \(j\) the rank \(r_j\) is positive and every conjugate of \(c_j\) is at most \((q^{L(B)}\|B\|_{\ell^1})^{2r_j}\).
Sum the valuation contributions with weights \(\log p\), compare with the resulting logarithmic norm bound and divide by \(2d_jr_j\).
Since \(\liminf r_j/N_j\ge r>0\) by [C636, (1)](Yin_C_A0636_v1.md#zero-atom-upper-semicontinuity-and-omitted-zero-microstate-bounds), taking the lower limit proves (f).

### An obstruction for projections

Suppose \(P,Q\) satisfy the hypotheses of [C464, (1)](Yin_C_A0464_v1.md#statement), including denominators prime to \(p\), with \(\operatorname{tr}Q>\operatorname{tr}P\).
No models as above with \(p\nmid q\) can exist.
In fact this exclusion permits varying unbounded denominators \(q_j\) prime to \(p\) if (c) is imposed directly.

For the proof lift all the fixed rational entries to word matrices with the same denominators.
For either projection \(D=P,Q\), its evaluation \(D_j\) has \(D_j^2-D_j\) of rank \(o(N_j)\) by (c).
The norms are uniformly bounded and the traces divided by \(N_j\) tend to \(\operatorname{tr}D\).
On the invariant kernel of \(D_j^2-D_j\) the operator is idempotent.
Its rank there equals its trace there, and both differ from the full values by \(o(N_j)\), by the codimension and norm bounds.
Hence \(\operatorname{rank}D_j/N_j\to\operatorname{tr}D\).

When \(q_j\) varies the minor argument alone need not control a single embedding, so use reduction of the idempotents.
In \(\mathcal O_{K_j}\) take a maximal ideal containing \(p\) and reduce the matrices to its residue field.
Such an ideal exists since \(1/p\) is not an algebraic integer, and the residue field has characteristic \(p\).
An algebraic integer divided by a rational integer prime to \(p\) can be reduced, and reduction cannot increase rank by the minor criterion.
The rank of \(D_j\) also decreases by at most \(o(N_j)\).
Indeed the reduced \(I-D_j\) has rank at most the characteristic-zero rank of \(I-D_j\), which is \(n_D N_j-\operatorname{rank}D_j+o(N_j)\) by the same restriction to the invariant kernel, where \(n_D\) is the size of \(D\).
The two reduced matrices still sum to the identity.
Now lift the factors of C464 (1) to integral words and include the correction divisible by \(p\) as in the proof of (f).
Reduction gives a factorization of the reduced \(Q_j\) through the reduced \(P_j\) up to rank \(o(N_j)\), contradicting the strict trace inequality.
For an identity over a finite extension of \(\mathbb F_p\) first restrict scalars as in C464.
Thus the [unextended incidence group in C464](Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) already excludes all odd common denominators under (c).
The same reasoning applies to any modified incidence input establishing that comparison.
It excludes neither arbitrary unitary approximations nor unbounded odd denominators without (c).

### Finite sets of entries, including transcendental values

A second version of (f) needs no algebraic-integer or conjugation hypothesis.
Suppose the generating tuples are unitary and have the same regular trace limit, and all their entries belong to a single finite set of complex numbers, allowed to depend on the sequence.
The minimum modulus of a nonzero entry gives a uniform bound on the number of nonzero entries per row and column by unitarity.
Entries in the adjoints still belong to a fixed finite set.
For each fixed word the same two properties therefore hold for its difference from the identity, with bounds depending on the word.
For a relator this difference tends to zero in normalized Hilbert–Schmidt norm.
If the word difference is ever nonzero, its minimum possible nonzero entry modulus forces only \(o(N_j)\) nonzero entries.
This proves (c), also when the differences are identically zero.

Let \(E\) be the field generated over \(\mathbb Q\) by this finite set and its complex conjugates.
From the generators choose a maximal algebraically independent tuple \(x\).
All remaining generators are algebraic over \(\mathbb Q(x)\), so \(E\) is a finite extension of this rational function field, of degree \(d\).
In a fixed basis the multiplication matrices embed \(E\) into \(M_d(\mathbb Q(x))\).
Replacing entries by blocks multiplies every rank by \(d\), by restricting the underlying linear maps to the smaller field.
There is one nonzero \(D\in\mathbb Z[x]\) clearing the denominators of the images of every generating entry and its complex conjugate.

For a fixed \(B\) take the images of \(X_j=B(U_j)\) and multiply by \(D^{L(B)}\).
Use the sum of absolute integer coefficients for a polynomial norm and the maximum row sum of these norms for matrices over \(\mathbb Z[x]\).
This matrix norm is submultiplicative by the triangle inequality and convolution of coefficients.
Take \(C\ge1\) bounding the norm of \(D\) and the matrix norms of every generator and inverse after the replacement by blocks and multiplication by \(D\).
Such \(C\) exists by the finite set of entries and uniform row sparsity.
Each product representing a word of length \(h\) can be multiplied by \(D^{L(B)-h}\) after using its \(h\) cleared factors.
Hence the cleared \(B\) matrix has norm at most
\[
                          C_B=C^{L(B)}\|B\|_{\ell^1}.
\]
Take \(D_0\) to be the positive gcd of the integer coefficients of \(D\).

For each sufficiently large \(j\) choose a nonzero minor of order \(d r_j\) of this cleared matrix and call its polynomial \(F_j\).
Each coefficient has absolute value at most \(C_B^{d r_j}\), by the determinant expansion and submultiplicativity of the coefficient norm.
Taking this same minor in each of \(t_p\) copies gives \(F_j^{t_p}\).
The column expansion in (f), now over \(\mathbb Z[x,1/D]\), shows that
\[
  p^{(t_p d r_j-d b_p N_j-o(N_j))_+a_p}
\]
divides this power there, where the subtracted error denotes a nonnegative integer rank bound.
The exponent of \(p\) dividing the content of a product of nonzero integer polynomials is the sum of those of the factors, by first dividing out these powers and using that \(\mathbb F_p[x]\) has no zero divisors.
Hence clearing a power of \(D\) costs nothing for the allowed primes.
Using any nonzero coefficient of \(F_j\) and dividing by \(d r_j\) now gives (h) as in (f).
The argument includes an empty tuple \(x\).
A sequence at vanishing normalized Hilbert–Schmidt distance from unitary tuples with this finite set of entries obeys the same necessary inequality (h).
Indeed replacing the tuples preserves the regular trace limit by telescoping the products on each fixed word.

## Current assessment

[Selected decision](#decision-reviewed-model-congruences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:32 |
| status | open |
| reason | The candidate proof removes the kernel restriction and compares conjugate traces and simultaneous congruences, including the example with biased traces. It awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Singular limits, varying fields, the relator and word length tests, the projection comparison, and the bound for entries from a finite set. |
| argument | [Argument](#argument) | Whole argument including (a)–(f), (h), the diagonal example and simultaneous divisibility of minors. |
| dependency | [C636](Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds) | Model normalization, moment convergence, embedding properties, arithmetic norm calculation and the bounded field degree comparison being extended. |
| dependency | [C467](Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Monomial action on phased basis vectors, Cartesian powers, and the selected characters for the nonsofic example with a failed rank condition. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation trace criterion on a free presentation for soficity and the quotient models. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [C464](Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) | Reduction of scalars and the strict projection comparison on the incidence group before the extension. |
| support | [C606](Yin_C_A0606_v1.md#why-the-strict-tests-are-exact-on-locally-finite-p-groups) | Earlier column expansion and Cauchy–Binet argument on a finite lattice. |
| support | [Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1) | Attribution of the elementary Kronecker argument on powers, proved here. |

### Decision reviewed-model-congruences

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:50 |
| status | proved |
| reason | Common arithmetic ranks and field norms give the trace and congruence bounds. The finite-order conclusion after (d) retains (c), just as the infinite-order estimate does. The independent review covers the singular case and the limits of the two models. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Singular limits, varying fields, the relator and word length tests, the projection comparison, and the bound for entries from a finite set. |
| argument | [Argument](#argument) | Whole argument including (a)–(f), (h), the diagonal example and simultaneous divisibility of minors. |
| dependency | [C636](Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds) | Model normalization, moment convergence, embedding properties, arithmetic norm calculation and the bounded field degree comparison being extended. |
| dependency | [C467](Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Monomial action on phased basis vectors, Cartesian powers, and the selected characters for the nonsofic example with a failed rank condition. |
| dependency | [BS15](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation trace criterion on a free presentation for soficity and the quotient models. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [C464](Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) | Reduction of scalars and the strict projection comparison on the incidence group before the extension. |
| support | [C606](Yin_C_A0606_v1.md#why-the-strict-tests-are-exact-on-locally-finite-p-groups) | Earlier column expansion and Cauchy–Binet argument on a finite lattice. |
| support | [Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1) | Attribution of the elementary Kronecker argument on powers, proved here. |
| support | [BS15, p. 5](../literature/pdf/BS15.pdf#page=5) | Attribution for the measure statement (a), using Proposition 2.6(1) with [Proposition 1.1 and §1.3](../literature/pdf/BS15.pdf#page=3) and [Proposition 4.1](../literature/pdf/BS15.pdf#page=9) as checked in R592. |
| review | [R592](../audits/reviews/Yin_R_A0592_v1.md#finding) | Independent review of the entire statement and argument, including (c) for both orders of elements, the examples and the source attribution for (a). |
