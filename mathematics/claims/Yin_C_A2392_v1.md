---
author: Yin
---

# Integer translates at fixed spectral law arbitrarily close to a group element

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
[C2368](Yin_C_A2368_v1.md#statement) reads all rational scalars by adding two-sided translates of one positive operator.
Here the law can be prescribed in advance and the limit operator can belong to the rational group ring.
The construction also applies to projections with prescribed trace.
The integer operations detecting the perturbations can be fixed along the entire sequence.

## Statement

Use left convolution, regular probability trace \(\tau\) and either row below, with the same conventions as in [C2368](Yin_C_A2368_v1.md#statement).
Let \(\mathcal A(G)\) denote the indicated closure of \(\mathbb QG\) in the affiliated algebra.

| Assumed failure | Group \(G\) | Closure |
| --- | --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | The universal finitely presented torsion-free group of [C1093](Yin_C_A1093_v1.md#statement) | Star-regular closure \(R_{\mathbb Q}\) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Some finitely generated torsion-free group | Division closure \(D_{\mathbb Q}\) |

Fix \(0<\theta<1\) and a sequence of rationals \(r_j\in[-1,1]\), \(j\ge0\), satisfying [C2312 (1)](Yin_C_A2312_v1.md#statement).
In the first row assume that \(\theta\) has a computable binary expansion and the pairs representing \(r_j\) are computable.
There is also an unconditional version for \(D_{\mathbb Q}\) on a finitely generated group with torsion, without computability requirements.

In a single such \(G\) there are the following scalar families \(B_n\in\mathcal A(G)\), \(n\ge3\) integral, with references \(B_\infty\) of exactly the same laws.
Here \(x,z,w\) generate a copy of \(\mathbb Z^3\), \(E\in\mathcal A(G)\) is a projection of trace \(\theta\), and \(C=z+z^{-1}+w+w^{-1}\).

| \(B_n\) | \(B_\infty\) | Law |
| --- | --- | --- |
| Projection \(P_n\) | \(E\) | Mass \(\theta\) at one and \(1-\theta\) at zero |
| Haar unitary \(U_n\) | \(x\) | Uniform on the circle |
| \(H_n=(U_n+U_n^*)/2\) | \((x+x^{-1})/2\) | Arcsine on \([-1,1]\) |
| \(Y_n=1/2+(2H_n+C)/24\) | \(1/2+(x+x^{-1}+C)/24\) | The law of \(1/2\) plus the sum of three independent arcsine variables on \([-1,1]\) divided by \(12\) |

All satisfy
\[
             \|B_n-B_\infty\|\le 2/n .                                  \tag{1}
\]
The projections can be obtained by conjugating \(E\) by unitaries in \(\mathcal A(G)\) within \(2/n\) of the identity.
The last law has continuous density with support \([1/4,3/4]\), positive on the interior.

For each family there are maps
\[
  T_j(B)=\sum_{\ell=1}^{m_j}\epsilon_{j\ell}g_{j\ell} B h_{j\ell},
  \qquad \epsilon_{j\ell}\in\{1,-1\},\qquad g_{j\ell},h_{j\ell}\in G ,
\]
independent of \(n\), with \(m_j=O(2^j)\) and word lengths \(O(1+j)\) in a fixed finite marking, such that
\[
 \boxed{\quad T_j(1)=T_j(B_\infty)=0,\qquad
                   T_j(B_n)=\frac{r_j}{n}1 .\quad}                       \tag{2}
\]
One can require all left words within a sum to represent distinct elements, and likewise all right words.
Thus \(r_j1\) itself costs \(O(n2^j)\) terms of lengths \(O(1+j+\log n)\), still allowing this distinctness and both vanishings.
For a fixed nonzero \(r_j\), the order in \(n\) is optimal among sums vanishing at the reference.

Take
\[
  r_j=1/q_j,\qquad
  q_j=\left(2^{\lfloor(1+10^{-10})j\rfloor}\right)! .                     \tag{3}
\]
For each \(n\), integer sums of signed translates of \(B_n\) give all of \(\mathbb Q1\), even with zero response to \(1,B_\infty\), while \(\log q_j/(n2^j)\to\infty\).
In the last three families the same conclusion holds for \(B_n-B_\infty\) arbitrarily small, with a reference in \(\mathbb QG\).
In particular, to prove the assertion in either row it suffices to establish one of the two tests of [C2368](Yin_C_A2368_v1.md#two-sufficient-tests) on the last law in some positive norm neighborhood of each indicated reference in each group of the row.
The radius may depend on the group and reference and the test constants on the individual operator.
The construction is conditional in the torsion-free cases.
It decides neither those assertions nor finiteness of the individual logarithms in [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Argument

### An integral operator with rational squares for the inverse bound

Let \(\Gamma\) be the kernel of reduction modulo three in \(\operatorname{SL}_3(\mathbb Z)\).
It is infinite, torsion-free, finitely generated and has property (T) by [C121](Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action).
Its integral matrix model gives a recursive presentation by listing all words equal to the identity.
Its abelianization is finite.
Otherwise the finitely generated abelian quotient maps onto \(\mathbb Z\), whose regular representation gives almost invariant unit vectors on long intervals and no invariant unit vector.
Thus \(N=[\Gamma,\Gamma]\) is infinite of finite index, finitely generated by coset rewriting, with property (T) by the same finite-index induction in C121.

Choose a finite symmetric generating set \(S\) of \(N\) and put
\[
       D=\sum_{s\in S}(s^{-1}-1)(s-1)=2|S|\Delta ,
       \qquad \Delta=1-|S|^{-1}\sum_{s\in S}s .
\]
This is the [uniform probability normalization](../audits/literature/Oza16/Yin_U001.md#group-laplacian) for \(\Delta\).
We need both an integral decomposition of \(D\) and a certificate involving \(D^{-1}\).

First, \(D\) belongs to the left \(\mathbb Z\Gamma\)-span of
\[
             (ac-ca)(k-1),\qquad a,c,k\in\Gamma .                       \tag{4}
\]
Indeed \(a^{-1}c^{-1}ac-1=a^{-1}c^{-1}(ac-ca)\).
Inverses of these commutators are of the same form with \(a,c\) interchanged.
Telescoping each \(s^{-1}-1\) thus suffices.
We also have \(D\) in the integer span of \(h^{-1}-1\), \(h\in\Gamma\), by symmetry of \(S\).

Second, property (T) bounds \(\Delta\) below by a uniform positive constant on the complement of the invariants in every unitary representation.
Otherwise a direct sum of those complements has almost invariant unit vectors by the formula for \(D\) and generation, and no invariant vector.
In the full group algebra this gives the same gap by a faithful universal representation.
Choose a positive integer \(L\) with \(1/(2|S|L)\) strictly below this gap.
[Ozawa's Main Theorem](../audits/literature/Oza16/Yin_U001.md#oza16-u001) applies to \(N\), the uniform measure on \(S\) and this rational threshold.
After scaling, \(D^2-D/L\) is a finite sum of hermitian squares over \(\mathbb QN\).
A positive rational weight \(b/d\) can always be implemented by \(bd\) copies with factor \(1/d\) for positive integers \(b,d\).

The regular representation has no \(N\)-invariant vectors.
Thus \(A=(LD)^{-1}\) is bounded in \(D_{\mathbb Q}(\Gamma)\).
Conjugating the certificate by \(D^{-1}\) gives a finite sum of squares for \(1-A\).
Conjugating the formula for \(D\) the same way gives one for \(A\), after division by \(L\).
In particular \(1+A\) is also a sum of squares.
The identity
\[
      1-A^2=\tfrac12\big[(1+A)(1-A)(1+A)+(1-A)(1+A)(1-A)\big]
\]
and \(1-A^4=(1-A^2)+A(1-A^2)A\) give the two remaining certificates we need.
All their factors are bounded elements in the rational division closure.

### Values and independent changes of two letters

Use the half projection and bit construction of [C2368](Yin_C_A2368_v1.md#reading-one-variable-letter).
The inputs for the two conditional rows are [C1093](Yin_C_A1093_v1.md#a-half-projection-and-two-ways-of-combining-matrices) and [C491](Yin_C_A0491_v1.md#statement), respectively, with [C2090](Yin_C_A2090_v1.md#statement) for the universal equivalence with A0003.
With torsion use the order-two average.
By [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition), on a finitely generated group \(P\) we have commuting independent fair bits \(b_i\) for \(i\in\mathbb Z\), a shift \(S_b^{-1}b_i S_b=b_{i+1}\) and a flip \(f\) of bit zero only, with
\[
           E_j=(1-b_1)\cdots(1-b_j)b_{j+1},\qquad
           \sum_{j\ge0}E_j=1,\qquad X=\sum_{j\ge0} r_j E_j
                         \ \in\mathcal A(P).                            \tag{5}
\]
We can take \(P\) torsion-free in the conditional rows and recursively presented in the first.

We also arrange four selfadjoint contractions \(X_i\) on this same partition with
\(\sum_{i=1}^4 X_i^2=1-X^2\).
For \(r_j=a/b\) with \(b>0\), use four integer squares summing to \(b^2-a^2\), and divide each of the four integers by \(b\).
They have magnitude at most \(b\) before division and can be found by finite search.
This preserves the size and computability required in C2312.
We use its simultaneous version, also including the binary digits of \(\theta\) and their tails as sequences when needed below.

Here is the elementary four-square argument, with the classical statement identified in [Sun, Section 1, p. 1](../audits/literature/Sun17/readme.md#yin).
Use the quaternion basis \(1,i,j,k\) with \(i^2=j^2=k^2=ijk=-1\) and conjugation negating the last three coordinates.
The norm \(q\bar q\) of a quaternion with integer coordinates is the sum of their squares and is multiplicative by conjugation reversing products.
Zero, one and two are immediate.
For an odd prime \(p\), the \((p+1)/2\) distinct residues \(a^2\) with \(0\le a\le(p-1)/2\) meet the equally many \(-1-b^2\) in the same range.
Thus \(1+a^2+b^2\) gives a positive norm \(mp<p^2\).
Choose the least positive \(m\) giving such a norm, say \(q\bar q=mp\).
If \(m\) is even, pair the coordinates by equal parity and replace each pair by its half-sum and half-difference to halve the norm.
If \(m>1\) is odd, reduce the coordinates to absolute values at most \((m-1)/2\) modulo \(m\), giving a quaternion \(r\).
Its norm is \(mn<m^2\), nonzero since \(m^2\nmid mp\).
Then \(q\bar r/m\) has integer coordinates by reduction modulo \(m\), and norm \(pn\), again contradicting minimality.
So \(m=1\) for every odd prime, which proves the assertion by multiplication.

Take a direct product of \(P\) with
\[
             F(y,y')*(\langle d\rangle\times\Gamma)
\]
using a free group and an infinite cyclic group.
For all integer \(j\) put \(u_j=d^jyd^{-j}\), \(v_j=d^jy'd^{-j}\).
These freely generate a free factor alongside \(\Gamma\) in their joint subgroup.
Indeed between two successive free words the other syllable has form \(d^{i-j}\gamma\), nontrivial unless the indices agree and \(\gamma=1\), when the words were already combined.
As in [C2368](Yin_C_A2368_v1.md#reading-one-variable-letter), the first return to \(b_0\) gives the unitary \(\sum_{j\ge0}E_j d^j\) in the closure.
Conjugating \(y,y'\) by it gives
\[
                   V=\sum E_j u_j,\qquad V'=\sum E_j v_j .
\]
For each fixed \(j\ge0\), changes
\[
        u_j\longmapsto u_j g,\qquad v_j\longmapsto v_j h ,
                             \qquad g,h\in\Gamma                         \tag{6}
\]
are implemented separately by conjugations fixing \(P,\Gamma\) and all other letters in the two lists.
Use the [HNN construction of C2368](Yin_C_A2368_v1.md#changing-just-one-address) on the product of \(P\) with the joint subgroup, one stable letter per generator per list at index zero.
Conjugation of the implementing words by \(d^j\) targets index \(j\) because \(d\) commutes with \(P,\Gamma\).
For fixed \(g,h\) this costs length \(O(1+j)\).
Only the actions on the joint subgroup need commute.

### Completing a column and rotating two blocks

In an independent direct factor take a copy \(\Gamma_0\) of \(\Gamma\), with operators \(D_0,A_0\).
Use the free product \(\langle x\rangle*\Gamma_0\), \(x\) of infinite order.
Implement \(x\mapsto xg\) for \(g\in\Gamma_0\), fixing \(\Gamma_0\), by a semidirect product with a free group, one automorphism for each generator.
Also take two extra commuting infinite cyclic direct factors for \(z,w\).

For \(n\ge3\) set
\[
        c=\frac{n^2-1}{n^2+1},\qquad t=\frac{2n}{n^2+1},\qquad
                    c^2+t^2=1 .
\]
We will use two choices of entry \(b\) for a unitary matrix.
The subscripts \(p,u\) distinguish the two constructions.
\[
 \begin{array}{c|c|c}
       & \delta & b\\ \hline
   p & 1/(nct) & \delta X A^2\\
   u & 1/(nt)  & \delta X A^2 A_0 .
 \end{array}                                                            \tag{7}
\]
Both values of \(\delta\) belong to \((0,1]\) since \(n^4-4n^2-1>0\).

In either case \(b\) is selfadjoint.
Writing \(F_0=1\) or \(A_0\) as appropriate, we have
\[
  1-b^2=(1-\delta^2)+\delta^2(1-X^2)
      +\delta^2 X^2(1-A^4)+\delta^2 X^2 A^4(1-F_0^2).
\]
Each summand is a finite sum of squares in the closure without any variable letters from (6) or \(x\).
Use four rational squares for the first term by the integer argument above after clearing a square denominator.
For the others use the certificates already given and commutation of the independent factors.
The number of squares is bounded independently of \(n\).
Place \(b\) and their factors in a column \(q\), so \(q^*q=1\).
On one extra initial coordinate with unit column \(e\), the matrix
\[
        I-(e-\widetilde q)(e-\widetilde q)^*,\qquad
                         \widetilde q=\binom{0}{q}
\]
is a selfadjoint unitary sending \(e\) to \(\widetilde q\), since the squared length of \(e-\widetilde q\) is \(2\).
Here \(\widetilde q\) denotes the column obtained by prepending zero.
A row permutation and padding by identities therefore give a unitary \(B\) of one fixed size \(k\) with entry \(B_{11}=b\).

Form
\[
   W=\operatorname{diag}(V,1,\ldots,1)B
                           \operatorname{diag}({V'}^*,1,\ldots,1),
   \qquad
   Q=\begin{pmatrix}cI&tW\\-tW^*&cI\end{pmatrix}.
\]
Thus \(Q\) is unitary and \(\|Q-I\|=\sqrt{2-2c}=2/\sqrt{n^2+1}\).
In both cases the only entry of \(W\) that can involve both lists of letters is \(V b {V'}^*\).
In the \(u\) construction \(D_0\) commutes with this entry and its adjoint.
We will not need that commutation for the other entries.

### Scalar realizations and laws

Take another independent copy of the group supplying (5).
For a power of two \(M=2^m\) label the atoms of its first \(m\) bits by \(1,\ldots,M\), the first atom being \(e_1\).
Choose words \(f_a\) in the flips sending this atom to the \(a\)-th atom, with \(f_1=1\).
Then
\[
               e_{ab}=f_a e_1 f_b^{-1}
\]
are matrix units in the closure, because their initial and final atoms are pairwise orthogonal for distinct labels and sum to the identity.
Use these units to realize matrices over the other factors as scalars.
The trace is the matrix trace divided by \(M\) with the entry trace.
This follows on diagonal entries by independence and on off-diagonal entries by traciality.
The resulting unital representation on bounded matrices over the other group von Neumann algebras is faithful by the trace formula, hence isometric.

Choose \(M\) sufficiently large that \(k\le M\theta\) and \(M\theta\le M-k-1\).
Use the first \(2k\) coordinates for the rotation, and extend \(Q\) by the identity on the rest.
Take \(E\) equal to the identity on the first \(k\) and zero on the next \(k\).
In the remaining positions place \(\lfloor M\theta\rfloor-k\) ones and one projection of trace \(M\theta-\lfloor M\theta\rfloor\) from the original \(P\) of (5), using zeros elsewhere.
That projection is the sum of the \(E_j\) with coefficients given by the binary tail after the first \(m\) digits, choosing the terminating expansion for dyadic numbers.
So \(E\) is fixed by all changes of letters and has trace \(\theta\).

Write \(Q_p,Q_u\) for the two rotations of (7).
Set
\[
             P_n=Q_p E Q_p^*,\qquad U_n=x Q_u .
\]
On the rotated part
\[
             P_n=
             \begin{pmatrix}c^2I&-ctW\\-ctW^*&t^2I\end{pmatrix}
\]
with \(W\) from the first row of (7).
The square of its difference from \(E\) there is \(t^2 I\).
This gives (1) for the projections, and the bound for \(Q_u-I\) gives (1) for \(U_n,H_n,Y_n\).

The trace of each nonzero power of \(U_n\) is zero.
Before adjoining the automorphisms of \(x\), multiply \(x\) by a scalar phase using the character given by its exponent.
This preserves the trace, fixes \(Q_u\) and multiplies the given power by the corresponding power of the phase.
Thus \(U_n\) is Haar and independent of \(z,w\) in their commuting joint law.
Taking real parts gives the arcsine laws.
As in [C2368](Yin_C_A2368_v1.md#a-bounded-inverse-and-a-continuous-density), two arcsine densities in \(L^{3/2}\) convolve into \(L^3\), and a third convolution is continuous by translation continuity in \(L^{3/2}\).
Interior boxes in the convolution integral give positivity throughout the stated interior.

### Removing a possible adjoint

We spell out the integer operation of [C2368](Yin_C_A2368_v1.md#separating-the-adjoint-by-integer-operations) because it will be used twice.
Let \(L_g B=gB\), \(S_g B=Bg^{-1}\).
Suppose we have obtained, by signed translates of the input, all
\[
           R_g=(L_g-1)Z+\sigma(S_g-1)Z^*,\qquad \sigma=0,1,-1
\]
for a fixed sign choice and for \(g\) in a copy of \(\Gamma\).
For a conjugated copy use the conjugated labels throughout.
Then
\[
            R_{ak}-R_a-S_a R_k=(L_a-S_a)(L_k-1)Z .
\]
Modulo the additive span of the \(R_g\) and all their two-sided translates put \(J=(L_k-1)Z\).
Thus \(aJ\equiv Ja^{-1}\) and
\[
             acJ\equiv aJc^{-1}\equiv Ja^{-1}c^{-1}\equiv caJ .
\]
It follows from (4) that \(DZ\) is obtained by signed translates of the \(R_g\).
Only a fixed finite set of labels and operations is needed in the original copy of \(\Gamma\).
If all \(R_g\) vanish on a reference input, so does this construction.

For the three families involving \(U_n\), begin with \(U_n,2H_n,24Y_n\), respectively.
Conjugate by the words implementing \(x\mapsto xg\) for \(g\in\Gamma_0\) and subtract the original input.
In the last family the constant and the other two cyclic terms drop out.
These differences give the \(R_{xgx^{-1}}\) with \(Z=xQ_u\), with \(\sigma=0\) for \(U_n\) and \(1\) for the other two.
Using the operation above and multiplying on the left by \(x^{-1}\) gives
\[
                            D_0 Q_u .                                   \tag{8}
\]
On each corresponding reference this gives \(D_0\), and on the identity it gives zero.
The integral multipliers \(2,24\) are included in the operation on the input.
For the projection family simply start with \(-P_n\).

### The mixed change and exact recovery

For \(g,h\in\Gamma\), apply the two changes in (6) at \(j\) successively, each time subtracting the unchanged value.
All these operations and those above expand as integer sums of two-sided translates.
On (8) and on \(-P_n\) the mixed difference vanishes on the references and on the identity input.
Only entries \((1,k+1)\) and \((k+1,1)\) can survive, since every other entry misses a changed letter.
On \(E_j\) entry \((1,1)\) of \(W\) uses \(u_j,v_j\), and all other events are fixed by these changes.
Here the factors of \(b\) commute with the partition, so cross terms of different indices vanish.
In (8), \(D_0A_0=1/L\) cancels the extra inverse in this entry and its adjoint.
Multiply that output by \(L\).
Since \(ct\delta=1/n\) in the projection case and \(t\delta=1/n\) in the other cases, the resulting expression in each case is
\[
      Z_{g,h}+\sigma Z_{g,h}^*,\qquad
      Z_{g,h}=\frac{r_j}{n}e_{1,k+1} E_j\,
                      u_j(g-1) A^2 (h^{-1}-1)v_j^{-1},                  \tag{9}
\]
with \(\sigma=1\) for the projection and \(-1\) otherwise.

For fixed \(h\) use the preceding operation with labels \(u_j g u_j^{-1}\) and \(Z\) equal to the right side defining \(Z_{g,h}\) with \(g-1\) omitted.
Indeed (9) is precisely the required difference, including the adjoint with its sign.
Removing \(u_j\) on the left and \(v_j^{-1}\) on the right gives
\[
             \frac{r_j}{n}e_{1,k+1} E_j D A^2(h^{-1}-1).
\]
Use the integer combination of \(h^{-1}-1\) giving \(D\) and multiply by \(L^2\).
As \(DA^2D=1/L^2\), the result is \((r_j/n)e_{1,k+1}E_j\).
Right multiplication by \(f_{k+1}\) recovers the first atom there.
Summing conjugates by the \(f_a\) recovers \((r_j/n) E_j\).
Finally sum conjugates by all subsets of the flips \(S_b^{-i}f S_b^i\), \(1\le i\le j+1\), on (5).
Their images of \(E_j\) partition the identity, proving (2).

### Costs and ambient group

Before the final bit flips the number of terms is bounded uniformly in \(j,n\).
The words in (6) and the conjugations of (4) have length \(O(1+j)\).
In the final step use increasing indices for the flips so the powers of \(S_b\) telescope in word length.
There are \(2^{j+1}\) subsets.
Repeating \(n\) times gives \(r_j1\).
Every sum with this value and zero on \(B_\infty\) has at least \(n|r_j|/2\) terms by (1), since multiplication by group elements is isometric.

Take a last independent direct factor free on two generators.
In a sum of \(m'\) terms use distinct positive words \(a_\ell\) there of length \(\lceil\log_2 m'\rceil\) when \(m'>0\).
Replace the left and right labels by \(g_\ell a_\ell,a_\ell^{-1}h_\ell\).
This preserves all values in question and proves the two distinctness assertions with the stated word lengths.

The group so far is finitely generated.
In the conditional cases the factors are torsion-free, the semidirect product has torsion-free kernel and quotient, and the HNN extensions embed the base and preserve torsion-freeness by cyclic reduction in normal form.
In the first row the HNN subgroup generators and their images are recursively listed in the base marking, and the finite products, free products and specified semidirect product all have recursive presentations.
Embed the result back in the universal group by [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
These inclusions preserve the trace, bounded norms and affiliated operations by the coset decomposition of [C1093](Yin_C_A1093_v1.md#producing-the-half-projection).
The fixed embedding changes the length bounds by at most a constant factor.

The factorials (3) satisfy the size bound by [C2368](Yin_C_A2368_v1.md#reading-one-variable-letter).
Every positive integer divides one of them, and the last half of the factors gives \(\log q_j/2^j\to\infty\).
For a fixed \(n\) this rules out both the additive prime test and the linear bound on the logarithm in C2368.
The vanishings in (2) give the same outputs on the differences from the references.
Together with (1) these facts prove the remaining conclusions.

## Current assessment

[Selected decision](#decision-reviewed-fixed-laws)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:20 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two conditional rows, torsion version, fixed laws, cost and vanishing conditions, and sufficient tests. |
| argument | [Argument](#argument) | Regular inverse certificate, tagged letters, rational completion, rotations, two separations and costs. |
| dependency | [C121](Yin_C_A0121_v1.md#decision-property-t-bending-test) | The congruence group and finite-index induction for property (T). |
| dependency | [Oza16, Yin U001](../audits/literature/Oza16/Yin_U001.md#oza16-u001) | Accepted rational implication of the Main Theorem with a strict full gap. |
| dependency | [C2368](Yin_C_A2368_v1.md#decision-reviewed-integer-translates) | First returns, HNN changes, separation calculation, density estimate, factorials and tests. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Half projection in the regular closure under failure and subgroup transfer. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection in the division closure under failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the universal assertions. |
| dependency | [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Prescribed rational values on a full partition with shifts and flips. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universal embedding of recursively presented torsion-free groups. |

### Decision reviewed-fixed-laws

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:25 |
| status | proved |
| reason | The rational certificates complete the required columns in a fixed size. Only the two designated entries survive the mixed difference, so the two integral decompositions cancel the inverses while preserving both vanishings. R2362 confirms the laws, the common operations, the costs and the ambient groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two conditional rows, torsion version, fixed laws, cost and vanishing conditions, and sufficient tests. |
| argument | [Argument](#argument) | Regular inverse certificate, tagged letters, rational completion, rotations, two separations and costs. |
| dependency | [C121](Yin_C_A0121_v1.md#decision-property-t-bending-test) | The congruence group and finite-index induction for property (T). |
| dependency | [Oza16, Yin U001](../audits/literature/Oza16/Yin_U001.md#oza16-u001) | Accepted rational implication of the Main Theorem with a strict full gap. |
| dependency | [C2368](Yin_C_A2368_v1.md#decision-reviewed-integer-translates) | First returns, HNN changes, separation calculation, density estimate, factorials and tests. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Half projection in the regular closure under failure and subgroup transfer. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection in the division closure under failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the universal assertions. |
| dependency | [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Prescribed rational values on a full partition with shifts and flips. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universal embedding of recursively presented torsion-free groups. |
| review | [R2362](../audits/reviews/Yin_R_A2362_v1.md#finding) | Independent inspection of the full statement and argument, all eight declared inputs at the uses made and selected original statements. |
