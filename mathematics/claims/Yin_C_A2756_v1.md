---
author: Yin
---

# Small singular values under restriction to a finite index copy

For A0006 v2 on S49, [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) pairs two commuting factors with the same singular law.
Here restriction to a copy of the group supplies a multiple of one law.
We give a test using a single identity and determine the effect of the index and the power on the logarithmic integral.
Existence with the required sign and power on a torsion-free group remains open.

## Statement

### The restriction identity

Let \(G\) be any discrete group and \(\alpha:G\to G\) an injective homomorphism of index \(d=[G:\alpha(G)]\ge2\).
Use representatives \(g_1,\ldots,g_d\) of the left cosets of \(\alpha(G)\).
Let \(\Phi\) be the matrix of left multiplication on the free right \(\mathbb Z\alpha(G)\)-module \(\mathbb ZG\) in this basis followed by \(\alpha^{-1}\) on entries.
Apply it to matrices in blocks.
Use regular left convolution, regular probability trace summed over matrix diagonals, denoted by \(\mathrm t\), and \(\mathcal P\) for the integral of the logarithm over the positive singular values, with zero omitted.

For \(A\in M_k(\mathbb ZG)\), \(k\ge1\), and an integer \(q\ge2\), write
\[
           Q_{2h}(A)=(A^*A)^h,\qquad
           Q_{2h+1}(A)=A(A^*A)^h .
\]
Thus \(|Q_q(A)|=|A|^q\).
Suppose that, for some \(r\ge0\), there is an identity
\[
                \Phi(A)\oplus I_r=L(D\oplus Q_q(A))R,                 \tag{1}
\]
where \(D\) is a boundedly invertible matrix over \(\mathbb ZG\) of size \((d-1)k+r\).
Take \(L,R\) to be products over \(\mathbb ZG\) of elementary shears, permutations and diagonal signed group elements.
In particular they and their inverses have finite support.
Put
\[
     a=\mathcal P(D),\qquad \beta=\frac{\log d}{\log q},\qquad
     F(T)=\mathrm t\mathbf1_{(0,e^{-T}]}(|A|),\qquad
     p_T(A)=\mathrm t\,\max(\log|A|,-T).
\]
The last formula uses the value \(-T\) on the kernel.

### Consequences

The matrix \(A\) is injective.
Either it has a bounded inverse or for all sufficiently large \(T\)
\[
                     c T^{-\beta}\le F(T)\le C T^{-\beta}             \tag{2}
\]
with some \(0<c\le C<\infty\).

* If \(q=d\), one necessarily has \(a\le0\).
  Equality holds exactly when \(A\) has a bounded inverse.
  If \(a=-b<0\), then \(\mathcal P(A)=-\infty\) and
  \[
        \frac b{d(d-1)}\le \liminf_{T\to\infty}T F(T)
          \le\limsup_{T\to\infty}T F(T)\le\frac b{d-1}.                \tag{3}
  \]
* If \(q<d\), the logarithmic integral is finite and equals \(a/(d-q)\).
* If \(q>d\), the logarithmic integral is finite exactly when \(A\) has a bounded inverse, and then again equals \(a/(d-q)\).
  Thus in this case even a block with \(a=0\) would suffice for divergence if zero belonged to the spectrum of \(|A|\).

More precisely, there is a continuous real function \(\psi\) of period one such that, as \(T\to\infty\),
\[
 p_T(A)=
 \begin{cases}
  \displaystyle \frac a{d\log d}\log T+\psi(\log_d T)+O(T^{-1}) & q=d,\\[4pt]
  \displaystyle \frac a{d-q}+T^{1-\beta}\psi(\log_q T)+O(T^{-\beta})
                                                           & q\ne d .
 \end{cases}                                                          \tag{4}
\]
For \(q\ne d\) without a bounded inverse, \(\psi\) is strictly positive when \(q<d\) and strictly negative when \(q>d\).

Any divergent case of (1) on a torsion-free group gives a counterexample to both torsion-free questions on one finitely generated group.
A boundedly invertible integral block of negative logarithm exists separately on a torsion-free group, as seen by taking the indicator of the first unit interval and fixing a sufficiently large scale in C1222 (2)–(4).
The difficulty includes realizing the two changes of basis in (1) for the same \(A\).

## Argument

### Dimension and dilation

The unitary \(\delta_j\otimes\delta_x\mapsto\delta_{g_j\alpha(x)}\) identifies the restricted and original operators.
Every diagonal contribution to the restricted trace of a spectral projection samples the original projection at a translate of the identity, with unchanged value by right translation.
Thus restriction multiplies the entire singular measure by \(d\), including the nullity.
Multiplication by bounded invertibles preserves kernel dimension by polar decomposition.
Consequently (1) gives \(d\nu(A)=\nu(A)\), proving injectivity.

For a bounded injective square \(X\) use the notation \(F_X\) of the statement.
Multiplication on the two sides by bounded invertibles \(L,R\) gives
\[
                        F_X(t+c_0)\le F_{LXR}(t)\le F_X(t-c_0)
\]
for \(c_0=\log\max(1,\|L\|\|R\|,\|L^{-1}\|\|R^{-1}\|)\).
For the first inequality pull the small spectral space back by \(R\).
On it the new operator is bounded by \(e^{-t}\) on unit vectors, so apply the dimension comparison of C448 (4).
Use the inverse multipliers for the other inequality.
For large \(t\), the identity and \(D\) blocks make no contribution, so
\[
              F((t+c_0)/q)\ \le\ d F(t)\
                              \le\ F((t-c_0)/q).                     \tag{5}
\]
Choose \(t_0>c_0/(q-1)+1\) large enough for (5).
For \(t\ge t_0\) let \(n=\lfloor\log_q(t/t_0)\rfloor\).
Up to \(n\) iterations the arguments differ from \(t/q^j\) by at most \(c_0/(q-1)\).
Enlarge \(t_0\) so (5) holds also at the smallest of these arguments.
It follows that
\[
            F(qt_0+c_0/(q-1))\le d^n F(t)\le k .
\]
The first term is positive in the absence of a bounded inverse, by faithfulness.
Since \(d^n\) is comparable to \(t^\beta\), this proves (2).
It also decides finiteness by integrating the tail.

