---
author: Yin
---

# Sharp cyclic double-coset separation in the triangle group

The characteristic-two division-algebra model is used only through its projective group representation to decide necessary conditions for group-word equalities.
No characteristic-two scalar linear relation is interpreted as a complex group-ring relation.

## Statement

Use the actual Gardam group and the seven-triangle presentation in [C105 v2](Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation).
Put \(S_\perp=\{a,b,d,e,f,g,a^{-1},b^{-1},d^{-1},e^{-1},f^{-1},g^{-1}\}\) and \(C=\langle c\rangle\).
Then for every \(p,q\in S_\perp\) and every integer \(n\) with \(|n|\ge3\),
\[
       pc^nq\notin C\ \cup\!\bigcup_{r\in S_\perp}CrC.          \tag{S}
\]
The cutoff is sharp: \(ac^2e=b\).
For every \(p\in S_\perp\), the equation \(c^i p=p c^j\) implies \(i=j=0\).
The twelve transverse letters belong to exactly six distinct cyclic double cosets, represented by \(a,b,d,e,f,g\).
The complex span of each is a free rank-one module over \(\mathbb C[x^{\pm1},y^{\pm1}]\), where \(x\) and \(y\) act by left and right multiplication by \(c\), with distinct complex basis labels \(c^i p c^j\).
The table below gives all positive-endpoint exceptions at exponents zero, one and two, and the explicit inverse-letter rules give every remaining small-exponent case.
The proof below reduces all unbounded exponents to 432 exact second-order jet cases, followed by three normal-form comparisons, and gives the finite small-exponent classification.
It does not prove normality on the full Laurent family under investigation.

## Argument

### The cyclic stabilizers are trivial

Put \(C=\langle c\rangle\) and let \(p\) be any of the twelve transverse generators or inverse generators in the stated set.
Then
\[
       c^i p=p c^j\quad(i,j\in\mathbb Z)
                 \quad\Longrightarrow\quad i=j=0.              \tag{1}
\]

