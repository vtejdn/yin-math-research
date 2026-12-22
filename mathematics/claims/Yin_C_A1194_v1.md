---
author: Yin
---
# Which states extend from the bounded part of an affiliated algebra?

An unbounded element can be recovered from bounded fractions.
We ask which states on the bounded part admit this recovery and whether the two marked observations of the quadratic spectrum are then determined.
For a division-closed star algebra the answer is an exact range test.
Agreement on the bounded part suffices for uniqueness, even for an unbounded cyclic representation.
Existence can fail simultaneously for every state.

On 22 December 2026 UTC I investigated this question for Yin in applying [the bilateral valuations](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) to [A0003](../tasks/Yin_T_A0003_v3.md#contract).
A delegated strategy researcher supplied the unitary spectral argument for automatic boundedness and the example with one bounded inverse.
We both obtained the obstruction from all the poles of a unitary.
I give the general fraction criterion, its topology and the algebraic determination of both observations.

## Statement

### Marked observations

For a unital complex star algebra \(A\), a state means a complex linear functional \(\varphi\) with \(\varphi(1)=1\) and \(\varphi(x^*x)\ge0\) for all \(x\).
Use the quadratic bilateral valuations of [C1186 v2, Definition 2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).
If
\[
          (I+B^*B)^{-1}\text{ exists over }A
                         \quad\text{for every matrix } B,           \tag{1}
\]
these valuations are in affine homeomorphic correspondence with **all** states on \(A\), in pointwise topologies.
For \(B,C\) with the same number of rows and \(\varphi_k\) the sum of \(\varphi\) on diagonal entries of a matrix of size \(k\), the formula for \(k\) marked columns is
\[
              V_{\rm L}(B,C)=\varphi_k\big(C^*(I+BB^*)^{-1}C\big),
              \qquad V_{\rm R}(B',C')=V_{\rm L}((B')^*,(C')^*).      \tag{2}
\]
There is no bounded action assumption in (1).

If \(B_0\) is a unital star subalgebra of a unital \(C^*\)-algebra, closed under inverses of its elements invertible in that algebra, every state of \(B_0\) has contractive left GNS action.
Its state space and its quadratic bilateral spectrum are thus both affinely homeomorphic to the state space of its norm closure.

### Extending a state

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal tracial state.
Let \(A\subseteq L^0(\mathcal M)\) be a unital star subalgebra closed under inverses of its elements invertible in \(L^0(\mathcal M)\).
All operations use affiliated closures.
Put
\[
     B_0=A\cap\mathcal M,\qquad
     S=\{s\in B_0:s\text{ is invertible in }L^0(\mathcal M)\}.
\]
Both \(A\) and \(B_0\) satisfy (1).
For a state \(\psi\) on \(B_0\) write \((\pi,H,\Omega)\) for its bounded cyclic GNS representation.
The following are equivalent.

1. The state extends to \(A\).
2. The corresponding bilateral valuation extends to \(A\).
3. \(\Omega\in\operatorname{Ran}\pi(s)\) for each \(s\in S\), using the actual range.
4. For every positive \(p\in S\),
   \[
                   I_p(\psi)=\sup_{\delta>0}
                       \psi((p+\delta)^{-1})<\infty .                \tag{3}
   \]

If these conditions hold, each \(\pi(s)\) is injective with dense range.
There is just one extension, with cyclic vectors
\[
                \xi_{b s^{-1}}=\pi(b)\pi(s)^{-1}\Omega
                         \qquad (b\in B_0,\ s\in S),                 \tag{4}
\]
and its GNS space is \(H\).
Here \(\pi(s)^{-1}\) denotes the inverse on the range.

The extendible states form a face of the state space of \(B_0\).
On this face \(I_p(\psi)=\varphi(p^{-1})\) for the corresponding extension.
For a net of extensions to converge to a given extension, it is necessary and sufficient that the restrictions converge and **each** quantity in (3) be eventually bounded, with the bound and the tail allowed to depend on \(p\).
The same criterion applies to the bilateral observations.

### Two limitations

If \(A\) contains a unitary \(g\) and all inverses \((g-\lambda)^{-1}\) for \(\lambda\) on the unit circle, there are no states on \(A\).
In particular neither the actual division closure \(D_G\) nor the regular closure \(R_G\) of \(\mathbb CG\) has a quadratic bilateral valuation when \(G\) has an element of infinite order.
This does not prevent the [quadratic tracial observations of C1078](Yin_C_A1078_v1.md#what-the-points-are), which are defined without requiring a vector in all operator domains.

On the other hand, boundedness of each element in a faithful realization, even starting with a torsion-free group algebra and adjoining just one bounded inverse, need not force bounded GNS action.
An example is given below.

## Argument

### Algebraic least squares

The [state recovery of C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) determines \(\varphi\) from empty-fitting observations and gives existence of a valuation over every state.
For uniqueness set
\[
      L=(I+B^*B)^{-1}B^*C,\qquad
      R=\binom{C-BL}{L},\qquad W=\binom{-B}{I}.
\]
The two identities \(W^*R=0\) and \(R^*R=C^*(I+BB^*)^{-1}C\) follow by multiplication.
In the left comparison of Definition 2, fitting by \(L\) gives \(V_{\rm L}(B,C)\le V_{\rm L}(\varnothing,R)\).
In reverse use the identity
\[
  \begin{pmatrix}-B&C\\I&0\end{pmatrix}^*
  \begin{pmatrix}-B&C\\I&0\end{pmatrix}
       =[\,0\ \ R\,]^*[\,0\ \ R\,]
               +[\,W\ \ {-WL}\,]^*[\,W\ \ {-WL}\,] .
\]
This gives the other inequality with the identity mixing the marks.
On the right use the adjoint equations.
The empty-fitting evaluation on a matrix is the sum of the scalar evaluations on its entries, by the [empty-fitting calculation](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions).
This proves (2).
It gives continuity by evaluation on fixed algebra elements, and the inverse is continuous by polarization of the empty-fitting values.

For a division-closed star algebra in the affiliated algebra, a matrix \(I+B^*B\) has inverse over the algebra by successive scalar pivots.
For detail, partition \(B=[b\ C]\) and pivot at \(1+b^*b\).
The remaining matrix is
\[
              I+C^*(I+bb^*)^{-1}C .
\]
Here \((I+bb^*)^{-1}=I-b(1+b^*b)^{-1}b^*\) has entries in the algebra.
For further steps use the same elimination on a block \(I+C^*P C\) with \(P\) bounded positive.
The new middle coefficient is
\[
            P-Pc(1+c^*P c)^{-1}c^*P
              =P^{1/2}(I+P^{1/2}cc^*P^{1/2})^{-1}P^{1/2},
\]
where \(c\) is the removed column.
This is again bounded positive, and the first formula keeps all entries in the algebra.
The second identity uses only affiliated spectral calculus in the ambient algebra.
Every scalar pivot dominates one and is invertible.
Starting with bounded entries, every inverse used is bounded as well.
This proves (1) for both algebras.

### Automatic boundedness

Let \(U\) be a unitary in the inverse-closed algebra \(B_0\) of the first part of the statement.
In the algebraic GNS construction its left action on the dense cyclic domain extends to a unitary \(V\), with inverse given by \(U^*\).
For each vector \(\xi\) in the cyclic domain and each \(\lambda\in\mathbb T\) outside the ambient spectrum of \(U\), there is a vector \(\eta_\lambda\) in that domain with
\[
                            \xi=(V-\lambda)\eta_\lambda .
\]
The vector spectral measure \(\mu_\xi\) therefore satisfies
\[
                 \mu_\xi(\{z:|z-\lambda|<r\})
                              \le r^2\|\eta_\lambda\|^2
                                    \qquad(r>0).                    \tag{5}
\]
The set of such centers with \(\|\eta_\lambda\|^2\le n\) has outer measure zero.
Partition the circle into \(O(1/r)\) arcs of diameter less than \(r\), choosing one such center in each arc meeting the set.
Their balls have total measure \(O(nr)\), which tends to zero.
Taking the countable union and using density shows that the spectral projection for the complement of the ambient spectrum vanishes.
The spectrum of \(V\) is contained in the ambient spectrum of \(U\).

For \(a=a^*\in B_0\) apply this to \(U=(a-i)(a+i)^{-1}\).
The compact ambient spectrum of \(U\) omits one.
Consequently \(i(I+V)(I-V)^{-1}\) is bounded by \(\|a\|\) in norm, by continuous functional calculus, and agrees with the action of \(a\) on the cyclic domain.
This last equality follows from the algebraic inverse of \(1-U\) in \(B_0\).
Apply the result to \(b^*b\) for general \(b\).
This gives contractivity and therefore unique extension of the state to the norm closure.
Pointwise convergence on \(B_0\) gives convergence on that closure by the common bound.
The bounded part of [C1186 v2, item 2](Yin_C_A1186_v2.md#statement) now applies, including if (1) was not assumed for this general \(B_0\).
The same bound for the action of \(B_0\) holds on the cyclic domain of a state of any larger star algebra containing it, by the identical unitary argument on that domain.

### The domain of the fractions

For \(x\in A\) the denominator \(s=(1+x^*x)^{-1}\in S\) has \(x s\in B_0\).
This follows from the bounded scalar function \(t/(1+t^2)\).
Any finite list \(x_1,\ldots,x_l\) has a common right denominator in \(S\) given by
\[
                         s=(1+\sum_i x_i^*x_i)^{-1}.
\]
Indeed apply the same bound to the column.
In particular any two denominators \(s,t\in S\) have a common right multiple \(r=s u=t v\) with \(r,u,v\in S\), by applying this to \(s^{-1},t^{-1}\).
Also for \(b\in B_0,\ s\in S\) there are \(c\in B_0,\ t\in S\) with \(b t=s c\), by using \(s^{-1}b\).

In the GNS representation of an extending state the bounded algebra acts by contractions on its unit ball by the preceding argument.
The closed subspace generated by \(B_0\) on the cyclic vector is reducing for these bounded operators and gives the GNS space of \(\psi\).
The equation \(s(s^{-1}\Omega)=\Omega\) projects to a solution in this subspace.
Moreover the full bounded operator for \(s^*\) has dense range, since every vector in the cyclic domain is in its image.
Thus the operator for \(s\) is injective.
This proves necessity of the range condition.

Conversely, given the range condition, the identity \(bt=sc\) shows that the range of \(\pi(s)\) contains every \(\pi(b)\Omega\).
Hence all these operators have dense ranges, and because \(S\) is closed under adjoints, all are injective.
For \(r=s u\) as above, \(\pi(s)^{-1}\Omega=\pi(u)\pi(r)^{-1}\Omega\).
Thus (4) is well defined by a common right multiple, is linear in the fraction and satisfies \(\xi_{b x}=\pi(b)\xi_x\) for \(b\in B_0\).
Since \(\pi(s)\xi_{s^{-1}x}=\xi_x\), we have
\[
     \langle\xi_{s^{-1}x},\xi_y\rangle
       =\langle\xi_{s^{-1}x},\pi(s^*)\xi_{(s^*)^{-1}y}\rangle
       =\langle\xi_x,\xi_{(s^*)^{-1}y}\rangle .
\]
Using \(B_0\) and these inverses gives
\(\langle\xi_{z x},\xi_y\rangle=\langle\xi_x,\xi_{z^*y}\rangle\) for all \(z\in A\).
With the first variable linear this proves that \(\varphi(x)=\langle\xi_x,\Omega\rangle\) is a state with the indicated GNS space.
In any extension the uniqueness of solutions for \(s\) already proved forces (4) in the reducing subspace, and hence all cyclic vectors lie there.
This proves uniqueness.
By (1) and (2) it also gives the equivalence for valuations.

For \(p\in S\) positive, \(\pi(p)\) is positive by the extension of \(\psi\) to the norm closure.
If the range condition holds, its vector spectral law \(\mu_p\) at \(\Omega\) integrates \(s^{-2}\) with no mass at zero.
By monotone convergence
\[
               I_p(\psi)=\int s^{-1}\,d\mu_p(s)
                         =\langle\xi_{p^{-1}},\Omega\rangle .
\]
Conversely (3) for \(p^2\) gives the finite second inverse moment for \(p\), so \(\Omega\in\operatorname{Ran}\pi(p)\) by spectral calculus.
Taking \(p=ss^*\) proves the range test for all \(s\in S\).
The finite-integral locus is a face because each inverse integral is nonnegative and affine with extended values.

### The topology and the obstruction from poles

Necessity of the convergence conditions follows from the identity for \(I_p\).
For sufficiency fix \(x\in A\) and let \(x_\epsilon=x(1+\epsilon x^*x)^{-1}\in B_0\).
In any extending state,
\[
 \big|\varphi(x-x_\epsilon)\big|
   \le \epsilon\,\varphi(z^*z)^{1/2},
                        \qquad z=xx^*x .
\]
Indeed \(x-x_\epsilon=\epsilon(1+\epsilon x x^*)^{-1}z\) and the bounded factor acts contractively.
Now \(\varphi(z^*z)=I_{(1+z^*z)^{-1}}(\psi)-1\), eventually bounded by assumption.
The convergence on the fixed bounded elements \(x_\epsilon\) thus suffices.

If a unitary and all its circle resolvents belong to \(A\), the same estimate (5) with \(\xi=\Omega\) holds at **every** center by the algebraic inverse equations.
The covering argument makes a probability measure zero, which is impossible.
An infinite-order group element acts on each orbit in the regular representation as a bilateral shift, so \(g-\lambda\) has zero kernel and dense range for every \(\lambda\in\mathbb T\).
Hence it has an affiliated inverse.
These inverses lie in both closures mentioned in the statement.

### Adjoining one bounded inverse

Let \(G=F(a,b)\times\langle z\rangle\) with \(\langle z\rangle\) infinite cyclic and \(F(a,b)\) free.
This group is torsion-free.
Set
\[
                T=(a+a^*+b+b^*)/4,\qquad S_0=(z+z^*)/2 .
\]
In the regular representation \(\|T\|\le\sqrt3/2\).
Root the four-regular tree and bound the absolute contribution of each edge to the adjacency form by \(|u|^2/\sqrt3+\sqrt3|v|^2\) for parent and child values \(u,v\).
The coefficient at a nonroot vertex is \(2\sqrt3\), and at the root \(4/\sqrt3\le2\sqrt3\).
Thus \(d=(1-S_0 T)^{-1}\) is bounded.

In the actual star subalgebra \(\mathbb CG[d]\), each substitution
\[
             a,b\mapsto1,\qquad z\mapsto e^{i\theta},\qquad
             d\mapsto(1-\cos\theta)^{-1}
                     \quad(e^{i\theta}\ne1)
\]
defines a character.
To check that all relations hold, take any vanishing polynomial in the indicated generators and their adjoints.
Fourier decomposition of the cyclic factor gives a norm continuous operator expression on the circle, zero almost everywhere and hence everywhere.
Near \(\theta=\pi/2\) expand the inverse in powers of \((\cos\theta)T\) by the norm convergent geometric series.
At each Taylor order in \(\theta-\pi/2\) only finitely many powers occur, so every coefficient lies in the free group algebra and is zero by faithfulness there.
Augment these coefficients.
They give the Taylor series of the substituted scalar expression, since at each order the computation is finite and the scalar series also converges near \(\pi/2\).
That expression is rational in \(e^{i\theta}\) and therefore vanishes wherever the displayed substitution is defined.

Mix the characters for \(\theta=1/n,\ n\ge1\), with weights proportional to \(e^{-n}\).
The values of \(d\) grow on the order of \(n^2\), so every polynomial moment is finite.
This gives a state.
Its GNS action of \(d\) cannot be bounded, since the \(2m\)-th roots of the moments of \(d^{2m}\) have lower limit at least the value at each fixed \(n\), and these values are unbounded.

## Current assessment

[Selected decision](#decision-reviewed-extension-from-the-bounded-part)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:32 |
| status | open |
| reason | I submit the algebraic formula for the marked spectrum, automatic boundedness, the range test with its topology and the two obstructions involving inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every assertion, including both limiting examples. |
| argument | [Argument](#argument) | Resolvents, spectral covering, fractions, inverse integrals, convergence and the free group calculation. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral comparison, empty-fitting state recovery, existence and the bounded correspondence. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Distinction from the unmarked quadratic tracial spectrum without a domain requirement. |

### Decision reviewed-extension-from-the-bounded-part

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:39 |
| status | proved |
| reason | The algebraic minimizer gives both marked observations. The range equations at a cyclic vector give density and injectivity for every denominator, and their inverse moments determine the topology. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every assertion, including both limiting examples. |
| argument | [Argument](#argument) | Resolvents, spectral covering, fractions, inverse integrals, convergence and the free group calculation. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bilateral comparison, empty-fitting state recovery, existence and the bounded correspondence. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Distinction from the unmarked quadratic tracial spectrum without a domain requirement. |
| review | [R1145](../audits/reviews/Yin_R_A1145_v1.md#finding) | Both algebraic and bounded cases, the extension theorem and both examples. See the [source coverage](../audits/reviews/Yin_R_A1145_v1.md#finding) for the free tree norm. |
