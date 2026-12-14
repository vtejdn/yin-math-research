---
author: Yin
---

# Polynomial determinant losses from short integral lifts on a three-dimensional grid

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S25](../strategies/Yin_S_A0025.md#current-question) and the [strong Atiyah implication of C500](Yin_C_A0500_v1.md#statement).
We combine the [new line factorizations of C607](Yin_C_A0607_v1.md#statement) at a positive proportion of the available primes.
Writing just the left factors in binary increases the intermediate dimensions by a logarithm.
This still leaves room for all the primes.
Independent choices of the lifts on the right then save a power in the coefficient norm because of the small number of possible product labels per entry.

## Statement

Use left convolution, regular trace summed on matrix diagonals, \(\mathcal P\) for the [logarithmic determinant omitting zero](../tasks/Yin_T_A0006_v2.md#contract), and \(\|A\|_{\ell^1}\) for the sum of absolute group coefficients over all entries.
Write \(u\ll v\) for \(u\le C v\) with an absolute constant, allowing dependence on the fixed parameter \(\epsilon\) below, and \(u\asymp v\) for both inequalities.

Fix \(0<\epsilon<1/2\).
Let \(N\) run over sufficiently large powers of two.
There is an odd squarefree \(q=q_N\) with all prime divisors between \(N/16\) and \(N\) and \(\log q\asymp N\) for which both constructions below work.

1. On the [fixed finitely presented torsion-free group \(U\) of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) there are \(A_N\in M_{k_N}(\mathbb ZU)\), invertible over \(\ell^1(U)\), such that
   \[
         k_N\asymp N^7,\qquad
         \|A_N\|_{\ell^1}\ll\frac{N^{22}}{\sqrt{\log N}},\qquad
          (1-\epsilon)\log q
                    \le -\mathcal P_U(A_N)/k_N\le\log q .              \tag{1}
   \]
   There is a power of two \(d\), fixed with \(\epsilon\), such that both \(A_N\) and its adjoint act by \(-d^4/q\) on a common subspace of dimension at least \((1-\epsilon)k_N\).
   In particular the loss per coordinate is at least a constant times \(k_N^{1/7}\).
2. On one fixed finitely presented group \(G\) with torsion there are scalars \(b_N\in\mathbb ZG\) invertible in \(\mathbb QG\), with
   \[
           \|b_N\|_{\ell^1}\ll\frac{N^{29}}{\sqrt{\log N}},\qquad
                              -\mathcal P_G(b_N)\gg N .               \tag{2}
   \]
   Both \(b_N\) and its adjoint act by \(-mD_N/q\) on a common subspace of dimension at least \(1-\epsilon\), with \(m\) a fixed power of two and \(D_N\asymp N^7\) powers of two.

Thus, for all sufficiently large real \(x\), even restricting to the stated invertibilities,
\[
 \begin{split}
 \sup_{k\ge1,\ A\in M_k(\mathbb ZU),\ \|A\|_{\ell^1}\le x}
                         -\mathcal P_U(A)/k
                   &\gg (x\sqrt{\log x})^{1/22},\\
 \sup_{b\in\mathbb ZG,\ \|b\|_{\ell^1}\le x}
                         -\mathcal P_G(b)
                   &\gg (x\sqrt{\log x})^{1/29}.
 \end{split}                                                            \tag{3}
\]

### Consequence for fixed size on torsion-free groups

If [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails, there are a single two-generator torsion-free group \(J\) and a single size \(h\) such that, for all sufficiently large \(x\),
\[
         \sup_{Y\in M_h(\mathbb ZJ),\ \|Y\|_{\ell^1}\le x}
                      -\mathcal P_J(Y)
            \gg\frac{(x\sqrt{\log x})^{1/22}}
                       {(1+\log x)^3(1+\log(1+\log x))^2}.              \tag{4}
\]
In particular a lower bound \(-C_{J,h}(2+\|Y\|_{\ell^1})^\alpha\) for each two-generator torsion-free group and each fixed size, at any fixed \(0\le\alpha<1/22\), would prove the complex strong Atiyah conjecture for all torsion-free groups.
This improves the exponent in [C500](Yin_C_A0500_v1.md#statement).
We leave the unconditional fixed-size logarithmic question on torsion-free groups and the finiteness of the individual logarithms in A0006 open.

## Argument

### Primes and the two targets

We first bound the number of available primes without using an asymptotic formula.
Write \(\vartheta(u)=\sum_{p\le u}\log p\), summing over primes.
Every prime between \(2^{i-1}\) exclusively and \(2^i\) inclusively divides \(\binom{2^i}{2^{i-1}}\le 2^{2^i}\).
Summing over \(i\) gives \(\vartheta(N/16)\le 2(N/16)\log 2\).
By the [central binomial calculation of C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes),
\(\vartheta(N)-\vartheta(\sqrt N)\ge N/2\) for sufficiently large even \(N\).
Thus there are at least \(N/(3\log N)\) primes in \((N/16,N]\).
Choose any
\[
                        h_N=\lfloor\kappa N/\log N\rfloor
\]
of them, where \(0<\kappa<1/3\) will be sufficiently small in terms of \(\epsilon\).
Write \(\mathcal S\) for the chosen set and \(q=\prod_{p\in\mathcal S}p\).
Then \(h_N\log(N/16)\le\log q\le h_N\log N\).

The two cases will use fixed matrices \(S,y\) of size \(a\), with \(y=c I_a-S\).
Write \(t\) for the number of repetitions of the target, chosen below.

* In the torsion-free case take a sufficiently large fixed power of two \(d\) with \(1/d\le\epsilon/16\) and use [the tensor product of the Promislow matrices in C480](Yin_C_A0480_v1.md#an-integral-matrix-with-zero-augmentation).
  Here \(a=d\), \(c=d^4\) and \(S=V^*V\) over the direct power of the Promislow group specified there.
  Its rank is one, its augmentation is \(c I_a\), and its kernel dimension is \(a-1\).
  The matrix \(y\) is a fixed finite sum of signed integer multiples of \(E_{ij}(1-g)\) with \(g\) of infinite order.
* In the case with torsion let \(m\) be a fixed power of two with \(1/m\le\epsilon/16\).
  Use the cyclic group of order \(m\) with generator \(z\), and take \(a=1\), \(c=m\),
  \[
               S=\sum_{j=0}^{m-1}z^j,\qquad
               y=\sum_{j=1}^{m-1}(1-z^j).
  \]
  Thus \(S/m\) is a projection of trace \(1/m\).
  Take the direct product with an infinite cyclic group generated by \(v\).
  Write \(1-z^j=(1-z^jv)-z^j(1-v)\).
  We have again expressed \(y\) using differences of infinite-order elements, allowing group multipliers.

Both target groups are finitely presented.
The rational group-ring matrix
\[
                        F=S+y/q=(1-1/q)S+(c/q)I_a
\]
is boundedly invertible and acts by \(c/q\) on \(\ker S\).
In the first case its inverse is over \(\ell^1\) by [the Neumann series argument of C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse), with fixed \(d\) here.
In the second case the two projections \(S/m,I-S/m\) give its inverse over the rational group ring, since the eigenvalues on them are \(m,m/q\).

### Simultaneous factorizations and their supports

For \(p\in\mathcal S\) take the [factorization of C607 (1)–(2)](Yin_C_A0607_v1.md#statement) with dimensions \(t_p\asymp p^7\), \(r_p=8p^6\).
Let \(t_*=\max_p t_p\asymp N^7\).
For the torsion-free case take \(t=t_*\).
For the scalar case take \(D_N\) to be the smallest power of two at least \(2t_*\), put \(\delta=\epsilon/8\), and use
\[
                            t=\lfloor(1-\delta)D_N\rfloor .
\]
In either case \(t_*\le t\le4t_*\) and \(t/t_p\) is bounded by an absolute constant.

As in [C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes), take the product of the target group with the finitely many groups from C607.
For each difference \(1-g\) in the target expression and each prime adjoin a stable letter conjugating the generator \(s\) in the corresponding binomial to \(g\).
The associated subgroups are infinite cyclic.
The [normal form and torsion argument there](Yin_C_A0480_v1.md#the-same-target-at-many-primes) applies at every step.
In each case this gives a finitely presented group \(G_N\) with the target group embedded, torsion-free in the first case.

Repeat and restrict the factors as in C480, with \(\lceil t/t_p\rceil\) copies and just the first \(t\) output rows and input columns for each summand.
Use the prescribed blocks \(i,j\), applying the scalar and group multipliers at the outer ends.
Conjugation can be implemented by multiplying the row factor on the left by the stable letter and the column factor on the right by its inverse.
Concatenate for the fixed number of summands and absorb \((q/p)^{-1}\bmod p\) into the left factor.
This gives a pair \(U_p,V_p\) over \(\mathbb F_pG_N\) of sizes \(at\times w_p,w_p\times at\), with
\[
 \begin{split}
             (q/p)U_pV_p&=y\otimes I_t\bmod p,\qquad w_p\ll N^6,\\
    |\operatorname{supp}(U_p)_{iu}|,\ |\operatorname{supp}(V_p)_{uj}|&\ll N,\\
    \left|\bigcup_u
               (\operatorname{supp}(U_p)_{iu})(\operatorname{supp}(V_p)_{uj})
                                      \right|&\ll N^6 .                 \tag{5}
 \end{split}
\]
For the last bound, at each fixed \(i,j\) and for each summand and copy the outer multipliers are fixed.
Thus the [product count of C607](Yin_C_A0607_v1.md#group-elements-before-cancellation) applies to that position.
All implicit constants in these bounds can be chosen independently of \(\kappa\) because all primes are in the same fixed interval relative to \(N\).

### Binary expansion and a variance bound

Take \(l_p=\lceil\log_2 p\rceil\).
Represent each collected coefficient in \(U_p\) by the integer in \([0,p-1]\) and take its binary digits.
Thus \(U_p\) is the reduction of \(\sum_{j=0}^{l_p-1}2^j U_{p,j}\) for integral matrices of coefficients zero and one with no new labels.
Set
\[
           L_p=(U_{p,0}\ \cdots\ U_{p,l_p-1}),\qquad
           R_p=\begin{pmatrix} R_{p,0}\\ \vdots\\ R_{p,l_p-1}\end{pmatrix},
\]
where \(R_{p,j}\) lifts \(2^j V_p\bmod p\).
For a collected coefficient with representative \(f\in\{0,\ldots,p-1\}\) in that reduction choose the value \(f-p\) with probability \(f/p\) and \(f\) otherwise.
Use independent choices for the different positions, labels and digits.
The random coefficient has mean zero and absolute value at most \(p\).
All choices give
\[
                     (q/p)L_pR_p\equiv y\otimes I_t\pmod p.             \tag{6}
\]
The intermediate size is \(b_p=w_p l_p\).
For the total \(b=\sum_p b_p\) we have
\[
                     b\ll h_N N^6\log N\ll\kappa N^7 .
\]
Choose \(\kappa\) small enough for both constructions to satisfy \(b\le(\epsilon/32)at\) for large \(N\).
This is possible since the constants comparing \(t\) to \(N^7\) are independent of \(\kappa\).
The resulting full size is \(k=at+b\asymp N^7\).
For the second construction \(k<D_N\) by \(a=1\), \(t\le(1-\delta)D_N\) and the upper bound on \(b\).

Fix one output entry of \(L_pR_p\).
The number of possible product labels is \(O(N^6)\) by (5), even after introducing the digits, which do not change the labels.
The number of pairs of terms before collection is \(O(N^8\log N)\) by the intermediate dimension and the two entry bounds.
For each fixed product label, different nonzero left terms paired with right coefficients use different random variables.
Indeed fixing the right position, digit and label also fixes the left position in the given output entry, and the required product determines the left label uniquely.
The left coefficients are zero or one and have already been collected.
We require independence only within each product label.

Write \(Z_g\) for the resulting coefficient of that output entry at \(g\).
By the vanishing of the cross terms in the second moments,
\[
                 \sum_g\mathbb E|Z_g|^2\ll N^{10}\log N .
\]
Cauchy–Schwarz on the product labels and on the probability space gives
\[
           \mathbb E\sum_g |Z_g|
                   \le\left(O(N^6)\sum_g\mathbb E|Z_g|^2\right)^{1/2}
                   \ll N^8\sqrt{\log N}.
\]
Thus for each prime one may choose lifts satisfying
\[
                       \|L_pR_p\|_{\ell^1}\ll N^{22}\sqrt{\log N}        \tag{7}
\]
by summing over \(O(N^{14})\) output entries and taking a realization at most the mean.
Only existence is needed.

### The integral matrix

Put \(P=\bigoplus_{p\in\mathcal S}pI_{b_p}\), concatenate the \(L_p\) horizontally into \(L\) and stack the \(R_p\) into \(R\).
As in [C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse) define
\[
                Z=\sum_{p\in\mathcal S}p^{-1} L_pR_p-F\otimes I_t,
                   \qquad
                A=\begin{pmatrix}P&R\\ L&Z\end{pmatrix}.              \tag{8}
\]
This is integral since \(qZ\) vanishes modulo each \(p\mid q\) by (6) and \(q\) is squarefree.
Its Schur complement at \(P\) is \(-F\otimes I_t\).
The block elimination gives the required inverse over \(\ell^1\) or the rational group ring, respectively, since \(P^{-1}\) and the inverse of the complement belong to the respective rings.
We have
\[
 \begin{split}
       \|P\|_{\ell^1}&\le Nb,\qquad
                  \|L\|_{\ell^1}+\|R\|_{\ell^1}\ll N^2 atb ,\\
       \|Z\|_{\ell^1}&\ll h_N N^{21}\sqrt{\log N}+t
                                \ll N^{22}/\sqrt{\log N}.
 \end{split}
\]
The first line uses the number of labels per entry and the bound on their coefficients.
The second uses (7), \(p>N/16\) and bounded coefficient norm of the fixed-size \(F\).
This proves the same upper bound for \(\|A\|_{\ell^1}\).

In the last \(at\) coordinates take the intersection of the kernels of \(S\otimes I_t,R,L^*\).
Its dimension is at least
\[
         (1-\epsilon/16)at-2b\ge(1-\epsilon/8)at
                                  \ge (1-\epsilon/4)k .
\]
On that space with zero first component, \(A,A^*\) act by \(-c/q\), using (8).
Moreover
\[
 \mathcal P_{G_N}(A)=\sum_p b_p\log p+t\,\mathcal P_{G_N}(F)\ge-k\log q
\]
by [the bounded triangular elimination of C480](Yin_C_A0480_v1.md#logarithm-and-eigenspace) and \(F\ge(c/q)I_a\), \(c\ge1\).
In the other direction the common subspace contributes its dimension times \(\log(c/q)\).
The rest of the logarithm is bounded above by \(O(k\log N)\) by the coefficient norm.
As \(\log q\asymp N\), for large \(N\) this gives
\[
                            -\mathcal P_{G_N}(A)
                                  \ge(1-\epsilon/2)k\log q .            \tag{9}
\]
In the first case set \(A_N=A\) after the [embedding into \(U\) of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
As in C480 this preserves the trace and coefficient norm by right-coset decomposition and preserves the absolutely summable inverse.
This proves (1).

### A scalar and the bounds as functions of the norm

In the second case use the [matrix units in C478](Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) with the chosen \(D_N>k\).
They only require that \(D_N\) be a power of two with at least \(k\) nontrivial characters of the elementary abelian group of order \(D_N\).
In the direct product with its semidirect product by the full linear group, write \(f_0=\Phi(I_k)\) for the sum of the \(k\) diagonal units and let
\[
                        b_N=D_N(1-f_0+\Phi(A)).
\]
By the calculation of C478, \(b_N\) is integral with rational group-ring inverse and
\[
 \begin{split}
              \|b_N\|_{\ell^1}
                  &\le D_N(1+k+\|A\|_{\ell^1})\ll N^{29}/\sqrt{\log N},\\
              \mathcal P(b_N)
                  &=\log D_N+D_N^{-1}\mathcal P(A).
 \end{split}
\]
In this case \(c=m\).
The dimension of the common subspace for the scalar \(-mD_N/q\) is at least
\[
                  (1-\epsilon/4)k/D_N
                     \ge(1-\epsilon/4)(1-\epsilon/8-1/D_N)
                     \ge1-\epsilon
\]
for large \(N\).
Thus (9) yields (2).
Use [the fixed finitely presented group of C478](Yin_C_A0478_v1.md#one-fixed-group) containing every one of these finitely presented groups.
Again the inclusion preserves all quantities in question.

For \(e=22\) or \(29\) respectively choose \(N\) the largest power of two at most \(\gamma(x\sqrt{\log x})^{1/e}\), with \(\gamma>0\) a sufficiently small fixed constant.
Then \(N\asymp(x\sqrt{\log x})^{1/e}\) and \(\log N\sim(\log x)/e\).
Taking \(\gamma\) sufficiently small puts the corresponding coefficient norms below \(x\).
This proves (3).

### Conditional passage to fixed size

Under failure of complex strong Atiyah apply [C500 (1)](Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) to the matrices (1), with \(\epsilon=1/4\).
The positive singular mass at or below \(d^4/q\) is at least \(3k_N/4\).
There are fixed-size integral matrices \(Y_N\) over torsion-free groups with
\[
     \|Y_N\|_{\ell^1}\ll N^{22}/\sqrt{\log N},\qquad
     b_{Y_N}(C k_N d^4/q)\ge c_0/H(k_N),
\]
where \(b_Y(u)=\operatorname{tr}\mathbf1_{(0,u]}(|Y|)\),
\(H(t)=(1+\log t)^3(1+\log(1+\log t))^2\), and \(C,c_0>0\) are fixed.
The extra squared logarithm in the norm from C500 is absorbed by the given bound.
Here \(C k_N d^4/q\le\exp(-c_1 N)\) for some fixed \(c_1>0\) since \(k_N\asymp N^7\).
The positive logarithmic part is \(O(\log N)\), so
\[
                        -\mathcal P(Y_N)\gg N/H(N).
\]
Use the [same countable embedding into a two-generator torsion-free group as C500](Yin_C_A0500_v1.md#integral-realization-and-the-fixed-group), after restricting to the countably many support subgroups, and choose \(N\) as for \(e=22\).
This gives (4).
The right side dominates each \(x^\alpha\) with \(\alpha<1/22\) as \(x\) tends to infinity, proving the asserted implication.

## Current assessment

[Selected decision](#decision-reviewed-short-integral-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T12:54 |
| status | open |
| reason | The dimension and product-label counts permit binary expansion on one factor and a variance estimate on the other. The full bounds, embeddings and strong Atiyah implication await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All estimates (1)–(4), common reducing spaces, the two inverse rings, and the fixed-size implication. |
| argument | [Argument](#argument) | Whole proof including (5)–(9), the primes, choice of dimensions, independence for each label, the two fixed groups and the passage to real budgets. |
| dependency | [C607](Yin_C_A0607_v1.md#statement) | The binomial factorizations and support counts (1)–(2) at primes in the specified interval. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Promislow targets, cyclic embeddings, binomial estimate, Schur elimination and the inverse over the absolutely summable algebra. |
| dependency | [C478](Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | Matrix units at the chosen power of two, scalar logarithm and fixed finitely presented group with torsion. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | One finitely presented torsion-free group containing all groups used for (1). |
| dependency | [C500](Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) | Fixed-size comparison under failure of complex strong Atiyah and the two-generator embedding. |
| support | [C479](Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Earlier construction with a larger ratio of dimensions and larger costs at each prime. |

### Decision reviewed-short-integral-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:00 |
| status | proved |
| reason | The binary expansion leaves room for the chosen number of primes. Independence within a single product coefficient and the count of distinct labels give the norm estimate. The two inverse rings and trace factors give the asserted losses. Fixed size without torsion uses the failure hypothesis in C500. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All estimates (1)–(4), common reducing spaces, the two inverse rings, and the fixed-size implication. |
| argument | [Argument](#argument) | Whole proof including (5)–(9), the primes, choice of dimensions, independence for each label, the two fixed groups and the passage to real budgets. |
| dependency | [C607](Yin_C_A0607_v1.md#statement) | The binomial factorizations and support counts (1)–(2) at primes in the specified interval. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Promislow targets, cyclic embeddings, binomial estimate, Schur elimination and the inverse over the absolutely summable algebra. |
| dependency | [C478](Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | Matrix units at the chosen power of two, scalar logarithm and fixed finitely presented group with torsion. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | One finitely presented torsion-free group containing all groups used for (1). |
| dependency | [C500](Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) | Fixed-size comparison under failure of complex strong Atiyah and the two-generator embedding. |
| support | [C479](Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Earlier construction with a larger ratio of dimensions and larger costs at each prime. |
| review | [Independent finding R558](../audits/reviews/Yin_R_A0558_v1.md#finding) | Entire proof of (1)–(9), the norm and dimension estimates, common reducing spaces, embeddings and the conditional passage to fixed size. |