Use the faithful projective model of [C_A0108](../claims/Yin_C_A0108_v1.md#statement), in which the positive letter \(c\) is represented by \(X+1\), every other positive letter by \(X+\alpha\) for \(\alpha\in\mathbb F_8^\times\setminus\{1\}\), and \(X^3=s\).
Write \(Q=X+1\) and let \(P\) represent \(p\).
Equation (1) before its conclusion gives
\[
                   Q^i P=\kappa P Q^j,
                        \qquad \kappa\in\mathbb F_2(s)^\times.
\]
Reduced norms imply \(\kappa^3=(1+s)^{i-j}\).
The valuation at \(s+1\) therefore gives \(i-j=3k\) for an integer \(k\), and unique factorization gives \(\kappa=(1+s)^k\).
There is no nontrivial constant cube root of one in \(\mathbb F_2(s)\).

Extend the splitting field to \(\mathbb F_{64}(x)\), with \(x^3=s\), and choose a primitive cube root of unity \(\omega\in\mathbb F_4\).
The three eigenvalues of \(X\) are \(x,\omega x,\omega^2x\), and those of \(Q\) are \(d_r=1+\omega^r x\), for \(r=0,1,2\).
At the place \(x=1\), precisely \(d_0\) has valuation one; the other two have valuation zero.
Also \(1+s=1+x^3=d_0d_1d_2\) has valuation one there.
Similarity of \(Q^i\) and \(\kappa Q^j\) gives equality of the eigenvalue valuation multisets
\[
                         \{i,0,0\}=\{j+k,k,k\}.                 \tag{2}
\]
If one of \(i,j\) is zero, all three entries on its side coincide, forcing both exponents and \(k\) to be zero.
Otherwise the repeated value has multiplicity two, so \(k=0\) and \(i=j\).

Suppose the common exponent is nonzero.
The three rational functions \(d_r^i\) are distinct: a ratio \(d_r/d_{r'}\), \(r\ne r'\), has a nonzero valuation at one of their distinct zero places and hence has infinite multiplicative order.
Thus \(Q^i\) has three distinct eigenvalues, and its centralizer in the division algebra has dimension three over \(\mathbb F_2(s)\).
It contains the field \(\mathbb F_2(s)[X]\), so equals that field.
Consequently \(P\) would commute with \(X\).
For a positive transverse letter this is impossible because
\[
                [X,X+\alpha]=(\alpha^2+\alpha)X\ne0.
\]
For an inverse transverse letter, commutation of \(P\) implies commutation of its inverse, reducing to the same contradiction.
This proves (1) for every transverse letter and both signs of the exponents.

### Exact single-transverse components

The triangle relations give
\[
 ac=b^{-1},\quad cb=a^{-1},\quad cd=g^{-1},\quad gc=d^{-1},
                 \quad ce=f^{-1},\quad fc=e^{-1}.
\]
Together with \(\psi(c)=0\) and the six distinct nonzero character values on \(a,b,d,e,f,g\), these identify exactly six different double cosets containing the twelve transverse letters.
They are distinct from \(C\).
By (1), the labels \(c^i p c^j\) for a fixed representative \(p\) are pairwise distinct.
Indeed an equality of two such labels rearranges to an equation in (1).
Thus their complex linear span is a free rank-one bimodule for independent left and right Laurent multiplication by \(c\).
This conclusion follows from exact group labels, not from faithfulness of the characteristic-two representation as a complex algebra representation.

### The splitting matrices at the three cyclic zero places

First take positive transverse \(p,q\in\{a,b,d,e,f,g\}\) and \(n\ge0\).
Their model constants are \(\alpha,\beta\), with respective exponents of \(\theta\)
\[
                 (4,3,5,6,1,2).
\]
Over \(\mathbb F_{64}(x)\), write \(\omega^2+\omega+1=0\), and put \(d_i=1+\omega^i x\), \(i=0,1,2\).
Conjugating the splitting matrix of \(X\) by \(\operatorname{diag}(x^2,x,1)\) gives \(x\) times the cyclic permutation matrix.
Its eigenvector for \(\omega^j\) is \((1,\omega^{-j},\omega^{-2j})^{\mathsf T}\).
The inverse Fourier matrix has rows \((1,\omega^i,\omega^{2i})\), since \(3=1\) in characteristic two.
In this basis \(Q=X+1\) is diagonal with entries \(d_i\), and \(X+\alpha\) has matrix
\[
 L_\alpha(x)_{ij}
  =\delta_{ij}\omega^i x+
     \sum_{k=0}^2 \alpha_k\omega^{(i-j)k},
       \qquad(\alpha_0,\alpha_1,\alpha_2)=(\alpha,\alpha^4,\alpha^2).
                                                               \tag{3}
\]
Its diagonal constant is \(\operatorname{Tr}_{\mathbb F_8/\mathbb F_2}(\alpha)\in\{0,1\}\).
Every off-diagonal constant is nonzero for \(\alpha\ne0,1\).
Indeed expansion on the basis \(1,\omega\) of \(\mathbb F_{64}/\mathbb F_8\) shows that a zero off-diagonal Fourier coefficient would imply \(\alpha=\alpha^2\), hence \(\alpha\in\mathbb F_2\).

Thus \(pc^nq\) has the polynomial matrix
\[
                 M_n=L_\alpha\operatorname{diag}(d_0^n,d_1^n,d_2^n)L_\beta.
                                                               \tag{4}
\]
The character \(\psi\) determines its only possible double-coset representative: if \(\gamma=\alpha\beta\ne1\), it is the unique positive transverse letter with constant \(\gamma\); if \(\gamma=1\), only the cyclic subgroup is possible.

### Necessary valuations for a double-coset equality

In the transverse case a proposed group equality \(pc^nq=c^a r c^b\) gives
\[
                  M_n=(1+s)^h\operatorname{diag}(d_i^a)
                         L_\gamma\operatorname{diag}(d_i^b),
             \qquad 3h+a+b=n+1,\quad h\in\mathbb Z.             \tag{5}
\]
The scalar and exponent equality follow by reduced norms and unique factorization, exactly as for (1).
At the place \(d_i=0\), the off-diagonal entries of the right side have valuations
\[
 \begin{array}{c|c}
 \text{row and column both different from }i & h\\
 \text{row }i,\ \text{column different from }i & \ell=h+a\\
 \text{column }i,\ \text{row different from }i & r'=h+b.
 \end{array}                                                     \tag{6}
\]
Each category has two entries at each of the three places, all with the indicated valuation.
The diagonal entry at position \((i,i)\) has valuation
\[
                  h+a+b+\delta=\ell+r'-h+\delta,
              \quad\delta=\operatorname{Tr}(\gamma)\in\{0,1\}.
\]
All these valuations must be nonnegative because the left side of (5) is polynomial in \(x\).
In particular
\[
         n+1=h+\ell+r',\qquad
         n\le2(\ell+r')+\delta-1.                               \tag{7}
\]
The second bound remains valid if the value of \(h\) itself is too large to be visible in a truncated jet.
This is the step that prevents an unobserved high Frobenius order from escaping the finite calculation.

In the cyclic case a proposed equality gives \(M_n=(1+s)^h\operatorname{diag}(d_i^k)\), with \(3h+k=n+2\).
Its off-diagonal entries must all be identically zero.

### Why second-order jets cover every n at least three

At the place \(d_i=0\), use the local parameter \(z=d_i\), so \(x=\omega^{-i}(1+z)\).
Then
\[
                    d_j=1+\omega^{j-i}+\omega^{j-i}z.
\]
For \(j=i\), \(d_i^n=z^n\) is zero modulo \(z^3\) for every \(n\ge3\).
For \(j\ne i\), the nonzero constant coefficient lies in \(\mathbb F_4^\times\) and has order three.
The three retained coefficients of \((a+bz)^n\) are
\[
                \binom nj a^{n-j}b^j,\qquad j=0,1,2.
\]
In characteristic two, the coefficients \(\binom n1,\binom n2\) depend only on \(n\bmod4\), as follows from \((1+z)^4=1+z^4\).
The powers of \(a\) depend only on \(n\bmod3\).
Consequently every entry of (4), modulo \(z^3\) at every place, depends only on \(n\bmod12\) throughout the range \(n\ge3\).
The linear factors \(L_\alpha,L_\beta\) do not change this periodicity.
Thus exactly \(36\cdot12=432\) finite cases cover all positive transverse pairs and all \(n\ge3\).
The calculation does not assume that higher valuations are periodic or bounded.

### Exact finite certificate and the three residual comparisons

The [native program](../computations/programs/Yin_J_A0005/cyclic_laurent_probe.py) performs arithmetic in
\(\mathbb F_8=\mathbb F_2[\theta]/(\theta^3+\theta+1)\) and
\(\mathbb F_{64}=\mathbb F_8[\omega]/(\omega^2+\omega+1)\).
It constructs (3)--(4) modulo \(z^3\), retaining every coefficient of all eighteen off-diagonal local entries for each case.
A first nonzero coefficient at order zero, one or two gives the exact valuation; three zero coefficients mean only valuation at least three.
The output uses the integer 3 to mark that latter bound, not an asserted exact valuation.

The complete 432 cases have the following outcomes.

| Cases | Exact consequence |
| ---: | --- |
| 72 with \(\gamma=1\) | A nonzero off-diagonal jet excludes a cyclic target. |
| 342 with \(\gamma\ne1\) and all three category valuations visible | Equation (7) fixes \(n=h+\ell+r'-1\). Requiring this value to be at least three and to have the tested residue leaves exactly the three cases below. |
| 18 with the central category invisible | The other two valuations are \((\ell,r')=(1,0)\) or \((0,1)\). The second inequality in (7) gives \(n\le1+\delta\le2\), excluding the entire residue class for \(n\ge3\). |

For the three remaining cases the visible valuation tuple is \((h,\ell,r')=(1,1,2)\), so (5) fixes \(a=0,b=1\).
The exact original-group comparisons are

| Pair and exponent | Left normal form | Only possible target | Target normal form |
| --- | --- | --- | --- |
| \(ac^3d\) | \(be\) | \(gc\) | \(D\) |
| \(fc^3b\) | \(ed\) | \(ac\) | \(B\) |
| \(gc^3e\) | \(db\) | \(fc\) | \(E\) |

Capital letters denote inverses in this table.
The irreducible strings differ in all three cases under the complete rewriting system of [C105 v2](../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
This excludes every positive transverse pair for every \(n\ge3\).

### Inverse letters and negative exponents

Each inverse transverse letter is a positive representative with one external cyclic factor:
\[
 A=cb,\quad B=ac,\quad D=gc,\quad E=fc,\quad F=ce,\quad G=cd.
\]
Write any transverse \(p=c^{l_p}p_0c^{r_p}\), where \(p_0\) is positive, \(l_p,r_p\in\{0,1\}\), and at most one is nonzero.
Then
\[
 pc^nq=c^{l_p}p_0c^{n+r_p+l_q}q_0c^{r_q}.
\]
Membership in the union in (S) is unchanged by the two external cyclic factors.
If \(n\ge3\), the middle exponent is still at least three, so the positive result applies.
If \(n\le-3\), take the inverse \(q^{-1}c^{-n}p^{-1}\), using that the target union and the transverse alphabet are inverse-closed.
This proves (S) for all twelve letters and both signs.

### Complete small-exponent representatives

For positive transverse endpoints and \(n=0,1,2\), all possible transverse target exponents have a finite a priori range.
Indeed (5)--(6) imply
\[
 0\le h\le\left\lfloor\frac{n+1+\delta}{2}\right\rfloor,
 \quad -h\le a\le n+1-2h,\quad b=n+1-3h-a.                     \tag{8}
\]
In the cyclic case, diagonal valuations instead give
\[
         0\le h\le\lfloor(n+2)/2\rfloor,
                     \quad k=n+2-3h.                           \tag{9}
\]
The program compares every candidate in (8) or (9) by the original complete normalizer.
The complete list of equalities is below; every other positive-endpoint case at those three exponents is excluded.

| n | Endpoints p,q | Exact value of \(pc^nq\) |
| ---: | --- | --- |
| 0 | \(a,d\); \(d,a\) | \(gc\) |
| 0 | \(a,f\); \(e,e\) | \(cd\) |
| 0 | \(b,a\); \(d,g\); \(e,f\) | \(c^{-1}\) |
| 0 | \(b,b\); \(g,a\) | \(ce\) |
| 0 | \(b,f\); \(f,b\) | \(ac\) |
| 0 | \(b,g\) | \(c^{-1}dc^{-1}\) |
| 0 | \(d,d\); \(f,g\) | \(cb\) |
| 0 | \(d,f\) | \(c^{-1}ec^{-1}\) |
| 0 | \(e,a\) | \(c^{-1}bc^{-1}\) |
| 0 | \(e,g\); \(g,e\) | \(fc\) |
| 1 | \(a,a\) | \(fc^{-1}\) |
| 1 | \(a,b\); \(f,e\); \(g,d\) | \(1\) |
| 1 | \(b,d\) | \(c^{-1}f\) |
| 1 | \(d,e\) | \(c^{-1}a\) |
| 1 | \(e,b\) | \(c^{-1}g\) |
| 1 | \(f,f\) | \(gc^{-1}\) |
| 1 | \(g,g\) | \(ac^{-1}\) |
| 2 | \(a,e\) | \(b\) |
| 2 | \(a,f\) | \(c^{-1}dc^{-2}\) |
| 2 | \(f,d\) | \(e\) |
| 2 | \(f,g\) | \(c^{-1}bc^{-2}\) |
| 2 | \(g,a\) | \(c^{-1}ec^{-2}\) |
| 2 | \(g,b\) | \(d\) |

There are 18, 9 and 6 equalities respectively, among 36 endpoint pairs at each exponent.
For arbitrary inverse endpoints and \(|n|\le2\), first take inverses if necessary to make \(n\ge0\), then apply the explicit endpoint conversion above.
The resulting positive middle exponent lies between zero and four; use the table when it is at most two and (S) otherwise.
This gives all small-exponent cases without an unbounded target search.

### Reproduction and limits

Run the native program with assertions enabled and its default jet order two.
The retained development run completed all 432 jet records and all 108 base cases in about 0.75 seconds, below its 120-second limit.
Its replaceable JSON output retains every local jet, valuation deduction, candidate normal form and the 33 successful base equalities.
The preceding periodicity and valuation proof, rather than that elapsed run or a sampled exponent range, establishes the unbounded coverage.
This settles the stated support separation with sharp \(N=2\); terms with three or more transverse factors and the conditional normality statement for \(P(c)+W\) remain outside this result.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:10 |
| status | open |
| reason | The all-exponent cyclic stabilizer and sharp separation proof, finite jet certificate and complete small-exponent classification await independent mathematical and native inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trivial transverse cyclic stabilizers, six free Laurent double-coset components, sharp separation at absolute exponent at least three, and complete small-exponent representatives with inverse-letter conversion. |
| argument | [Argument](#argument) | Whole projective model and splitting matrices, norm and valuation deductions, second-order periodic jets, all finite records and residual word checks, inverse/negative cases, sharpness and retained limits. |
| dependency | [Exact group word decision](Yin_C_A0105_v2.md#decision-exact-balls) | Actual triangle presentation and complete word equality/distinctness used in the three residual comparisons and every small-exponent check, without any bounded unique-product premise. |
| dependency | [Accepted skew triangle model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective group representation in the stated central division algebra, its center and generator constants, and the C7 character; no complex algebra embedding or new residual-2 conclusion is imported. |

### Decision reviewed-sharp-cyclic-separation

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:24 |
| status | proved |
| reason | Independent complete mathematical and native review verifies the actual cyclic stabilizers, all-exponent norm and periodic-jet argument, exact exceptional comparisons and complete signed small-exponent reduction, with sharp cutoff two. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire sharp separation for all integer exponents and signed transverse endpoints, six free complex Laurent components and complete small-exponent representatives. |
| argument | [Argument](#argument) | Whole projective group model, scalar and centralizer arguments, splitting matrices, valuation and periodicity proof, exact finite certificate, original normal forms, inverse cases and limits. |
| dependency | [Exact group word decision](Yin_C_A0105_v2.md#decision-exact-balls) | Actual presentation and complete word equality/distinctness for all residual and small-exponent comparisons only. |
| dependency | [Accepted skew triangle model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | Actual projective group representation, its central division algebra, generator constants and C7 character; no complex algebra embedding is inferred. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0287_v1.md#whole-finding) | Whole proof and native program, independent reconstruction of all jets and finite candidates, exact declared dependencies and explicit all-exponent justification. |

## Current assessment

[Selected decision](#decision-reviewed-sharp-cyclic-separation)
