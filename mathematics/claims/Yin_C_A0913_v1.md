---
author: Yin
---

# One sequence testing weak containment of the regular free pair

For two unitary operators the test of weak containment asks for a norm inequality on every group polynomial.
One sequence of scalar rational polynomials suffices.
Its values are positive contractions in every unitary representation.
The two possible limits of the norms are separated by an exponential estimate in a linear word budget.
The same sequence distinguishes all the faithful alternatives on the fixed torsion-free amalgam of [C834](Yin_C_A0834_v1.md#statement).

## Statement

### A norm dichotomy

Write \(F=\langle u,v\rangle\) for the free group of rank two and \(\lambda\) for its regular representation.
For a unitary representation \(\pi\) on a nonzero Hilbert space, write \(\lambda\prec\pi\) if
\[
             \|\lambda(p)\|\le\|\pi(p)\|\qquad(p\in\mathbb C F).
\]
There is a computable sequence \(P_n\in\mathbb Q F\), \(n\ge1\), supported in the ball of symmetric word length \(24n+12\), with \(0\le\pi(P_n)\le I\) in **all** such representations and
\[
 \begin{split}
       \|I-\lambda(P_n)\|&\le4\cdot 2^{-n},\\
       \lambda\prec\pi &\ \Longrightarrow\
                 1-4\cdot 2^{-n}\le \|\pi(P_n)\|\le1,\\
       \lambda\not\prec\pi &\ \Longrightarrow\
                 \|\pi(P_n)\|\le C_\pi 2^{-c_\pi n}
                      \quad\text{for some }C_\pi,c_\pi>0 .
 \end{split}                                                       \tag{1}
\]
The computation produces the polynomials, with no requirement of deciding the case or finding the constants from a description of a representation.
The middle line only estimates the norm.
For example a direct sum of the regular and a failing representation need not converge to the identity in operator norm.

### The two markings

Every competing pair constructed in [C833](Yin_C_A0833_v1.md#statement) and thus the restriction to \(F\) of each substituted representation in [C834](Yin_C_A0834_v1.md#simultaneous-alternatives) falls in the last case.
There is no uniform convergence to zero over these pairs.

On the group of C834 the same \(P_n\) are ordinary polynomials in the four marks \(u,v,a,b\) **without inverse letters**, of degree at most \(17(24n+12)\).
They give norm convergence to the identity at the regular representation of that group and to zero at each competing representation.

On the free pair alone no sequence of ordinary polynomials in \(u,v\) without inverses can give even convergence in tracial \(L^1\) to the identity at the regular pair and to zero at a single such competing pair.
Nevertheless there is one sequence of such polynomials, with rational complex coefficients, that gives these limits in measure simultaneously for all the pairs.

## Argument

### Averaging a polynomial with zero regular trace

Identify the regular trace \(\tau\) with the coefficient at the identity.
Suppose \(x\in\mathbb C F\) has \(\tau(x)=0\) and length at most \(m\).
For \(n\ge1\) use the \(2^n\) positive words \(t\) in \(u,v\) of length \(n+1\) ending in \(u\).
Set
\[
        s=v^{m+1}u^{m+1},\qquad
        D_{m,n}(x)=2^{-n}\sum_t t s x s^{-1}t^{-1}.
\]
Then
\[
                   \|\lambda(D_{m,n}(x))\|
                         \le 2^{1-n/2}\|\lambda(x)\|.               \tag{2}
\]
Indeed for every nonidentity word in the support, conjugation by \(u^{m+1}\) produces a word beginning and ending with powers of \(u\) of nonzero exponent.
This includes the case of a pure power.
Thus conjugation by \(s\) produces a word beginning in \(v\) and ending in \(v^{-1}\).
The outer conjugation adds the full prefix \(t\) and suffix \(t^{-1}\).
Let \(E_t\) project onto the words starting with \(t\).
Left multiplication by each of these conjugated words carries the complement of \(E_t\) into \(E_t\), since the entire suffix \(t^{-1}\) cannot cancel.
The \(E_t\) have mutually orthogonal ranges.
For the sum of the conjugated operators on the complements use orthogonality of their **output** ranges.
For the sum on the \(E_t\) use orthogonality of the **input** spaces and Cauchy–Schwarz.
Each part before division has norm at most \(2^{n/2}\|\lambda(x)\|\), giving (2).
This uses the splitting in the [free group norm estimate of C834](Yin_C_A0834_v1.md#a-reduced-norm-test) with one prefix for the whole support.

### A fixed contraction for each failing representation

If \(\lambda\not\prec\pi\), there is an \(r\in\mathbb Q(i)F\) with
\[
               \|\lambda(r)-I\|<1/10,\qquad \|\pi(r)\|<1/10 .        \tag{3}
\]
To see this, choose \(p\) witnessing failure and \(y=p^*p\).
Then \(\|\lambda(y)\|>\|\pi(y)\|\).
Take a number \(b\) strictly between these norms.
The spectral projection of \(\lambda(y)\) above \(b\) has positive trace \(\delta\) by faithfulness, so \(\tau(y^k)\ge\delta b^k\).
The norm of \(y^k/\tau(y^k)\) at \(\pi\) tends to zero.
Fix \(k\) making it less than \(1/20\).
Average this polynomial by \(D_{m,l}\) for its actual length \(m\) and sufficiently large \(l\).
The norm bound at \(\pi\) persists, and (2) applied after subtracting the identity makes the regular distance to the identity less than \(1/20\).
Rounding coefficients in the sum of absolute values proves (3).

Enumerate **all** \(r\in\mathbb Q(i)F\) effectively.
For each one choose a positive integer \(M\ge\|r\|_1^2\) by rational arithmetic, using the sum of the absolute real and imaginary parts as an upper bound for the coefficient norm.
Define
\[
          S=I-(I-r^*r/M)^{8M},\qquad
          T=\left(\frac{S\overline S+\overline S S}{2}\right)^2,      \tag{4}
\]
where the bar conjugates coefficients only.
Both \(S,\overline S\) are positive contractions in every representation, by the coefficient bound and (4) applied also to \(\bar r\).
Thus the average inside the square is a self-adjoint contraction, and \(T\in\mathbb Q F\) is a positive contraction.

Whenever (3) holds, \(\lambda(r^*r)\ge0.81 I\), so
\(\|I-\lambda(S)\|\le e^{-8\cdot0.81}<1/100\).
The same holds for \(\bar S\) by conjugation in the regular basis.
The average inside the square is within \(2/100\) of the identity at \(\lambda\).
At \(\pi\) it has norm at most \(\|\pi(S)\|\le8\|\pi(r)\|^2<8/100\).
Consequently for some fixed term of the list \(T_j\) from (4),
\[
                \lambda(T_j)\ge(7/8)I,\qquad
                \pi(T_j)\le(1/8)I .                               \tag{5}
\]
Only the existence of this index was proved using \(\pi\).

### Combining the tests by finite arithmetic

Number the list starting at one and write \(l_j\ge1\) for the larger of one and the length of \(T_j\), counting the zero polynomial as length zero.
For an integer \(d\ge1\) let
\[
        f_d(t)=\sum_{d/2<h\le d}\binom dh t^h(1-t)^{d-h}.
\]
On \([0,1]\) this lies in \([0,1]\).
On \([0,1/8]\) it is at most \(2^d(1/8)^{d/2}=2^{-d/2}\), and on \([7/8,1]\) its complement is at most the same number.

At step \(n\) take the indices with \(d=d_{j,n}=\lfloor n2^{-j}/l_j\rfloor\ge2(j+4)\).
There are only finitely many to check, since \(l_j\ge1\).
Form \(H_{j,n}=f_d(T_j)\) and keep it only if
\[
                        \tau((I-H_{j,n})^2)\le2^{-2(j+4)}.         \tag{6}
\]
This test uses exact rational coefficients and reduction of free words.
Take \(Z_n\) to be the product of those kept in increasing order, with the empty product equal to the identity.
Its length is at most \(\sum_j d_{j,n} l_j\le n\).
It is a contraction in every representation, with no commutation assumed.
Telescoping the product at the regular representation and using (6) gives
\[
             \|I-\lambda(Z_n)\|_2\le\sum_{j\ge1}2^{-j-4}=1/16 .
\]
Thus
\[
      t_n=\tau(Z_n^* Z_n)\ge (15/16)^2>1/2,\qquad
      A_n=Z_n^*Z_n/t_n
\]
is defined over \(\mathbb Q F\), has trace one, length at most \(2n\) and lies in \([0,2I]\) in every representation.

For each failing representation take a fixed \(j\) in (5).
For all sufficiently large \(n\) its factor passes (6) by spectral calculus at \(\lambda\), and has norm at most \(2^{-d_{j,n}/2}\) at \(\pi\).
Thus \(\|\pi(A_n)\|\le2\cdot2^{-d_{j,n}}\).
No rates at other representations enter this estimate.

### Recovering the identity in regular norm

Set \(Y_n=D_{2n,n}(A_n)\) and \(P_n=2Y_n-Y_n^2\).
Averaging preserves the interval \([0,2I]\) in every representation.
The last scalar polynomial maps that interval into \([0,I]\) and is bounded above by twice its argument.
It follows that \(\|\pi(P_n)\|\le4\cdot2^{-d_{j,n}}\) eventually in the failing case, proving the last line of (1) with \(c_\pi=2^{-j}/l_j\) and with a suitable initial constant.
Since \(\|\lambda(A_n)-I\|\le1\), (2) applied to \(A_n-I\) gives
\[
            \|I-\lambda(P_n)\|=\|I-\lambda(Y_n)\|^2\le4\cdot2^{-n}.
\]
This implies the middle line of (1) by its defining norm inequality.
The length of \(Y_n\) is at most \(2n+2(n+1+4n+2)=12n+6\), giving the asserted budget.
All operations producing \(P_n\) use finite rational arithmetic on words.

### An average with different norm limits

Use the [transport of C833](Yin_C_A0833_v1.md#a-small-change-in-the-original-von-neumann-algebra).
For its parameter \(0<\alpha<1\) and its positive integer \(N\) write
\[
           W=\left(v\,\frac{v+\alpha}{I+\alpha v}\right)^N .
\]
This is a norm limit of Laurent polynomials in \(v\), uniformly for unitary inputs by the geometric series.
At the regular pair \(h=uW^*\) is Haar and free from \(v\).
At the competing pair \(h=UW^*\) is free from \(v\) with \(\tau(h^q)=c_q=(1+3(-1/3)^q)/4\ne0\) for the corresponding \(q\ge2\).
Use the respective tracial realizations and traces for the next average.

In both representations
\[
       \frac1l\sum_{j=1}^l v^j h^q v^{-j}
                          \longrightarrow \tau(h^q)I
                          \quad\text{in operator norm}.            \tag{7}
\]
Indeed set \(d=h^q-\tau(h^q)I\).
The trace Hilbert space of \(h,v\) is the orthogonal sum of the constants and the alternating centered tensor spaces of the two algebras, by freeness.
The tensor inner product follows by centering the product of adjacent letters in the inner product of two words and iterating, and density follows by expansion of polynomials.
In the centered \(v\)-space use the orthonormal basis \(v^m\) for \(m\ne0\).
Let \(E_j\) project onto the words starting with \(v^j\), including that single letter.
For an input orthogonal to \(E_j\), left multiplication by \(v^{-j}\) leaves words starting with a nonzero power of \(v\), first on the indicated spanning words and then by closure.
Left multiplication by \(d\) prefixes a centered letter from the other algebra, and \(v^j\) then places the image in \(E_j\).
The input and output estimates of (2) give \(2\|d\|/\sqrt l\) for the norm of the centered average, proving (7).
Left multiplication in this trace representation has the original operator norm by faithfulness.

The limits in (7) are zero at the regular pair and \(c_q I\) at the competitor.
Subtract \(c_q I\) from the averages.
Were \(\lambda\prec\pi\), the defining inequality would also apply to these expressions by the common norm approximations for \(W\).
This is impossible by the two limits.
The [transport to the group](Yin_C_A0834_v1.md#transport-from-the-free-pair) has precisely the stated restriction, and the regular group representation restricts to copies of the regular free pair on the right cosets.
For each fixed polynomial the competing norms approach its regular norm as \(q\to\infty\), by the norm perturbation in C833.
Thus the supremum of the competing norms of \(P_n\) is at least \(\|\lambda(P_n)\|\) for each \(n\), precluding uniform convergence to zero.

### Removing inverse letters

In the [group of C834](Yin_C_A0834_v1.md#group-and-trace), \(a^2,b^2\) are commuting translations, each inverted by conjugation by the other generator.
Consequently
\[
    w=b a^4 b\, a b^4 a
         =a^{-4} b^2 b^{-4}a^2 = a^{-2}b^{-2},\qquad
    a^{-1}=a b^2 w .
\]
Since \(a\) inverts \(u,v\) by conjugation, each of \(u^{-1},v^{-1}\) is a positive word of length \(17\) in the four marks.
Substitution gives the stated ordinary polynomials.

For the free pair on its own, every positive word of nonzero length has trace zero at the competing pair.
If it includes \(U\), rotate it cyclically to a product of blocks \(U v^j=h W v^j\) with \(j\ge0\).
Here \(h\) is centered since \(q\ge2\), and \(W v^j\) is centered since its power series has zero constant coefficient and \(v\) is Haar.
Freeness gives zero.
Powers of \(v\) alone give the same answer.
Thus the trace of every ordinary polynomial equals its constant term in both laws, excluding the two different \(L^1\) limits.

Finally the two generator marginals are Haar at all these representations.
For each \(P_n\) replace inverse letters by the same rational complex polynomial approximations to the inverse on the circle, using the [finite word approximation of C909](Yin_C_A0909_v1.md#replacing-the-inverse-letters).
More explicitly, on the circle each approximation differs from the inverse by a term of norm at most \(\eta\) and another supported on a set of Haar mass at most \(\eta\).
These choices exist by [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law).
Dropping the latter terms changes the resulting evaluation by rank at most \(\eta\) times the total number of inverse occurrences, by telescoping and the rank bounds.
The remaining norm error tends to zero as \(\eta\to0\) at fixed \(n\), uniformly over these unitary evaluations, by telescoping with factors bounded by \(1+\eta\).
Choose \(\eta\) making both errors below \(1/n\).
This gives the common measure limits.
Only the sequence in (1) and its exact four-mark substitution carry the norm and length estimates.

## Current assessment

[Selected decision](#decision-reviewed-free-norm-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:13 |
| status | open |
| reason | Verify a single effective norm test for all representations of a free pair and determine the effect of removing inverse letters on both markings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One computable rational sequence of positive contractions, linear word budget and both exponential alternatives, followed by every indicated tracial realization and the two choices of marks. |
| argument | [Argument](#argument) | Common-prefix averaging, approximation of a separating power, rational real contractions, trace test, majority polynomials, conjugation in the free product and the exact positive words in the extension. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | The competing pair as a product with a function of the Haar mark, centered powers, the nonzero moment and closeness on the fixed generators. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The group relations, restriction of the representations and the input and output estimate with orthogonal prefixes. |
| dependency | [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable measure approximation by polynomials without the adjoint, with rational complex coefficients. |
| dependency | [C909](Yin_C_A0909_v1.md#replacing-the-inverse-letters) | Rank and norm estimates for finite sums of words after inverse replacement. |

### Decision reviewed-free-norm-test

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:18 |
| status | proved |
| reason | A finite trace check keeps a separating factor in a noncommuting product. Regular averaging restores the norm estimate at linear cost in word length. The two markings give different conclusions without inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One computable rational sequence of positive contractions, linear word budget and both exponential alternatives, followed by every indicated tracial realization and the two choices of marks. |
| argument | [Argument](#argument) | Common-prefix averaging, approximation of a separating power, rational real contractions, trace test, majority polynomials, conjugation in the free product and the exact positive words in the extension. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | The competing pair as a product with a function of the Haar mark, centered powers, the nonzero moment and closeness on the fixed generators. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The group relations, restriction of the representations and the input and output estimate with orthogonal prefixes. |
| dependency | [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable measure approximation by polynomials without the adjoint, with rational complex coefficients. |
| dependency | [C909](Yin_C_A0909_v1.md#replacing-the-inverse-letters) | Rank and norm estimates for finite sums of words after inverse replacement. |
| review | [R870](../audits/reviews/Yin_R_A0870_v1.md#finding) | Independent check of all unitary representations, the rational arithmetic and constants, both examples, pointwise rates and all the assertions without inverses. |
