---
author: Yin
---

# An entropy bound at a finite boundary and logarithmic tree displacements of kernel projections

For A0006 v2 on S49, [C1372](Yin_C_A1372_v1.md#statement) bounds a first moment by the rank at a cut.
Here we compare two scalar lists of Fourier masses, one recording every crossing and one recording only arrivals at a finite set.
This gives a logarithmic weight for actions on trees of arbitrary valence.
In the reverse direction one action on a line suffices.

## Statement

### Two lists of masses

Use a discrete group \(G\), left convolution, regular probability trace and its sum over matrix diagonals as \(\mathrm t\).
Let \(A\) be a rectangular matrix over \(\mathbb C G\) with \(k\ge1\) columns, \(P=\pi_{\ker A}\), and \(S\) the union of the supports of all entries.
Write
\[
           p_g=\sum_{i,j=1}^k|P_{ij}(g)|^2,\qquad
                 \sum_g p_g=\mathrm t(P)\le k .
\]
Let \(G\) act on a set \(Y\) and take a commensurated subset \(D\), meaning \(D\mathbin{\triangle}gD\) is finite for every \(g\).
Define
\[
 B=\bigcup_{s,t\in S}\big(D\setminus s^{-1}t D\big),\qquad
 \mu_y=\sum_{g:\,g y\in D}p_g,\qquad
 \nu_y=\sum_{g:\,g y\in B}p_g\qquad(y\notin D).
\]
In each \(G\)-orbit meeting \(B\), fix a point \(o_i\) of the orbit, write \(H_i\) for its stabilizer, and choose \(r_y o_i=y\) for \(y\) in the part \(B_i\) of \(B\) in this orbit.
Let \(J_i\) be the vertical stack of the \(r_y^{-1} I_k\) there.
For trace preserving subgroup expectations \(E_{H_i}\), set
\[
                     X=\bigoplus_i E_{H_i}(J_i P J_i^*).
\]
An empty sum of blocks has trace zero.
Use \(b_X(v)=\mathrm t\mathbf1_{(0,v]}(X)\) and \(L_-(X)=\int_0^1 b_X(v)\,dv/v\), omitting zero.

Then \(\nu_y>0\) whenever \(\mu_y>0\), and
\[
   \sum_{y\notin D}\mu_y\le\frac{k|B|}{4},\qquad
   \mathcal E=\sum_{\substack{y\notin D\\\mu_y>0}}
                  \mu_y\log\frac{\mu_y}{\nu_y}\le\frac14 L_-(X).        \tag{1}
\]
The two lists need not be probability distributions.
Every summand in \(\mathcal E\) is nonnegative.

### Trees

Let \(G\) act on a simplicial tree by automorphisms, with any base vertex \(o\).
Allow edge inversions.
Take \(Y\) to be all oriented edges and \(D\) those pointing toward \(o\), meaning that the head is closer to \(o\) than the tail.
Set \(\ell(g)=\operatorname{dist}(o,go)\).
Then
\[
 \begin{split}
     |B|&\le\sum_{s,t\in S}\ell(s^{-1}t),\qquad
     \sum_g p_g\ell(g)\le k|B|/4,\\
     \sum_g p_g\ell(g)\log(1+\ell(g))
        &\le\mathcal E+|B|\sum_g p_g\ell(g)
           \le (L_-(X)+k|B|^2)/4 .                                  \tag{2}
 \end{split}
\]

### The torsion-free questions

On all torsion-free groups, the following are each equivalent to the corresponding individual or uniform assertion of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), including transfer of effective bounds.
Use integral \(A\) throughout these tests.

* Bound \(\mathcal E\) for all actions on sets with the indicated \(D\).
* Bound the logarithmically weighted sum in (2) for all actions on trees.

Individual bounds require finiteness for each input.
Uniformity fixes bounds on matrix dimensions and total absolute coefficient sum, and on \(\max_{s\in S}|D\mathbin{\triangle}sD|\) in the first test or \(\max_{s\in S}\ell(s)\) in the second.
Use zero for an empty maximum.
For either equivalence it suffices to use line actions via translation by an integer character with height zero or one on every position of the input.
For the first test on a line use the corresponding directed edges and subset as above.

