---
author: Yin
---

# Exponentially many required prefixes in a modular residual at fixed size

Take the [single-prime construction of C642](Yin_C_A0642_v1.md#two-torsion-free-groups).
For some choices of fixed lifts in the original group of [C607](Yin_C_A0607_v1.md#statement), even a gate that applies an arbitrarily long geometric sum along any cyclic subgroup cannot give a short circuit for the residual.
The directions can change at every gate.
There is no bound on integer coefficients, the lengths of group elements or the number of additions implicit in one cyclic polynomial.
We use two of the stable letters of the original presentation, reserving their blocks before making the lifts.

I developed this test on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
It concerns products of any fixed number of cyclic factors on different variables, beyond [the single directions in C764](Yin_C_A0764_v1.md#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual).
Here the group labels are in the specified group or in overgroups carrying the indicated homomorphism.
The proof forces an integral multiplier for one particular right factor from the projection equation itself.

## Statement

### A fixed lifting problem

Fix a sufficiently large prime \(p\) and use the finitely presented torsion-free \(H=H_p\) with central element \(s\) of infinite order in C607.
Let \(b=8p^6\).
There are fixed integral matrices
\[
           U\in M_{t,b}(\mathbb ZH),\qquad
           V\in M_{b,t}(\mathbb ZH),\qquad
           t>2b,\qquad UV\equiv (1-s)I_t\pmod p
\]
with \(VV^*\) boundedly invertible.
Use the group trace summed on matrix diagonals, and \(P=\pi_{\ker V}\), of trace \(t-b\).
Write
\[
      l=a+\lfloor\log_p a\rfloor,\qquad Y_a=(1-s^{p^l})I_t
                        \qquad(a\ge1).
\]

For every \(a\) there are integral \(M_a,T_a\) over \(H\) with
\[
                            M_a V=Y_a-p^a T_a .
\]
In particular the weaker condition
\[
                           T P=p^{-a}Y_a P                           \tag{1}
\]
is attainable by an integral \(t\)-square matrix.
As in [C642 (i)](Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values), the stack of \(V\) and any such \(T\) is injective and has singular mass at least \(t-b\) in \((0,2p^{-a}]\).

### A bound even with cyclic polynomials

For the data above there is a marking homomorphism
\[
       \varphi:H\longrightarrow
              \mathcal L=\mathbb Z^{(\mathbb Z)}\rtimes\mathbb Z
\]
where the second factor acts by translation.
One may work in any overgroup of \(H\) to which \(\varphi\) extends.
This includes the HNN extension in C642 adjoining a conjugation from \(s\) to \(s^p\).
For a group \(J\) in use, allow products of sets
\[
              x_0\langle g_1\rangle x_1
                 \cdots\langle g_r\rangle x_r
                        \qquad(x_i,g_i\in J),                        \tag{2}
\]
including singletons for \(r=0\).
Let \(T\) be integral over \(J\) satisfying (1).
If the support of any diagonal entry is covered by \(m\) sets of the form (2), each with at most \(r\) cyclic factors, then for \(a\ge2\) and \(d=3r+1\),
\[
            \boxed{\quad 2^{a-1}
                    \le m\big(4d^4(1+d(a-1))\big)^d .\quad}        \tag{3}
\]

Consequently, a linear circuit computing \(T\) needs \(\Omega(a/\log(2+a))\) gates even with the following operations on registers.
One gate sums up to two previous registers or inputs, each after left multiplication by an arbitrary term
\[
                         x\, f(g)\, y
\]
with \(x,g,y\in J\) and \(f\) any integral Laurent polynomial.
Copies and reuse are unrestricted and outputs select registers or inputs.
The same lower bound holds for a single diagonal entry.
In particular a fixed number of products of a bounded number of long sums on unrelated directions cannot give the residual.
The support bound makes no sign assumption.
It does not cover arbitrary right factors, or overgroups in which the map to \(\mathcal L\) is unavailable.
The fixed lift here has an added factor congruent to the identity, so the bound is no restriction on the complexity of the best choice of lift for a given modular factorization.

## Argument

### Reserving two letters

Use [C607 (8)](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial), with the change to the prime field there.
The \(N\) stable letters \(\gamma_i\) act on \(F_i\times\langle s\rangle\) by the automorphisms in that construction.
All these associated groups lie inside the starting group \(G\times\langle s\rangle\) of that presentation.
The stable letters freely generate, since killing the starting group retracts onto the free group on those letters.
Use \(u=\gamma_{N-1}, v=\gamma_N\) and denote by \(H_0\) the group before adjoining \(u,v\).
The presentation of \(H\) is a multiple HNN extension of \(H_0\) on the last two letters, each with equal initial and terminal subgroups, denoted \(A_u,A_v\).
Use the retraction
\[
                        \pi:H\to\mathbb F(u,v)
\]
killing \(H_0\).

Remove the last two outer diagonal blocks of the target in C607, by removing their rows on the left factor and their columns on the right.
This leaves \(t=2(N-2)(R-1)>2b\) for large \(p\) by the estimates of C607.
Both factors use only \(H_0\), since the letter \(\gamma_i\) comes from the block diagonal conjugation with that outer index.
The remaining product modulo \(p\) is still \((1-s)I_t\).
Choose integral lifts \(U,V_*\) in \(H_0\).

Let \(g=\gamma_1\) and
\[
               B=[I_b\ \ g I_b\ \ 0],\qquad V_0=V_*+pL B
\]
for a sufficiently large positive integer \(L\).
Since \(BB^*=2I_b\), \(V_0V_0^*\) is boundedly invertible, and \(P_0=\pi_{\ker V_0}\) converges in norm to \(P_B=\pi_{\ker B}\) as \(L\to\infty\).
Indeed divide by \(pL\) and use the kernel formula \(I-C^*(CC^*)^{-1} C\).

For every square-summable row \(z\) supported in one left coset of \(A_u\) or of \(A_v\),
\[
                   \|z P_B\|_2^2\ge\tfrac12\|z\|_2^2 .
\]
In fact the first \(2b\) coordinates of \(P_B\) give diagonal blocks \(I_b/2\) and off-diagonal blocks \(-g I_b/2,-g^{-1}I_b/2\).
The translated row components have disjoint support from the original coset since \(g\) belongs to neither associated subgroup, by the retraction onto all stable letters.
The remaining coordinates are unchanged.
Fix \(L\) making \(\|P_0-P_B\|<1/4\).
As right multiplication on rows in trace square norm has the same operator norm bound, this gives
\[
              z P_0=0\quad\Longrightarrow\quad z=0                  \tag{4}
\]
on either kind of coset.

### An integral consequence of the projection equation

Put
\[
  D=(2+u)v,\qquad C=1-pD,\qquad V=V_0 C,\qquad
  Q=C^{-1}=-\sum_{j\ge1}p^{-j}D^{-j}.
\]
The scalar right multiplication of the matrix means multiplication by \(C I_t\).
The inverse series converges absolutely in coefficient sum since
\[
                D^{-1}=v^{-1}\sum_{h\ge0}(-1)^h2^{-h-1}u^h
\]
has coefficient sum in absolute value one.
Thus \(VV^*\) is boundedly invertible by the positive lower bound for \(CC^*\).
The modular product is unchanged.
Existence of \(M_a,T_a\) follows from [C642 (g) and its binomial step](Yin_C_A0642_v1.md#raising-the-precision), which use only that modular product and centrality of \(s\).
The trace of \(P\) follows by polar decomposition.
The two binomial terms of \(Y_a\) are the identity and a group element of infinite order, so \(Y_a\) is injective by the bilateral shift on each cyclic coset.
Hence (1) makes the stack injective.
On \(P\) its norm is at most \(2p^{-a}\), giving the asserted mass by intersection with the strict upper spectral subspace.

We show that for every finite integral \(X\) on \(H\) with \(X P=0\),
\[
                                 X Q\text{ is integral over }H.     \tag{5}
\]
First \(X Q P_0=0\), since \(Q\) maps \(\ker V_0\) into \(\ker V\).
Fix a row of \(X\) and a finite list of group labels \(x\) supporting its entries.
Every group label of the product row with \(Q\) belongs to this list times words
\[
                     w=v^{-1}u^{h_1}\cdots v^{-1}u^{h_j},
                    \qquad j\ge1,\ h_i\ge0.
\]
These are reduced stable words with lengths \(j+\sum h_i\).
The expression with \(j=1\) is \(v^{-1}u^{h_1}\).

Use the strong form of the HNN normal form test as in [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).
For each pair \(x,x'\) fix an expression in \(H_0,u,v\) of \(x^{-1}x'\) and let \(B_*\) bound the numbers of stable letters in these expressions.
Left cosets of \(H_0\) containing any \(xw\) with \(|w|\le B_*\) are finite in number.
In every other occupied coset, all representations \(xw\) have \(|w|>B_*\).
Two such representations in the same coset give
\[
                            w^{-1} x^{-1}x' w'\in H_0 .
\]
In reducing this expression to \(H_0\), stable letters are paired by successive pinches, hence with no crossing pairs.
No two letters in the left word \(w^{-1}\) can pair with one another, since each stable generator there occurs with just one sign, and likewise in \(w'\).
If the first letter paired inside the middle expression, all the other letters of the left word would also have to pair there.
This is excluded by the length bound.
Thus the first letter pairs in the right word, necessarily with its last letter since otherwise further right letters could not pair.
The last pinch puts the displayed element in the associated subgroup determined by that first letter, since the two associated subgroups for each stable letter agree.
Fixing the first representation \(xw\) in the coset therefore puts the whole product row there in a single translate of \(A_u\) or \(A_v\).

Right multiplication by \(P_0\) respects these \(H_0\)-cosets since its entries are in \(\mathcal N(H_0)\).
Thus (4) makes the row vanish on all but the finitely many exceptional cosets.
In each fixed coset there are only finitely many representations \(xw\), since \(\pi(xw)\) is fixed on the coset and determines \(w\) given \(x\).
It follows that \(XQ\) has finite support.

Use height given by exponent sum in \(v\), zero on \(H_0,u\).
In \((XQ)(1-pD)=X\) the terms of \(D\) have height one.
Starting below the finite support and comparing each height in turn proves integrality, giving (5).

### The compulsory prefixes

If (1) holds over \(J\), restrict each entry of \(T\) to \(H\), denoting the result by \(T_H\).
This preserves (1) since the rows of \(P\) are square summable and supported in \(H\), and left translation by any label outside \(H\) contributes nothing there.
Apply (5) with \(X=Y_a-p^a T_H\).
Writing \(N_a=X Q\), we have
\[
             N_a\equiv Y_a\sum_{j=0}^{a-1}p^j D^j\pmod{p^a}
\]
by multiplying \(N_a(1-pD)=X\) by the finite geometric sum.
Put \(n=a-1\).
For each binary word \(\epsilon=(\epsilon_0,\ldots,\epsilon_{n-1})\) form
\[
                         w_\epsilon=\prod_{i=0}^{n-1} u^{\epsilon_i} v
\]
in increasing order.
Its coefficient at every diagonal of \(N_a\) is nonzero modulo \(p^a\).
Indeed only the last power contributes by height, its words are distinct under \(\pi\), and \(s^{p^l}\) is nontrivial in the kernel of \(\pi\).
The coefficient is congruent to \(p^n 2^{n-\sum_i\epsilon_i}\), with \(p\) odd.

As \(Y_a Q\) only has strictly negative heights, each such coefficient requires for that diagonal a label \(y\) of \(T_H\) with \(y w=w_\epsilon\) for some word \(w\) in the support description of \(Q\).
Thus
\[
                   y=w_\epsilon u^{-h_j} v\cdots u^{-h_1} v .
\]

Take \(\varphi\) given by \(\pi\) followed by sending \(u\) to an integer one at position zero and \(v\) to translation by one in \(\mathcal L\).
For (1) over a larger \(J\), use the stipulated extension.
The HNN example in the statement admits one since \(s\) maps to the identity, so one can send the additional letter to the identity.
In \(\mathcal L\) write \((f,j)(f',j')=(f+S^j f',j+j')\) with \((S f)(i)=f(i-1)\).
The configuration of \(\varphi(y)\) is zero at all negative positions and equals \(\epsilon\) on \([0,n)\).
The rest of the displayed word for \(y\) only uses positions from \(n\) on.
Thus every binary prefix with this blank past is required.
This is a statement about images of individual labels, even if some coefficients cancel under \(\varphi\).

### Counting with a blank past

In images of one set (2) every configuration is a sum
\[
                        \sum_{i=1}^{d} c_i S^{s_i} f_i             \tag{6}
\]
of translates of at most \(d=3r+1\) fixed sequences bounded below in support.
We allow arbitrary real \(c_i\) and integer \(s_i\), and pad with zero sequences.
Indeed each fixed intervening element contributes one translate.
For powers of \((f,0)\) use multiples of a translate of \(f\).
For \(j\ne0\) solve \(f=(I-S^j)b\) with \(b\) supported on a half-line bounded below.
For \(j>0\) use \(\sum_{q\ge0} S^{qj} f\), and for \(j<0\) use \(-\sum_{q\ge1} S^{-qj} f\), both locally finite.
The configuration of the \(m\)-th power of \((f,j)\) is \(b-S^{mj}b\) for every signed integer \(m\), by the multiplication rule.
The difference has finite support even if \(b\) does not.
This proves (6).

In a fixed space spanned by at most \(d\) such sequences there are at most \(d\) possible first nonzero positions of nonzero members.
Indeed vectors with distinct first positions are linearly independent by reading the first position successively.
Apply this also to any span after relative translations have been fixed.

Start with one block per summand of (6), each consisting of a variable vector from its fixed span with one free translation.
If a sum with zero past has a nonzero block contribution starting before zero, its earliest starting position must occur at least twice.
Choose two tied blocks, and choose the first positions **before translation** of their contributing vectors.
There are at most \(d^4\) choices for this pair of blocks and positions.
The difference of the two translations is determined by the tie.
Combine the blocks, replacing the pair by a single translated span using that relative shift.
Its dimension is at most the sum of the two previous dimensions.
The total of the dimensions stays at most \(d\).
The resulting list of spans is fixed by the choices and still represents the given sum.

Repeat until each nonzero contribution starts at or after zero.
There are fewer than \(d\) mergers, with a possible stop at each stage.
Thus at most \((2d^4)^d\) final lists suffice.
In a final list, for each block ignore it on \([0,n)\) or choose its first position from the at most \(d\) possibilities before translation and its first position in \([0,n)\) after translation.
This gives at most \((1+dn)^d\) choices.
For each choice the prefix belongs to a vector space of dimension at most \(d\).
There are at most \(2^d\) binary vectors in that space by projection onto a maximal independent list of coordinates.
Multiplying the bounds and using the \(2^n\) required words proves (3).

Finally, on expanding a circuit of \(h\) gates from its output toward an input, each path has length at most \(h\) and there are at most \(2^h\) paths.
For a fixed diagonal entry keep just the paths starting from its input.
Each path has support contained in (2) with \(r\le h\), collecting adjacent fixed translates.
If \(h\le a\), (3) gives \(a-1\le O((1+h)\log(2+a))\) by taking logarithms.
For \(h>a\) the bound already holds.
This proves the claimed circuit lower bound.

## Current assessment

[Selected decision](#decision-reviewed-prefix-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:47 |
| status | open |
| reason | The fixed lifting problem, integrality from its projection equation and the support and gate estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All group and lift choices, attainable projection equation, singular mass, (3), scope of the overgroups and the circuit bound. |
| argument | [Argument](#argument) | Stable letters, row cosets, (4)–(5), prescribed coefficients and binary prefixes, counting and circuit expansion. |
| dependency | [C607](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | The actual group, stable letters and matrices in (8) and the dimension bounds after deleting two outer blocks. |
| dependency | [C642](Yin_C_A0642_v1.md#raising-the-precision) | Congruences at all powers with a fixed right lift, using only the central binomial factorization. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Successive pinches for the two stable letters in the HNN normal form. |

### Decision reviewed-prefix-count

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:57 |
| status | proved |
| reason | I accept the proof for this fixed lift. The two unused letters force finite support before the reduction modulo each power, and ties of first positions control every translated span even when the directions vary. The bound leaves the choice of lift open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All group and lift choices, attainable projection equation, singular mass, (3), scope of the overgroups and the circuit bound. |
| argument | [Argument](#argument) | Stable letters, row cosets, (4)–(5), prescribed coefficients and binary prefixes, counting and circuit expansion. |
| dependency | [C607](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | The actual group, stable letters and matrices in (8) and the dimension bounds after deleting two outer blocks. |
| dependency | [C642](Yin_C_A0642_v1.md#raising-the-precision) | Congruences at all powers with a fixed right lift, using only the central binomial factorization. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Successive pinches for the two stable letters in the HNN normal form. |
| review | [R1248](../audits/reviews/Yin_R_A1248_v1.md#finding) | R1248 checked the block deletion, normal form and projection step, integral recurrence, forced prefixes, spectral mass and entire circuit bound for these overgroups. |