### The logarithmic difference

For any bounded injective square \(X\) and boundedly invertible \(V\),
\[
         p_T(XV)=p_T(X)+\mathcal P(V)+O(F_X(T-c_1))                   \tag{6}
\]
for a fixed \(c_1\ge0\), with the same conclusion for \(VX\).
For contractions this follows from C1327 (2) in the summed trace.
Indeed if \(|V|\ge e^{-h}\) with \(h\ge0\), the overlap integral is at most \(h F_X(T-h)\) for \(T>h\), and the cutoff is inactive on \(V\).
The estimate is unchanged if the strict upper tail in that calculation is enlarged to our closed endpoint.
To remove the contraction hypothesis use \(p_T(e^s X)=k_X s+p_{T+s}(X)\) where \(k_X\) is the size.
For fixed \(s\) the change from \(p_T(X)\) to \(p_{T+s}(X)\) is at most \(|s|F_X(T-|s|)\) in absolute value.
This proves (6).

The multipliers in (1) have logarithm zero by multiplicativity for bounded invertibles and the sign conjugation of an elementary shear to its inverse, as in C513.
Apply (6) twice, using the bounded change of threshold above for the intermediate product.
The tail of \(D\oplus Q_q(A)\) at \(T-O(1)\) is \(O(T^{-\beta})\) by (2), also when \(A\) has a bounded inverse.
Restriction and the identity \(p_T(Q_q(A))=q p_{T/q}(A)\) now give
\[
                 d p_T(A)=a+q p_{T/q}(A)+O(T^{-\beta}).             \tag{7}
\]
In every finite case this gives the stated relation of the logarithms.

When \(q=d\), subtracting the floors in (7) gives
\[
                       d\int_{T/d}^{T} F(u)\,du=-a+O(T^{-1}) .
\]
Thus \(a\le0\), and if \(a=0\) the lower bound in (2) excludes the absence of a bounded inverse.
The converse follows from (7).
For \(a=-b<0\), monotonicity on the intervals ending at \(T\) and \(dT\) gives (3).

### The periodic term

Subtract from \(p_T(A)\) the first term of the relevant case in (4), calling the result \(g(T)\).
By (7),
\[
              g(qT)=q^{1-\beta}g(T)+O(T^{-\beta})
\]
also for \(\beta=1\).
Thus \(f(T)=T^{\beta-1}g(T)\) is continuous on \(T>0\) and satisfies \(f(qT)-f(T)=O(T^{-1})\).
The functions \(v\mapsto f(q^{n+v})\) converge uniformly on \(0\le v\le1\) by a geometric sum, to a continuous function with matching endpoints.
Its periodic extension satisfies \(f(T)=\psi(\log_q T)+O(T^{-1})\), proving (4).
Without a bounded inverse, for \(\beta>1\) the remainder \(g(T)\) is \(\int_T^\infty F(u)\,du\), at least a positive multiple of \(T^{1-\beta}\).
For \(\beta<1\), integrating the lower bound in (2) to \(T\) gives \(g(T)\le-c' T^{1-\beta}\) eventually for some \(c'>0\).
These estimates give the signs claimed.

Finally the singular measure of \(A\) is unchanged on passing to the subgroup generated by its finitely many labels, by decomposition on right cosets.
This proves the assertion about the two questions.

## Current assessment

[Selected decision](#decision-reviewed-restriction-law)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:32 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The restriction test (1) for finite index and integral power, injectivity, the tail and cutoff laws (2)–(4) and the conditional counterexample. |
| argument | [Argument](#argument) | Trace scaling, two dilation inequalities, the cutoff product estimate and uniform summation of its errors on geometric scales. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison (4) for a bounded operator on a small subspace. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | The upper bound on the overlap in (2) for multiplication at one cutoff. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the bounded invertibles and the shear argument. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Existence of a negative block in isolation, using (2)–(4). |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Comparison with repeated signed products. |

### Decision reviewed-restriction-law

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:35 |
| status | proved |
| reason | The review verifies the full trace scaling, the recurrence and its cutoff error, the critical constants and the periodic term. The divergence criterion requires the exact identity, which has not been constructed for the required data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The restriction test (1) for finite index and integral power, injectivity, the tail and cutoff laws (2)–(4) and the conditional counterexample. |
| argument | [Argument](#argument) | Trace scaling, two dilation inequalities, the cutoff product estimate and uniform summation of its errors on geometric scales. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison (4) for a bounded operator on a small subspace. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | The upper bound on the overlap in (2) for multiplication at one cutoff. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the bounded invertibles and the shear argument. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Existence of a negative block in isolation, using (2)–(4). |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Comparison with repeated signed products. |
| review | [R2741](../audits/reviews/Yin_R_A2741_v1.md#finding) | Full independent verification of (1)–(7) and the scope of the conditional counterexample. |
