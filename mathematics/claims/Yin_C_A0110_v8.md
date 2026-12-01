---
author: Yin
---

# Primitive normal-word residues in the common character kernel

## Statement

Use the faithful Gardam lift, fixed splitting representation and positive-then-negative normal form of [C108](Yin_C_A0108_v1.md#statement) and [C105 v2](Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
For a nonempty normal word \(w\) in the type kernel with \(m\) positive and \(n\) negative letters, the exact maximum entry pole orders at \(\pi=s+1\) are
\[
 k_w=(m+2n)/3
 \quad\text{for }\rho(w),\ \rho(w)-I,
 Q_w=\rho(w)+\operatorname{Trd}(\rho(w))I,
 \qquad k_{w^{-1}}=(2m+n)/3.
\]
Let \(T_w\) be the primitive polynomial representative evaluated at \(s=1\) as an endomorphism of \(\mathbb F_8\) over \(\mathbb F_2\), and set
\(B_w=T_w+\operatorname{tr}_{\mathbb F_2}(T_w)I\).
For an actual pair \(1,u,v\) satisfying the original cubic condition, a degree-one adjoint chain requires dependence over \(\mathbb F_2\) of
\[
 B_u,\ B_{u^{-1}},\ B_v,\ B_{v^{-1}},\
 B_{u^{-1}v},\ B_{v^{-1}u}.
\]
This is a necessary first-residue test, not a sufficient chain criterion or a theorem based only on unlabelled flags.

The actual common-character pair \(u=bca,\ v=cab\) satisfies
\[
 \operatorname{Nrd}\bigl(x(\rho(u)-I)+y(\rho(v)-I)\bigr)
   =\frac{s}{(s+1)^2}(x^3+x^2y+y^3),
\]
and its six residues are independent, excluding a degree-one chain.
A separate pair \(u=(bca)^{-1},\ v=cab\) has the same cubic norm and dependent first residues, but has a nonzero adjoint determinant at the specified finite-field point below.
Thus neither a chain nor equality of the matrix pole orders follows from the weaker residue and common-norm data.

The retained exact fourteen-word probe checks 91 pairs.
Its 21 original-cubic passes, including six with independent first residues, are all excluded by the existing adjoint-determinant test.
This finite run supplies no new finite-annihilator support coverage, and gives no bound on arbitrary words or the remaining higher chains.

## Argument

### Exact normalization and pole orders

Put \(\pi=s+1\), and use \(E=\mathbb F_8\), \(K=\mathbb F_2(s)\), \(X^3=s\), \(Xa=\sigma(a)X\) and the actual lift \(\rho\) of C108.
Take a nonempty irreducible normal word for an element \(w\) in the type kernel, using the [positive-then-negative normal form](../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
Let it contain \(m\) positive and \(n\) negative letters.
In particular \(m-n\) is divisible by three.
Replace every negative letter \(p^{-1}\) by
\[
       Y_p=\pi(X+c_p)^{-1}=X^2+c_p^4X+c_p^6,
\]
and let \(F_w\in E[X;\sigma]\) be the resulting ordered polynomial product.
The actual lift is exactly
\[
       \rho(w)=\pi^{-k_w}F_w,
       \qquad k_w=n+\frac{m-n}{3}=\frac{m+2n}{3}>0.
 \tag{1}
\]
This retains both the denominators introduced by inverse letters and the lift's signed-exponent normalization.
The reduced norm of \(F_w\) is \(\pi^{m+2n}=\pi^{3k_w}\).

Let \(T_w\) be the \(\mathbb F_2\)-linear endomorphism of \(E\) obtained from \(F_w\) by sending \(X\) to \(x\mapsto x^2\), and coefficients to multiplication on \(E\).
This sets \(s=1\).
C108 proves
\[
        \operatorname{rank}_{\mathbb F_2}T_w
             =\begin{cases}2,&n=0,\\1,&n>0.\end{cases}
 \tag{2}
\]
In particular \(T_w\ne0\).

This reduction has the same matrix rank as the fixed splitting representation reduced at \(s=1\).
For clarity, on the \(\mathbb F_2\)-basis \(1,\theta,\theta^2\) of \(E\), use the matrix with rows given by the three embeddings \(1,\sigma^2,\sigma\) of that basis.
It intertwines multiplication by a constant with the diagonal matrix \(\operatorname{diag}(c,\sigma^2c,\sigma c)\), and intertwines Frobenius with the splitting matrix of \(X\) at \(s=1\).
It is invertible: its three columns are the values of the basis under the three distinct embeddings, equivalently a Vandermonde matrix on the three distinct conjugates of \(\theta\).
Thus (2) also proves that the polynomial splitting matrix of \(F_w\) is primitive at \(\pi\), without a change of the actual word normalization.

It follows from (1) that the exact maximum entry pole order of \(M(\rho(w))\) at \(\pi\) is \(k_w\).
The same is true of \(M(\rho(w)-I)\): subtracting \(\pi^{k_w}I\) from the primitive numerator does not change its nonzero reduction.
The inverse normal word is again irreducible, with \(n\) positive and \(m\) negative letters, so
\[
                   k_{w^{-1}}=\frac{2m+n}{3}.        \tag{3}
\]
Inversion reverses each run and the mixed join, preserving precisely the forbidden-pair conditions of the normal form.
These are matrix entry pole orders, not orders of the scalar determinant \(\operatorname{Nrd}(\rho(w)-I)\).

### A necessary first-residue relation for a degree-one chain

Define the trace-zero element and its primitive residue by
\[
 \begin{split}
 Q_w&=\rho(w)+\operatorname{Trd}(\rho(w))I,\\
 B_w&=T_w+\operatorname{tr}_{\mathbb F_2}(T_w)I_E.
 \end{split}                                                    \tag{4}
\]
The notation \(\operatorname{tr}_{\mathbb F_2}\) means the ordinary matrix trace of the endomorphism of the three-dimensional \(\mathbb F_2\)-space \(E\).
The intertwining just described identifies it with the reduction of the reduced trace.
Thus \(B_w\) is exactly the reduction of \(\pi^{k_w}Q_w\).
It is nonzero: if it were zero, the nonzero map \(T_w\) would be scalar, hence would have rank three, contrary to (2).
In particular the exact maximum entry pole order of \(Q_w\) remains \(k_w\).

For actual \(1,u,v\) satisfying the original cubic condition, [C110 v5](../claims/Yin_C_A0110_v5.md#statement) identifies a degree-one chain with dependence over \(K\) of the six elements
\[
 Q_u,Q_{u^{-1}},Q_v,Q_{v^{-1}},Q_{u^{-1}v},Q_{v^{-1}u}.
 \tag{5}
\]
Consequently such a chain requires the six matrices
\[
 B_u,B_{u^{-1}},B_v,B_{v^{-1}},B_{u^{-1}v},B_{v^{-1}u}
 \tag{6}
\]
to be linearly dependent over \(\mathbb F_2\).
Indeed scale each vector in (5) by its own central power \(\pi^{k_w}\).
Any nontrivial \(K\)-linear relation between the scaled vectors can have its coefficients multiplied by a common scalar so that they are integral at \(\pi\) and at least one is a unit.
Their reductions are in the residue field \(\mathbb F_2\), not arbitrary extension coefficients, and give a nonzero relation among (6).
Independent first residues therefore exclude a degree-one chain.

The converse has not been used: cancellation of a first residue may expose another coefficient without giving a rational relation.
For a rank-one primitive map its image line and kernel plane determine the map over \(\mathbb F_2\).
For a rank-two primitive map, the image and kernel alone need not determine the induced isomorphism between the two-dimensional quotient and image.
The criterion therefore retains the actual residue matrices, rather than asserting a conclusion from just unlabelled flags.

### A hand-checkable actual residual pair

Take \(u=bca\) and \(v=cab\).
Both are irreducible positive words of length three; each has type zero and \(\psi\)-value \(1+0+6=0\pmod7\).
They are distinct and nonidentity by uniqueness of the normal form.
Using \(c_b=\theta^3,c_c=1,c_a=\theta^4\), direct skew multiplication gives
\[
 U=\rho(u)=1+\frac{\theta^5X+\theta^4X^2}{\pi},
 \qquad
 V=\rho(v)=1+\frac{\theta X+\theta^2X^2}{\pi}.
 \tag{7}
\]
Both reduced traces are one.
For central variables \(x,y\), put
\(a=x\theta^5+y\theta\), \(b=x\theta^4+y\theta^2\).
The splitting determinant of \(aX+bX^2\) has only its two cyclic permutation terms, so
\[
              \operatorname{Nrd}(aX+bX^2)=sN(a)+s^2N(b).
\]
The constant ratios \(\theta/\theta^5=\theta^3\) and \(\theta^2/\theta^4=\theta^5\) both have minimal polynomial \(z^3+z^2+1\).
Thus
\[
 N(a)=N(b)=x^3+x^2y+y^3,
\]
and
\[
 \operatorname{Nrd}\big(x(U-I)+y(V-I)\big)
       =\frac{s}{\pi^2}(x^3+x^2y+y^3).
 \tag{8}
\]
This proves the original cubic condition and gives the exact common norm \(q=s/\pi^2\).
In particular, no inference from a finite quotient replaces the cubic identity on this pair.

In the basis \(1,\theta,\theta^2\), the first four residues in (6) are
\[
\begin{split}
 B_u&=\begin{pmatrix}1&1&1\\0&1&1\\0&0&0\end{pmatrix},&
 B_{u^{-1}}&=\begin{pmatrix}1&0&0\\0&1&1\\0&0&0\end{pmatrix},\\
 B_v&=\begin{pmatrix}0&0&0\\1&1&0\\1&1&1\end{pmatrix},&
 B_{v^{-1}}&=\begin{pmatrix}0&0&0\\1&1&0\\0&0&1\end{pmatrix}.
\end{split}                                                     \tag{9}
\]
For the first and third matrices, evaluate the numerators in (7) on \(1,\theta,\theta^2\).
For the inverse matrices, Cayley--Hamilton and norm one give
\(Q_{u^{-1}}=U^2+U\) and \(Q_{v^{-1}}=V^2+V\), since the respective traces of \(U,V\) are one.
Their primitive residues are therefore \(B_u^2\) and \(B_v^2\), which are the displayed second and fourth matrices.

The primitive unrecentered inverse residues are respectively \(B_{u^{-1}}+I\) and \(B_{v^{-1}}+I\).
Indeed (8) and \(q=\operatorname{Trd}(U)+\operatorname{Trd}(U^{-1})\) give inverse trace \(1+s/\pi^2\), and similarly for \(V\).
Multiplying the unrecentered primitive matrices for \(U^{-1}V\) and \(V^{-1}U\) gives nonzero trace-zero matrices, so both products have exact pole order three.
The last two residues in (6) are
\[
 B_{u^{-1}v}=\begin{pmatrix}0&0&0\\1&1&1\\1&1&1\end{pmatrix},
 \qquad
 B_{v^{-1}u}=\begin{pmatrix}1&1&1\\1&1&1\\0&0&0\end{pmatrix}.
 \tag{10}
\]
For comparison, the normal form of \(u^{-1}v\) is \(\mathtt{febFFF}\), which has \(m=n=3\) and hence the same pole order by (1).

The six matrices (9)--(10) are independent.
The six coordinates \((1,1),(1,2),(2,1),(2,2),(2,3),(3,1)\) already give a six-by-six matrix of determinant one over \(\mathbb F_2\).
Explicitly, if the six coefficients are \(a,b,c,d,e,f\), the first two coordinate equations give \(b=0\) and \(a=f\); subtracting the \((2,1)\) equation from the \((2,2)\) equation then gives \(a=0\), and hence \(f=0\).
The \((2,3),(3,1),(2,1)\) equations successively give \(e=c=d=0\).
The residue criterion therefore rules out a degree-one chain for this actual common-character pair even though it satisfies (8).
This conclusion concerns degree one; independent exclusion of the whole singular pencil on this pair is supplied by the bounded computation below.

### The bounded actual-input comparison

The separate [flag-probe program in J5](../computations/programs/Yin_J_A0005/readme.md#separate-common-character-flag-probe) reuses the established normalizer and keeps its earlier word-ball tests unchanged.
It takes exactly \(c^3,c^{-3}\), together with \([c,p]\) and their inverses for \(p=a,b,d,e,f,g\).
These give fourteen distinct nonidentity normal words and 91 unordered pairs, with both characters checked explicitly.
Every norm comparison is performed on that same actual pair by its exact homogeneous splitting determinant over \(\mathbb F_8[s]\).
All six first residues retain the individual central normalization (1).

The completed exact run found 60 common-norm passes and 21 original-cubic passes.
Six of those 21 had independent first residues; 27 of all 91 pairs had that property.
For all 21 cubic passes the program also found a nonzero adjoint determinant at a specified point with \(s,z\in\mathbb F_8\setminus\{0,1\}\), where \(z\) is the independent pencil parameter.
The actual word denominators are nonzero there, so each nonzero specialization proves that the original adjoint determinant is not identically zero.
No pair passing all three old C110 v1 conditions was found in this finite set.
There is consequently no demonstrated enlargement of the already excluded supports in this run.

The pair \(u=bca,v=cab\) above has a nonzero adjoint determinant \(\theta^6\) at \(s=\theta,z=\theta+1\).
There is also a concrete failure of the converse first-residue inference.
For \(u=(bca)^{-1}=\mathtt{ACB}\), \(v=\mathtt{cab}\), the exact norm polynomial is again
\[
             \frac{s}{\pi^2}(x^3+x^2y+y^3).
\]
The six residue matrices have rank five, with the last two equal to the matrix encoded by bits 36 under the J documentation's convention.
Nevertheless the adjoint determinant is \(\theta^6\ne0\) at \(s=z=\theta\).
This actual residual pair satisfies the original cubic and the first-residue dependence but has no polynomial kernel chain of any degree.
It also has different matrix pole orders, two for \(U\) and one for \(V\), despite their equal common norm \(s/\pi^2\).
Thus neither a degree-one chain nor equality of the matrix pole orders follows from the indicated weaker prime data and cubic test.

These specialization values and the complete finite scope are retained with the native program and its reproducible output specification; they are exact finite-field calculations, not numerical approximations or general word bounds.
The hand calculation (7)--(10) supplies the central example independently of the exhaustive count.

### Allocation consequence and the remaining gap

At the prime \(s=1\), a proposed actual degree-one pair must retain the six-word residue dependence (6) as well as its full rational chain equation.
This is a genuine additional necessary restriction on residual cubic-pass inputs, and it can be checked using finite primitive word products without arbitrary conjugation or loss of the pole normalizations.
No common invariant flag or forced word cancellation has been derived from that dependence.
The explicit dependent-residue example shows that a criterion using this first relation as a sufficient chain certificate fails even on the selected common-character domain.

The completed finite set yields no support coverage beyond the already retained adjoint determinant, and expanding the same word list would not by itself resolve the missing implication.
Stop this first-residue sufficiency branch.
A further investment would need a new relation involving higher coefficients, a justified finite jet bound for the actual chain coefficients, or a mechanism using the word constraints beyond (6).
There is no such bound or mechanism established here; the higher-chain cases and the original Task remain open.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:36 |
| status | open |
| reason | The exact pole and first-residue theorem, actual examples and bounded native comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact word poles, necessary residue dependence, actual residual examples and the finite-run limitation. |
| argument | [Argument](#argument) | Whole normalization, trace and field-residue proof, hand calculation, native exact finite comparison and its bounds. |

### Decision reviewed-primitive-residues

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:54 |
| status | proved |
| reason | Independent proof and native-program review verify the exact pole and residue statements and the complete bounded comparison without new support coverage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact normal-word poles, necessary residue dependence, actual examples and all stated finite-scope conclusions. |
| argument | [Argument](#argument) | Entire proof and J5 comparison, with a complete independent bounded run and separately implemented checks of the decisive examples. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0266_v1.md#whole-finding) | Entire stated scope and its exact mathematical, source and computation interfaces, with all limitations retained. |

## Current assessment

[Selected decision](#decision-reviewed-primitive-residues)