For the class of finitely presented torsion-free groups the same conclusions hold with finitely generated \(H_i\) in the individual tests.
The uniform tests on that class allow arbitrary stabilizers.

## Argument

### What the boundary determines

Use the [diagonal representation in C1372](Yin_C_A1372_v1.md#joint-input-and-output-spaces)
\[
                     \Phi(g)=\lambda(g)\otimes\rho(g),
\]
where \(\rho\) is the permutation representation on \(\ell^2(Y)\).
Write \(\widetilde A=\Phi(A)\), \(\widetilde P=\Phi(P)\).
Conjugation by the unitary acting by \(\rho(g)\) at group coordinate \(g\) takes the original representation with multiplicity to this one, so \(\widetilde P\) projects onto \(K=\ker\widetilde A\).
This formula also works for arbitrary cardinalities.
All operators used are matrices over \(M_G\) in the site and matrix indices, with trace \(\mathcal T\) given by summing the group traces over those indices.
We use rank as the trace of the closed range projection, with equality of initial and final dimensions by polar decomposition.

Write \(Q\) for the site projection onto \(D\) in the input space and \(I_B\) for restriction to the sites in \(B\).
Use the spaces
\[
       W=\overline{QK},\qquad K_+=K\cap\operatorname{ran}Q,\qquad
       V=W\ominus K_+,\qquad F=Q\widetilde P(I-Q).
\]
As in the [two spaces in C2210](Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments), the closed range of \(F\) is \(V\) and \(FF^*\le\pi_V/4\).
Indeed \(Q\widetilde P Q\) has support \(W\) by polar decomposition, with eigenspace at one \(K_+\) by equality of the two projection norms.
Its product with its complement equals \(FF^*\).

Any vector \(w\in W\) with \(I_B w=0\) belongs to \(K_+\).
In fact \(\widetilde A w\) belongs to the closed span of outputs from outside \(D\), by approximation of \(w\) by \(Qx\), \(x\in K\), and \(\widetilde A Qx=-\widetilde A(I-Q)x\).
These outputs are supported on \(\bigcup_{t\in S}t(Y\setminus D)\).
On the other hand \(w\) is supported on \(D\setminus B\).
If \(s y=t y'\) with \(y\in D,\ y'\notin D\), then \(y\notin s^{-1}t D\), forcing \(y\in B\).
Thus the two output supports are disjoint, proving the assertion.
In particular \(I_B\) is injective on \(V\), so \(\mathcal T(\pi_V)\le k|B|\).

### Comparing the positive spectrum

Let \(M=\overline{I_B W}\), \(M_+=\overline{I_B K_+}\), and let \(Q_0\) project onto \(M\ominus M_+\).
The map \(Q_0 I_B|_V\) has dense range in that difference space.
It is also injective.
To see the latter, let \(V_0\) be its kernel.
Then \(I_B V_0\subseteq M_+\).
Let \(R_\epsilon\) be the spectral projection above \(\epsilon>0\) of \(I_B\pi_{K_+} I_B^*\).
It increases to \(\pi_{M_+}\) as \(\epsilon\downarrow0\).
Every vector of its range lifts to \(K_+\) under \(I_B\) by the bounded inverse on this spectral cut followed by \(\pi_{K_+} I_B^*\).
If \(w\in V_0\) and \(I_B w\in\operatorname{ran} R_\epsilon\), subtracting this lift leaves a vector of \(W\) vanishing on \(B\), hence in \(K_+\).
This implies \(w=0\).
Therefore \((\pi_{M_+}-R_\epsilon)I_B\) is injective on \(V_0\).
The trace of that difference of projections tends to zero in the finite boundary space.
This proves the injectivity claim and
\[
                    \mathcal T(\pi_V)=\mathcal T(Q_0).
\]

Put \(\widetilde X=I_B\widetilde P I_B^*\), with support \(M\).
It is unitarily conjugate to \(X\) inside matrices over \(M_G\).
Indeed entries between different orbits vanish, and in one orbit the block from site \(y\) to \(x\) retains in \(P\) precisely the coefficients at \(g\) with \(g y=x\), by the permutation representation.
This criterion is \(r_x^{-1}g r_y\in H_i\).
Conjugating by the diagonal of the \(r_x^{-1}I_k\) therefore gives exactly the block \(E_{H_i}(J_i P J_i^*)\).
This calculation holds in trace \(L^2\) by taking coefficients at the identity input in \(G\).
In particular \(X\) is a contraction.

Write \(D_V=(I_B|_V)^*(I_B|_V)\) in the finite corner on \(V\), an injective positive contraction.
On \(Q_0\) the compression \(Q_0\widetilde X Q_0\) is injective and dominated by
\[
          (Q_0 I_B|_V)(Q_0 I_B|_V)^* .
\]
Indeed \(Q\widetilde P Q\le\pi_W=\pi_{K_+}+\pi_V\) and the restriction followed by \(Q_0\) kills \(K_+\).
By polar decomposition between spaces of equal dimension the dominating operator has the same positive law as the reverse product, which is at most \(D_V\).
The low spectral subspace of the compression has the same form bound in \(M\), so its dimension cannot exceed the positive low count of \(\widetilde X\).
This proves, as in [C2210 (4)–(5)](Yin_C_A2210_v1.md#the-two-spaces-of-initial-segments),
\[
                         b_{D_V}(s)\le b_X(s),\qquad
                         L_-(D_V)\le L_-(X).                            \tag{3}
\]

### Computing the two lists

For \(y\notin D\) write \(E_y\) for the projection onto that input site and \(A_y=F E_y F^*\).
Then
\[
      \mathcal T(A_y)=\mu_y,\qquad
      \mathcal T(D_V^{1/2} A_y D_V^{1/2})=\nu_y .
\]
Indeed the first trace is the sum of squared norms of the outputs of \(F\) on the \(k\) identity basis vectors at that input site.
At \(g\) only the site \(gy\) receives the coefficient matrix of \(P\), retained just when \(gy\in D\).
The second trace is the squared trace Hilbert norm of \(I_B F E_y\) by traciality and is computed with \(gy\in B\).
Since \(D_V\) is injective, \(\nu_y>0\) if \(\mu_y>0\).

The sum of all \(A_y\) is \(FF^*\le\pi_V/4\), yielding the first inequality in (1).
For \(\mu_y>0\) use the probability on the spectrum of \(D_V\) given on spectral projections \(E\) by \(\mathcal T(E A_y)/\mu_y\).
It has mean \(\nu_y/\mu_y\) and gives no mass to zero.
By scalar Jensen for the negative logarithm,
\[
           \mu_y\log(\mu_y/\nu_y)
                 \le\mathcal T\big(A_y^{1/2}(-\log D_V)A_y^{1/2}\big),
\]
where the trace is read by increasing bounded truncations of the positive function.
Sum over finite subsets and then use the bound for \(FF^*\) and (3).
This proves (1), including for infinite values.

### The ordering of edges

For a tree, \(gD\) consists of orientations toward \(go\).
Thus \(D\setminus gD\) contains one orientation of each edge on the path from \(o\) to \(go\).
In particular \(|D\mathbin{\triangle}gD|=2\ell(g)\), and a union bound gives the claimed estimate on \(B\).
The inputs \(y\notin D\) with \(gy\in D\) are the edges on the path from \(o\) to \(g^{-1}o\) oriented away from \(o\).
Their number is \(\ell(g)\), giving the first moment by (1).

Put \(f(y)=1+\operatorname{dist}(o,\operatorname{tail}(y))\) for \(y\notin D\).
At the inputs just described its values are \(1,\ldots,\ell(g)\).
For \(\mu_y>0\) use \(\log u\le u-1\) at \(u=f(y)\nu_y/\mu_y\) to get
\[
       \mu_y\log f(y)+\mu_y
           \le\mu_y\log(\mu_y/\nu_y)+ f(y)\nu_y .
\]
The last term sums to at most \(|B|\sum_g p_g\ell(g)\), since at most \(|B|\) inputs map into \(B\) for any \(g\), and each eligible value of \(f\) is at most \(\ell(g)\).
The left side sums to
\(\sum_g p_g(\log(\ell(g)!)+\ell(g))\).
For \(d\ge1\) integral, \(\log(d!)\ge d\log d-d+1\) by integration and \(d\log(1+1/d)\le1\).
Thus \(\log(d!)+d\ge d\log(1+d)\), also at \(d=0\).
This gives (2).

### Applying the two tests

If the corresponding torsion-free lower bound holds, [C2711](Yin_C_A2711_v1.md#the-torsion-free-questions) bounds the negative logarithm of each block of \(X\).
The point stabilizers are precisely the subgroups used there.
For uniformity the number of blocks and the dimensions and coefficient sums of the observing matrices are controlled by \(k\) and \(|B|\).
Writing \(a=\max_{s\in S}|D\mathbin{\triangle}sD|\), the triangle inequality gives \(|B|\le2a|S|^2\), and \(|S|\) is bounded by the coefficient sum for integral \(A\).
For trees use \(a=2\max_{s\in S}\ell(s)\).
The finitely presented cases of C2711 use finitely generated stabilizers for individual finiteness and allow all stabilizers under a uniform bound.
This proves the upper bounds.

Conversely, an entropy bound on the line bounds the logarithmically weighted displacement by (2).
Given a square integral input on \(J\), take the row on \(G=J\times\mathbb Z\) from [C2210 (2)](Yin_C_A2210_v1.md#the-integral-questions).
The height character acts by translations on the integer line, and the stabilizers of directed edges are \(J\).
The row has heights zero and one and the required size and coefficient control.
The displacement sum is
\[
                 2\sum_{n\ge1} n\log(1+n)\|P_n\|_2^2
\]
where \(P_n\) is the coefficient at height \(n\), using the summed norm over \(J\).
This follows by Parseval at each height and selfadjointness of the projection.
By C2210 (3) and the coefficient comparison there, a bound for this sum controls the negative logarithm of the original input with effective costs.
In the finitely presented version direct product with the infinite cyclic group preserves finite presentation.
If the original base is uncountable the calculation on this graph uses just the countable subgroup generated by its labels and the same coefficients, by [subgroup inclusion](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
This proves the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-boundary-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithm of the ratio of total to boundary arrivals for a permutation action, a weighted first moment on any tree, and equivalent torsion-free lower-bound questions. |
| argument | [Argument](#argument) | An injective boundary restriction after removing supported solutions, a finite matrix of subgroup expectations, spectral Jensen on the two lists, path counting, and the graph on the line. |
| dependency | [C1372](Yin_C_A1372_v1.md#decision-reviewed-joint-cuts) | The representation on the group times the sites and the Fourier coefficient computation. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | The compressed form comparison at a cut and the graph test for the negative logarithm. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Bound via expectations on arbitrary subgroups, with the indicated separate conditions for finite presentation. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Restriction of the graph calculation to the countable subgroup generated by the required positions. |

### Decision reviewed-boundary-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:39 |
| status | proved |
| reason | A spectral lift of the boundary restrictions identifies the full dimension after division by the supported solutions. The two coefficient lists are the mass and its observed portion, so spectral Jensen charges the finite compression once. The factorial count uses the actual orientations even with edge inversions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithm of the ratio of total to boundary arrivals for a permutation action, a weighted first moment on any tree, and equivalent torsion-free lower-bound questions. |
| argument | [Argument](#argument) | An injective boundary restriction after removing supported solutions, a finite matrix of subgroup expectations, spectral Jensen on the two lists, path counting, and the graph on the line. |
| dependency | [C1372](Yin_C_A1372_v1.md#decision-reviewed-joint-cuts) | The representation on the group times the sites and the Fourier coefficient computation. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | The compressed form comparison at a cut and the graph test for the negative logarithm. |
| dependency | [C2711](Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) | Bound via expectations on arbitrary subgroups, with the indicated separate conditions for finite presentation. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Restriction of the graph calculation to the countable subgroup generated by the required positions. |
| review | [R2711](../audits/reviews/Yin_R_A2711_v1.md#finding) | Independent verification of the full statement and argument, closure and trace details, the two lists, the tree ordering and the two class-wide equivalences. |
