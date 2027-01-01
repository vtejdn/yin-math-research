---
author: Yin
---

# An exact price at one positive scale using only the individual columns of the original convolution

On 1 January 2027 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) I wanted to remove the auxiliary free incidence matrix from [C2874](Yin_C_A2874_v1.md#an-explicit-calibration-at-every-scale).
In the comparison below we use the original matrix on direct copies.
We copy only the site of a single coefficient to the two tensor factors.
The key is to change the norm ratios below exponent two while preserving the energies of almost all columns.
The same orthogonal word can approach the optimum in both quantities.

## Statement

### A single coefficient at two sites

Let \(T\in M_k(\mathbb ZG)\) for any discrete group \(G\).
Write \(\mathrm t\) for the group trace summed on the diagonal, \(\nu\) for the trace of the kernel projection, and \(\mathcal P(T)\) for the logarithmic integral on the positive singular values omitting the kernel.
Take a fixed scale \(u>0\) and set \(p=u/(1+u/2)\in(0,2)\).
For a nonzero finite real coefficient column \(q\), set
\[
           \phi_p(q)=\log\frac{\|q\|_p}{\|q\|_2}
                =\frac1u H_{p/2}\left((|q_x|^2/\|q\|_2^2)_x\right).
\]
Here \(x\) includes all matrix coordinates and group labels.
Use natural logarithms and the sum of absolute \(p\)-th powers raised to \(1/p\), also for \(p<1\).
This is [C2874 (1)](Yin_C_A2874_v1.md#price-of-a-copied-index) with a single column.
Equivalently it is the archimedean expression at scale \(u\) on the diagonal array with entries \(q_x\), divided by \(u\) and centered by \(\log\|q\|_2\).
Only the scalar and direct sum rule of [OpenAI, Theorem A.1, p. 6](../literature/pdf/Ope26k.pdf#page=6) enters that interpretation for rational columns.
The displayed real formula defines all quantities here.

Use precisely the [orthogonal words and choice of extension \(J\) of C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
In particular \(J=G*\mathbb F_2\) always works.
A word \(Q\) on \(N=kd\ge5\) coordinates uses permutations, signs, diagonal shifts by group elements and the reflection \(I_4-\mathbf1\mathbf1^{\mathsf T}/2\) on four coordinates.
Use columns \(q_i=Qe_i\) at the identity, so \(\|q_i\|_2=1\).
On \(d\) direct copies put \(T_d=T^{\oplus d}\) and
\[
              T_{d,s}q=(T_d q,s q), \qquad s>0 .
\]
We also allow \(s=0\) when \(T\) is injective, dropping the second block.

Define
\[
 \begin{split}
 K_p(T)&=\sup_{f\ne0}\frac{\|Tf\|_p}{\|f\|_p},\\
 K_{p,s}&=(K_p(T)^p+s^p)^{1/p},\\
 \mathcal B_{p,s}(T)&=\sup_{d,Q}\frac1{kd}\sum_{i=1}^{kd}
                  \big(\phi_p(T_{d,s}q_i)-\phi_p(q_i)\big).
 \end{split}
\]
For \(K_p(T)\) use finitely supported real columns on the original group with \(k\) coordinates.
It is finite, and for \(0<p\le1\) it is the largest \(p\)-norm of a column of \(T\) at the identity.
Then
\[
 \boxed{\displaystyle
          \mathcal B_{p,s}(T)=\log K_{p,s}
                          -\frac1{2k}\mathrm t\log(T^*T+s^2 I) .}       \tag{1}
\]
Infinite positive values on the left are allowed.
The case \(s=0\) in (1) gives \(\log K_p(T)-\mathcal P(T)/k\) for an injective \(T\).

For every \(T\), including singular matrices, one has
\[
 \boxed{\displaystyle
   -\frac{\mathcal P(T)}k
     =\sup_{j\ge1}\left\{\mathcal B_{p,2^{-j}}(T)
              -\log K_{p,2^{-j}}-\frac{\nu}{k}j\log2\right\}.}          \tag{2}
\]
The coefficient \(\nu/k\) is itself the limit of
\((\mathcal B_{p,2^{-j}}(T)-\log K_{p,2^{-j}})/(j\log2)\).

In particular take \(u=2\), so \(p=1\) and \(K_1(T)\) is the largest absolute column sum after collection.
For injective matrices the **supremum of the mean increase of Rényi entropy of order one half** in the normalized squared coefficients is precisely
\[
                     2\log K_1(T)-2\mathcal P(T)/k .
\]
Thus a bound on the mean increase, uniform in the word and multiplicity for the same injective input, is equivalent to finiteness for that input.
For arbitrary inputs use (2), keeping the indicated kernel term.
A uniform bound on the corrected mean in (2) depending on \(k\) and total absolute coefficient sum is equivalent to the corresponding lower bound in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), including explicit bounds when given.
The identities apply within any prescribed class of original groups.
The words act over the allowed \(J\), which is torsion-free for torsion-free \(G\).
They require no integral inverse on finite restrictions.

### Simultaneous approximation

For the given \(p,s\), let \(Q_0\) be any one word on \(N_0=kd_0\ge5\) coordinates and prescribe arbitrary nonzero finite real columns \(f_i\) on \(G\) of size \(k\), one for each \(1\le i\le N_0\).
There are words on larger direct multiplicities with a fraction tending to one of their columns partitioned equally into types \(1,\ldots,N_0\).
On these columns \(q\) of type \(i\), uniformly within type, one can approach both
\[
        \|T_{d,s}q\|_2\longrightarrow\|T_{d_0,s}Q_0e_i\|_2,\qquad
        \frac{\|T_{d,s}q\|_p}{\|q\|_p}
                     \longrightarrow\frac{\|T_{1,s}f_i\|_p}{\|f_i\|_p}. \tag{3}
\]
The remaining columns have bounded logarithms of both quantities along this sequence.
In particular even imposing near attainment of the largest allowed \(p\)-norm ratio on almost every column does not prevent approximation of the infimum of the mean logarithmic Hilbert norm.

## Argument

### Adding a small prescribed column in one copy

Fix \(Q_0\) and the \(f_i\).
Take \(l\) repetitions of \(Q_0\) followed by one extra copy of \(k\) coordinates.
Call these the main coordinates and the last copy, respectively.
In this block there are \(l d_0+1\) copies of the original convolution.
Use the block orthogonal operator
\[
                 U_\delta=(Q_0^{\oplus l}\oplus I_k)R_\delta .
\]
First allow arbitrary ordinary rotations along with the group shifts.
For each main column \(j\) of type \(i\), where \(i\) is its index in \(Q_0\), require
\[
                R_\delta e_j=e_j+\delta(0,f_i)+O(\delta^2)
                                  \qquad(\delta\downarrow0).           \tag{4}
\]
To do this for a coefficient \(a\) at group label \(g\) in coordinate \(b\) of \(f_i\), use the two-coordinate rotation on \(j\) and the last copy's slot \(b\)
\[
       \begin{pmatrix}
          \cos(\delta a)&-\sin(\delta a)\,g^{-1}\\
          \sin(\delta a)\,g&\cos(\delta a)
       \end{pmatrix}.
\]
It is the conjugate of an ordinary rotation by the shift on the second slot.
Multiply over all nonzero coefficients and all main columns in any fixed order.
The derivatives at zero add.
In column \(j\) only the rotations using \(j\) contribute to that derivative.
This proves (4), with all error coefficients supported in one finite set for fixed \(l,Q_0,f_i\).
In particular the expansions hold coefficientwise on that set for every \(p\) considered.

Write a column of \(U_\delta\) as \((x,y)\) in main and last coordinates.
For main columns, \(x\) tends to the corresponding copy of \(Q_0e_i\) and \(y/\delta\to f_i\).
For a last column, \(x\to0\) and \(y\to e_b\) in the last copy.
Thus at all sufficiently small fixed \(\delta>0\), every \(y\) is nonzero.
So is \(T_{1,s}y\), by the condition on \(s\) and by injectivity passing to the extension over right cosets when \(s=0\).

### Spreading only the last copies

Now repeat \(U_\delta\) on \(h=4^a\) blocks and on the **output** of these words mix the \(h\) last copies by a real orthogonal matrix with entries of magnitude \(h^{-1/2}\), acting identically on the \(k\) types.
One may take the \(a\)-fold tensor power of the four-coordinate reflection itself.
Leave all main copies unmixed.
Call the resulting matrix \(Q'\), with \(d=h(l d_0+1)\).

This mixing commutes with the repeated convolution and is orthogonal.
For a resulting column \(q\) from \((x,y)\) we therefore have
\[
 \begin{split}
 \|T_{d,s}q\|_2^2
      &=\|T_{l d_0,s}x\|_2^2+\|T_{1,s}y\|_2^2,\\
 \|q\|_p^p&=\|x\|_p^p+h^{1-p/2}\|y\|_p^p,\\
 \|T_{d,s}q\|_p^p&=\|T_{l d_0,s}x\|_p^p
                         +h^{1-p/2}\|T_{1,s}y\|_p^p .
 \end{split}                                                          \tag{5}
\]
In the last identity both output blocks are split by copies.
As \(h\to\infty\), \(1-p/2>0\) forces the norm ratio to tend to \(\|T_{1,s}y\|_p/\|y\|_p\).
Then \(\delta\downarrow0\) gives the two limits in (3) for each main column.
For a last column the respective limits are \(\|T_{1,s}e_b\|_2\) and \(\|T_{1,s}e_b\|_p\).
All limiting numbers are positive and finite for this fixed starting word and these fixed \(f_i\).
The fraction of last columns is \(1/(l d_0+1)\).

For each fixed \(l,\delta,h\) the matrix \(Q'\) is a product of the permitted shifts and ordinary orthogonal matrices.
The [ordinary rotation argument of C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) allows approximation of these matrices by actual dyadic words in the full dimension.
These replacements use no extra group shifts.
Thus at this finite stage the supports of all columns and their images stay in a fixed finite set.
All ratios and logarithms above are continuous in the coefficients there, even for \(p<1\).
First choose \(l\) growing, then at each \(l\) choose \(\delta\) sufficiently small for the limiting expressions after \(h\to\infty\), then \(h\) sufficiently large and finally the ordinary approximations sufficiently accurate.
For example one can require errors at each of these last three steps below \(1/l\) in the logarithms for all columns at once.
This proves (3) and the bound on the exceptional columns.

### Taking the two extrema together

For \(p\le1\) use \(|a+b|^p\le |a|^p+|b|^p\) on a linear combination of individual site columns of the convolution.
Each site column is a right translate of one of the \(k\) columns at the identity.
This proves the stated formula for \(K_p(T)\), since any single column is a test.
For \(1<p<2\), the total absolute coefficient sum bounds \(K_p(T)\) by the triangle inequality for translated matrix units.
The bound by \(K_p(T)\) passes unchanged to direct sums and group extensions by summing \(p\)-th powers over copies and right cosets.
Adding the second output block therefore gives the exact upper ratio \(K_{p,s}\) on finite columns.

Since \(\|q_i\|_2=1\), the summand in the definition of \(\mathcal B_{p,s}\) is
\[
          \log\frac{\|T_{d,s}q_i\|_p}{\|q_i\|_p}
                         -\log\|T_{d,s}q_i\|_2 .                       \tag{6}
\]
On the other hand
\[
          \inf_{d,Q}\frac1{kd}\sum_i\log\|T_{d,s}q_i\|_2
                        =\frac1{2k}\mathrm t\log(T^*T+s^2 I).          \tag{7}
\]
For \(s>0\) use [C2870 v2 (1)–(2)](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) with
\(f(x)=\log(1+x/s^2)\), adding the constant \(\log s\) after division by two.
Indeed the column energy before adding \(s^2\) is precisely \(z_i(Q)\) there.
For \(s=0\) use [C2870 v2 (4)](Yin_C_A2870_v2.md#the-omitted-zero-logarithm).

Taking separate bounds in (6) gives the upper bound in (1).
For any word \(Q_0\) in (7) and any single nonzero \(f\) for the first ratio, apply (3) with all \(f_i=f\).
The resulting averages in (6) converge to
\[
          \log\frac{\|T_{1,s}f\|_p}{\|f\|_p}
                      -\frac1{kd_0}\sum_i\log\|T_{d_0,s}Q_0e_i\|_2 .
\]
The bounded logarithms on the exceptional fraction justify discarding that fraction.
Now optimize over \(f\) and \(Q_0\) independently, including arbitrarily negative means if (7) is \(-\infty\).
This proves (1).

### Removing the kernel

At \(s=2^{-j}\), subtracting \(\nu j\log 2/k\) from the negative of (7) deletes precisely the mass at zero.
On the positive singular values \(x\), the integrand \(-\tfrac12\log(x^2+2^{-2j})\) increases to \(-\log x\) and is bounded below by a finite constant depending on \(T\).
This gives (2) by monotone convergence with that constant removed.
Dividing the original integrand by \(j\log2\) instead gives the indicator of zero in the limit, with a uniform absolute bound on the spectrum.
Dominated convergence proves the assertion about the kernel coefficient.
This calculation also covers \(T=0\) with \(s>0\).

At \(p=1\), \(\phi_1\) is half the indicated entropy.
Both the scale and the column bound in the comparison are explicit, with \(1\le K_1(T)\le\|T\|_1\) for nonzero integral \(T\) in the total coefficient convention.
Equations (1) and (2) thus give the claimed transfers with the original complexity.
They do not give a uniform bound on the mean itself.

## Current assessment

[Selected decision](#decision-reviewed-single-column)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The one-column formula at each fixed positive scale on the original input, the kernel correction, the entropy comparison and the independent prescription of finite column ratios. |
| argument | [Argument](#argument) | Small rotations into one copy, flat mixing among repeated last copies, the simultaneous limits and the trace formula. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The word class, approximation by ordinary rotations and the exact infimum of mean logarithmic Hilbert norms. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | The copied price for one column and comparison with the incidence construction. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 for the scalar and direct sum interpretation at the complex place. |

### Decision reviewed-single-column

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:39 |
| status | proved |
| reason | Small prescribed components spread over repeated last copies attain the finite-column ratio without changing the mean energy cost in the limit. The regularized identity gives exactly the kernel correction and preserves the original complexity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The one-column formula at each fixed positive scale on the original input, the kernel correction, the entropy comparison and the independent prescription of finite column ratios. |
| argument | [Argument](#argument) | Small rotations into one copy, flat mixing among repeated last copies, the simultaneous limits and the trace formula. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | The word class, approximation by ordinary rotations and the exact infimum of mean logarithmic Hilbert norms. |
| support | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | The copied price for one column and comparison with the incidence construction. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 for the scalar and direct sum interpretation at the complex place. |
| review | [R2869](../audits/reviews/Yin_R_A2869_v1.md#finding) | The complete statement and argument, simultaneous limits, extreme values and the specified mathematical and source inputs. |
