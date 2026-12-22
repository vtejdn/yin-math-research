---
author: Yin
---
# Every integrable regularly varying tail of index minus one on solvable groups

Let \(B\) be an injective positive operator in a finite tracial von Neumann algebra.
If its logarithmic integral is finite, then its spectral mass below \(e^{-t}\) is integrable in \(t>0\).
For regularly varying tails of index \(-1\), this necessary condition suffices even for an integral group ring element on a finitely generated solvable group.
For instance one can prescribe
\[
           \frac{1}{t\log t\,(\log\log t)^2}
\]
up to asymptotic equivalence.
For this function \(f\) the masses \(b_j:=e^j f(e^j)=1/(j(\log j)^2)\) for large \(j\) have \(\sum_j b_j\log(1/b_j)=\infty\).

This is a project deduction by a delegated researcher for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
In [C1236](Yin_C_A1236_v1.md#decision-reviewed-tail-criterion) an interval supplies a binary string selecting two periods.
Its geometric length restricts which sequences of masses can occur.
Here an independent sequence of bits specifies how many digits of a binary counter to use.
On each increment we inspect only as many of these bits as the carry passes.
A second change is to put a growing weight product along the interval itself.
This lets its entire length contribute to the negative logarithm.

## Statement

There are a fixed integral group ring word \(x\) on finitely many letters and an integer \(d\ge0\) with the following property.
Let \(f:[1,\infty)\rightarrow(0,\infty)\) be eventually nonincreasing with
\[
          \lim_{t\rightarrow\infty}\frac{f(ut)}{f(t)}=u^{-1}
                  \quad(u>0),\qquad \int_{t_0}^\infty f(t)\,dt<\infty
                                                               \tag{1}
\]
for some \(t_0\ge1\).
There is a finitely generated solvable marked group \(G\) of derived length at most six such that the evaluation of \(B:=x^*x\) acts injectively by left convolution on \(\ell^2(G)\) and, for the group trace \(\tau\),
\[
            F_B(t):=\tau\mathbf1_{(0,e^{-t})}(B)\sim f(t),
            \qquad \tau\log B=d\log 2 .                            \tag{2}
\]
All finite subgroups lie in one normal elementary abelian \(2\)-subgroup.
One can realize any countable list of such functions in the same group by varying the marking.
An integral word means an element of the integral group ring of a free group, with the letters evaluated at actual group elements.
No computability is assumed.

Conversely, (2) with finite logarithmic integral forces the integrability in (1), by integration of \(F_B\) on \(t>0\).
The result uses torsion and leaves the torsion-free question of A0006 open.

## Argument

### Reading a prefix during addition

Let \(\mathcal C_r\) be a collection of finite nonempty binary words, for each list index \(r\ge1\).
Assume no word is a prefix of another in the same collection and that an infinite sequence of independent fair bits begins with a word in \(\mathcal C_r\) almost surely.
Fix \(r\) until we discuss the marking.
Write
\[
                w_k:=2^{-k}\#\{\eta\in\mathcal C_r:|\eta|=k\}
                     \quad(k\ge1).
\]
We will construct a shift on finite intervals such that a proportion \(w_k\) of its sites lie in intervals of length \(\ell=2^k\).

Use the bit flips of [C1231](Yin_C_A1231_v1.md#data-cells-and-a-reversible-step) with just two rows of bits.
Explicitly take commuting independent involutions \(z,x_i,y_i\), \(i\in\mathbb Z\), with just one \(z\).
An independent direct sum of infinite cyclic groups on \(u_i\) acts by \(u_i x_i u_i^{-1}=zx_i\), fixing the other generators of the involution group.
Extend this semidirect product by an infinite cyclic shift \(S\) subtracting one from every index and fixing \(z\).
Call the group \(J\).
On the projection \((1-z)/2\), conjugation by \(u_i\) flips bit \(i\) of the row \(x\).
The row \(y\) holds the independent sequence used for the prefix.
Indeed the projections
\[
    \pi_{i,b}:=(1+(-1)^b x_i)/2,\qquad
    \sigma_{i,b}:=(1+(-1)^b y_i)/2\qquad(b=0,1)
\]
have the joint law of independent fair bits across distinct sites and rows, by expansion at the identity.
An application of \(S\) moves the observation point one place to the right.

We use a separate direct factor for the test of a prefix.
Take the [index group of C1235](Yin_C_A1235_v1.md#specifying-one-period-for-each-string)
\[
 \begin{split}
        P&:=(\mathbb Z[1/2]\rtimes\mathbb Z)\times\mathbb Z,\\
        (a,n,r)(b,m,s)&:=(a+2^n b,n+m,r+s),\\
        g_b&:=(b,1,0)\quad (b=0,1),\qquad h:=(0,0,1).
 \end{split}
\]
For a string \(\eta=\eta_1\cdots\eta_j\) put \(g(\eta):=g_{\eta_j}\cdots g_{\eta_1}\), using the identity for the empty string.
Its first coordinate is the binary number with digits \(\eta_1,\ldots,\eta_j\) in that order, and the second is \(j\).
Define \(\mathcal D\subseteq P\) to consist of \(h^r g(\eta)\) for all \(r\ge1\) and strings \(\eta\) beginning with a member of \(\mathcal C_r\).

Use the commutator construction of [C1228](Yin_C_A1228_v1.md#one-group-for-the-tests) with a single central involution \(z'\).
On two finitely supported integer arrays \(A,B\) indexed by \(P\) and \(c\in\mathbb Z/2\mathbb Z\), add coordinates in the product and add to the last coordinate the bilinear term
\[
                     \sum_{i^{-1}j\in\mathcal D} A_i\widetilde B_j
                                \pmod 2
\]
where the tilde denotes the right factor.
Bilinearity gives associativity, and simultaneous left translation preserves this law.
Extend by that action of \(P\), obtaining a group \(J'\).
For the array generators \(a_i,b_j\) and the generator \(z'\) of the last coordinate one has
\[
      [a_i,b_j]=
      \begin{cases}
           z' & i^{-1}j\in\mathcal D,\\
           1  & i^{-1}j\notin\mathcal D ,
      \end{cases}
      \qquad [a,b]:=aba^{-1}b^{-1}.
\]
Thus on \((1-z')/2\) a commutator can read the predicate exactly.

Put
\[
     \rho:=(1-z)(1-z')/4,\qquad e:=\rho\pi_{-1,1},
         \qquad \kappa:=\tau(e)=1/8.
\]
At the observation point use a one immediately to the left as an anchor.
In the affiliated algebra of \(\mathcal N(J\times J')\) define
\[
 \begin{split}
        T&:=\rho S u_0\pi_{0,1},\qquad R:=\rho\pi_{0,0}S^{-1},\\
        T_g&:=T(\sigma_{0,0}g_0+\sigma_{0,1}g_1),\\
        \mathcal U(A)&:=e(1-R)^{-1}u_0\pi_{0,0}(1-A)^{-1}e
                                      \qquad(A=T,T_g).
 \end{split}                                                    \tag{3}
\]
Inverses throughout the construction use the full identity \(1\).
Their eventual elimination is justified below.

On \(\rho\), \(T\) moves right over a one after changing it to zero.
Its chains start where the preceding bit is one and end where the current bit is zero.
Indeed the backward step is possible exactly when the preceding bit is zero and changes that bit back to one.
The lengths in both directions are finite almost surely by the fair bit law.
The same chains work for \(T_g\), with an extra unitary determined by the current \(y\)-bit at each step.
The operator \(R\) moves left provided the destination bit is zero, without changing any bit.
Its chains start at a current one and run left over the preceding string of zeros.
All three operators vanish off \(\rho\).
For each chain length the powers of the step on the start projection give partial isometries to disjoint positions covering the chains, just as in [C1231](Yin_C_A1231_v1.md#trace-on-an-interval).
They give matrix units after multiplication by one another's adjoints.
This identifies each operator with a direct sum of finite shifts, including the case with unitary labels, and gives the inverses in (3) by finite sums on the chains.

On \(e\) let \(j\) be the number of initial ones at sites \(0,1,\ldots\) before the first zero.
Only power \(j\) of \(A\) in (3) survives \(\pi_{0,0}\).
Now \(u_0\) flips this first zero to one.
The \(j\) sites just passed are zeros, with the anchor one behind them.
Only the term \(R^j\) returns to \(e\), since any earlier stop has preceding bit zero and the anchor blocks a further step.
The output has \(j\) initial zeros followed by a one, and all other bits in the original coordinates are unchanged.
Thus \(U:=\mathcal U(T)\) is a unitary in \(e\), adding one to the binary sequence with least significant digit at zero.
Indeed the input pieces over \(j\) partition \(e\), and their images also partition it, by the first one in the output.
For \(\mathcal U(T_g)\) the additional label is \(g(\eta)\) with \(\eta\) the first \(j\) bits of the \(y\)-row starting at zero.
Consequently \(H:=U^*\mathcal U(T_g)\) acts diagonally by that label on each such piece.
These calculations also justify the products with unbounded inverses directly by restriction to the input pieces of fixed \(j,\eta\), where the indicated finite sums apply.

Write \(o\) for the identity of \(P\).
In the corner \(e\), compressing the displayed group elements of \(J'\) by \(e\), put
\[
             p:=\tfrac12\big(e-[a_o,h^r H b_o H^* h^{-r}]\big).
                                                               \tag{4}
\]
Here and in subsequent corner commutators we use adjoints for the inverses of corner unitaries.
Conjugation moves \(b_o\) to \(b_{h^r g(\eta)}\) on each piece.
By the definition of \(\mathcal D\), \(p\) is the projection onto \(j\ge k\), where \(k\) is the length of the unique codeword at the beginning of the \(y\)-row.
Although \(k\) may have infinite mean, (3) reads only the prefix passed by the carry.
The \(y\)-row and hence \(k\) are invariant under \(U\).
For fixed \(k\), (4) cuts precisely at the all-ones value of the first \(k\) digits.

### Choosing the periods and joining intervals

Use another direct factor \(C_2\wr\mathbb Z\) with shift \(S_\xi\) and bit projections \(\xi_0,\xi_1\) at its origin.
All wreath products here are restricted.
Set
\[
           V:=U S_\xi,\qquad L:=V(e-p),\qquad \alpha:=V p V^* .
\]
On \(e\) the start \(\alpha\) corresponds to the first \(k\) digits all zero.
The step \(L\) runs from that value to the last value \(p\) and vanishes there.
Thus the intervals have length \(\ell:=2^k\).
The trace of starts of length \(\ell\) is \(\kappa w_k/\ell\), by independence of the two rows.
Further partition those starts by the successive bits of the \(S_\xi\)-factor at positions \(1,\ldots,\ell-1\).
Each string \(\omega\) of this length gives a start projection \(\alpha_{k,\omega}\) of trace
\[
                 \tau(\alpha_{k,\omega})
                        =\kappa\,w_k\,2^{1-\ell}/\ell .             \tag{5}
\]
Indeed \(V^{*i}\xi_b V^i\) on \(e\) is the corresponding translated bit projection.
For each start projection the operators \(V^i\alpha_{k,\omega}V^{*j}\), \(0\le i,j<\ell\), are matrix units when the start is nonzero.
The diagonal projections are disjoint over all positions and starts and sum to \(e\), by the binary counter and the almost sure prefix condition.
These units represent \(L\) as the ordinary forward shift killed at the last site and the indicated bits as the prescribed diagonal entries at positions \(1,\ldots,\ell-1\).
Consequently spectral counts for expressions using these data and a separate group factor are obtained by summing the interval counts with weight (5), using **summed** trace on the interval.
This follows first on matrix units by the product trace and then by normality.
In particular the total trace for the length equals \(\kappa w_k\).

For every \(r,\omega\) assign two positive finite periods \(m_i(r,\omega)\), \(i=1,2\).
Use as the separate group factor
\[
                        K:=(L_1\times L_2)\wr\mathbb Z
\]
from [C1235 (5)–(7)](Yin_C_A1235_v1.md#specifying-one-period-for-each-string), with these assignments.
We recall precisely the properties used.
At site zero of \(K\) there is a diagonal copy of \(P\) in the two acting groups, with elements denoted here by \(\widetilde g_b,\widetilde h\).
Given the group label \(\widetilde h^r\widetilde g(\omega)\), the two commutators (6) of C1235 in coordinate \(i\) produce translating elements \(V_i,C_i\).
Together with the fixed lamps \(E_i=(C_2)^i\) at the base coset they give the marked group \(K_i(m_i)\) of [C1234](Yin_C_A1234_v1.md#statement).
In particular \(C_i=V_i^{m_i}\) and \(V_i\) translates the lamps around a cycle of length \(m_i\).
Different coordinates are independent for the trace, and the shift \(w\) of \(K\) gives independent copies at different outer sites.
These are the subgroup and trace conclusions of C1235, applied separately for each fixed label.

To supply that label on \(\alpha\), use the [first transfer of C1228](Yin_C_A1228_v1.md#the-three-transfers),
\[
 \begin{split}
      E&:=\alpha(1-L^*)^{-1}p,\\
      H_{\rm per}&:=\widetilde h^r E
             \big(1-(\xi_0\widetilde g_0+\xi_1\widetilde g_1)L\big)^{-1}
                  \alpha .
 \end{split}                                                    \tag{6}
\]
Here \(E\) carries the last site to the first.
Only power \(\ell-1\) of the forward shift reaches the last site from the first.
It uses the bits at its destinations, so \(H_{\rm per}\) is the desired label on \(\alpha_{k,\omega}\).
It is a unitary in \(\alpha\), with inverse there given by its adjoint.
In the formulas for \(V_i,C_i\) compress the fixed elements to \(\alpha\) and use \(H_{\rm per},H_{\rm per}^*\) for the label and its inverse.
Those fixed elements belong to \(K\) and commute with \(\alpha\).

Let \(P_i\) be the average of \(E_i\) at the base coset multiplied by \(\alpha\).
Use [C1234 (5)–(7)](Yin_C_A1234_v1.md#group-and-projection-calculations) to form
\[
 \begin{split}
       D_i&:=1-(\alpha-P_i)V_i,\\
       W_i&:=\alpha-2P_i+C_i^*P_i V_i D_i^{-1}P_i,
                \qquad Q:=W_1^* W_1+W_2^* W_2,\\
       M&:=2^{20},\qquad Y:=1-M L-M Q w E .
 \end{split}                                                    \tag{7}
\]
Each \(D_i\) is the identity off \(\alpha\) and is an affiliated unit by C1234 on every start piece.
There the restriction of \(Q\) has the law of \(H_1+H_2\) in the notation of C1234, with values in \([0,8]\).
In particular \(Y\) is bounded and equals the identity off \(e\).
On one interval the subdiagonal of \(Y\) consists of \(-M\), the diagonal is one and the entry from last to first is \(-M Q w\), using the selected \(Q\) at the start.
This last entry joins copies of the interval along the outer shift.

### Small singular values of the joined intervals

Fix one length and string for the moment.
Suppress the indices on the periods, and let \(\delta\) be the probability that the selected \(Q\) vanishes in its spectral law.
For \(r_i:=2^{-i}\) we have
\[
         \delta=\prod_{i=1}^2 r_i(1-r_i)^{m_i-1}\in(0,1/8] .
\]
Let \(Z\) have the law of the logarithm of \(M Q\) conditional on positivity, with mean \(\mu\).
By [C1234 (9)–(10)](Yin_C_A1234_v1.md#the-loss-on-an-interval), \(Z\) has uniformly bounded exponential moments of sufficiently small order in absolute value, \(\mathbb E e^{-Z/4}\le1/2\), and \(\mu\) is bounded above and bounded away from zero.
Use
\[
      \gamma_\ell:=(\ell-1)\log M,\qquad
      \mu_{\ell,\omega}:=\gamma_\ell+\mu,\qquad
      a_{k,\omega}:=\frac{-\log(1-\delta)}{2\mu_{\ell,\omega}} .
                                                               \tag{8}
\]

The spectral law of the modulus of this interval matrix, with trace divided by \(\ell\), equals the mean law per site of a scalar bidiagonal operator on the line.
Its diagonal is one and its subdiagonal entries are the negatives of the following positive or zero weights.
In each successive group of \(\ell\) sites use \(\ell-1\) copies of \(M\) followed by an independent sample from the law of \(M Q\).
To verify this, take the trace of a polynomial in the squared modulus.
A diagonal path must return to the same position in the interval.
A nonzero net outer displacement has trace zero, and for zero displacement the translated copies of \(Q\) at distinct outer sites commute and have product trace.
Thus the path gives exactly the scalar expectation, averaged over the \(\ell\) initial positions.
Polynomial approximation on the common bounded spectral range proves the assertion, as in [C1234](Yin_C_A1234_v1.md#the-loss-on-an-interval).

Zeros split this line into finite intervals almost surely.
For \(n\ge0\) successive nonzero random edges the dimension is \(N=(n+1)\ell\).
Use weight \(\delta^2(1-\delta)^n/\ell\) times the expected summed trace on that interval, since each possible initial position has the two bounding zeros and these \(n\) nonzeros with the stated probability before division by \(\ell\).
The weights times \(N\) sum to one.
The matrices are unit triangular with uniformly bounded norm, so they are injective with zero sum of logarithms of singular values and sum of positive logarithms bounded by \(C N\).
This gives injectivity and zero logarithmic determinant on each piece and then for \(Y\) by (5).
Here and below positive constants \(c,C\) can change between estimates and are independent of the periods and lengths.

Denote by \(F_{k,\omega}(s)\) the singular count of the selected interval matrix below \(e^{-s}\) with trace divided by \(\ell\).
We claim that for all large \(s\)
\[
 \begin{split}
   (1-\delta)\frac{\delta}{\ell}
         e^{-2a_{k,\omega}(s+C s^{2/3})}-C e^{-c s^{1/3}}
      &\le F_{k,\omega}(s)\\
      &\le \frac{1}{1-\delta}\frac{\delta}{\ell}
         e^{-2a_{k,\omega}(s-C s^{2/3})}+C e^{-c s^{1/3}} .
 \end{split}                                                    \tag{9}
\]
This estimate must hold even for \(\ell\) much larger than \(s\).

Indeed let \(S_0:=0\) and let \(S_j\) be the sum of the first \(j\) edge logarithms in the interval of dimension \(N\).
The inverse entries are \(e^{S_i-S_j}\mathbf1_{\{i\ge j\}}\) for \(0\le i,j<N\).
The logarithm of its norm is between the largest forward increment and that increment plus \(\log N\).
All singular values besides the largest contribute in expectation at most \(C N e^{-s/4}\) to the inverse count above \(e^s\).
To see this, complete the entries to the rank-one matrix \(e^{S_i-S_j}\).
For the strict upper triangle the sum of the quarter powers of its singular values is at most \(\sum_{i<j}e^{(S_i-S_j)/4}\), by concavity on the diagonal of its squared modulus and subadditivity of the one-eighth power.
This sum has expectation at most \(N\), since both deterministic and random edges have negative quarter moment at most \(1/2\) and the samples are independent.
A rank-one change increases the count by at most one.

The endpoint mean is \(m:=n\mu_{\ell,\omega}+\gamma_\ell\).
An increment with \(q\ge1\) random edges differs from its mean by at least \(u>0\) with probability at most \(2\exp(-c\min(u^2/q,u))\) by C1234 (10).
With no random edges it is deterministic.
If \(m\ge s+s^{2/3}\), the endpoint exceeds \(s\) except with probability \(C e^{-c s^{1/3}}\), using \(n\le C m\) and separating \(m>2s\).
If \(m\le s-s^{2/3}\), then \(N\le C(s+1)\), and every forward increment has mean at most \(m\) by positivity of the individual means.
A union bound over at most \(N^2\) increments with \(u=s^{2/3}-\log N\) shows that the inverse norm exceeds \(e^s\) with probability at most \(C e^{-c s^{1/3}}\).

Summing gives the leading comparisons at \(v=s\pm C s^{2/3}\) by
\[
       \frac{\delta}{\ell}(1-\delta)^{\max(0,\lfloor
                         (v-\gamma_\ell)/\mu_{\ell,\omega}\rfloor+1)} .
\]
For example take \(C=2\) here, so strict endpoint comparisons suffice also in case of equality.
The exponent differs from \(v/\mu_{\ell,\omega}\) by at most one since \(0\le\gamma_\ell<\mu_{\ell,\omega}\) and \(v>0\).
The summed errors satisfy (9) because the dimension weights sum to one.
The factor \(\ell^{-1}\) in front is compensated in the integral by \(\mu_{\ell,\omega}\), which grows like \(\ell\log M\).

### Eliminating the inverses

We now turn (7) into a fixed integral word.
The long intervals may occupy a slowly decreasing proportion of all sites, so the error from discarding them could exceed the desired tail.
Instead we estimate the singular counts of the inverse gates on all lengths together.

Each operand \(A\) inverted in (3), (6) or (7) is bounded and injective with
\[
           \tau\log|A|=0,\qquad
           \tau\mathbf1_{[0,e^{-h})}(|A|)\le C e^{-c h}
                                                 \quad(h\ge1).       \tag{10}
\]
For \(D_i\) this follows from [C1234 (5)](Yin_C_A1234_v1.md#group-and-projection-calculations) and the orthogonal sum on the starts.
In (3) and (6) all operands are identities minus shifts on finite chains, possibly with unitary edge labels.
Their logarithmic determinant is zero as for the unit triangular intervals above.
On a chain of length \(m\), split it into pieces of length at most \(d_0:=\lfloor e^h\rfloor\) by deleting at most \(m/d_0\) edges.
The new inverse has norm at most \(d_0\) by its finite sum, and restoring the edges costs at most \(m/d_0\) in summed rank.
The same estimates apply to unitary labels by diagonal unitary conjugation on the chain.
Summing gives (10).
We use the rank comparison of [C1234 (8)](Yin_C_A1234_v1.md#elimination-at-finite-periods), since the count below any threshold changes by at most the trace of the range projection of a perturbation.

Apply the [block recursion of C12 (13)–(19)](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) to the scalar expression \(Y\), expanding all the definitions, with constant group ring coefficients.
Write the resulting realization and its bordered matrix as
\[
       Y=D-C_0 A_0^{-1} B_0,\qquad
       X:=\begin{pmatrix}D&C_0\\B_0&A_0\end{pmatrix}.
\]
All entries of \(X\) are in the dyadic group ring.
The recursion uses direct sums for addition, upper triangular pivots for multiplication and adjoints for adjunction.
To invert a subexpression with an existing realization it takes the whole bordered matrix of that realization as new pivot.
By the Schur elimination (18) there, this pivot reduces by two unit shears to the operand being inverted and its previous pivot.
Thus \(A_0\) is an affiliated unit.
Its inverse is built by finitely many additions, products and adjoints from bounded matrices and the inverses in (10), as follows inductively from the triangular and Schur inverse formulas.
The same is true of the two shears reducing \(X\) to \(Y\oplus A_0\) and of their inverses.

All such expressions \(T_0\) satisfy
\[
           \operatorname{Tr}\mathbf1_{(e^h,\infty)}(|T_0|)
                            \le C e^{-c h}
\]
where \(\operatorname{Tr}\) denotes the summed matrix trace over \(\tau\).
Indeed the inverse bounds follow from (10) by polar decomposition.
Cut each inverse occurring in the expression at norm \(e^u\).
The resulting bounded expression has norm at most \(C e^{Cu}\) and differs in rank by at most \(C e^{-cu}\) by telescoping, since multiplication cannot increase the rank of the changed factor.
This last assertion holds also for affiliated factors by the range and initial projections, which have equal trace.
Taking \(u\) a sufficiently small positive multiple of \(h\) proves the estimate by rank comparison.

These bounds give integrable positive logarithms, so the [affiliated multiplicativity in HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) applies.
The shears have logarithmic determinant zero, since each is unitarily conjugate to its inverse by changing one diagonal sign.
Using (10) in the pivot recursion gives \(\operatorname{Tr}\log|A_0|=0\) by induction, including upper triangular pivots by eliminating their off-diagonal entries.
Consequently \(X\) is injective with \(\operatorname{Tr}\log|X|=0\), by the same elimination and the calculation for \(Y\).

For a bounded matrix \(Z_0\) denote the summed singular count below \(e^{-s}\) by \(F^{\rm sing}_{Z_0}(s)\).
In the two shears reducing \(X\), truncate the off-diagonal entries at norm \(e^h\).
These new shears and their inverses have norm at most \(C e^h\).
The new reduction differs from \(Y\oplus A_0\) in rank at most \(C e^{-ch}\).
Also the count of \(A_0\) at depth \(s\) is at most \(C e^{-cs}\) by the estimate for \(A_0^{-1}\).
The [comparison under bounded invertible factors in C1228](Yin_C_A1228_v1.md#elimination-and-the-price-in-singular-values) and rank comparison now give, taking \(h=s^{1/3}\),
\[
 F^{\rm sing}_Y(s+C s^{1/3})-C e^{-c s^{1/3}}
      \le F^{\rm sing}_X(s)
      \le F^{\rm sing}_Y(s-C s^{1/3})+C e^{-c s^{1/3}}
                                                               \tag{11}
\]
for large \(s\).
By (5),
\[
             F^{\rm sing}_Y(s)
                =\kappa\sum_{k\ge1} w_k\,2^{1-\ell}
                                    \sum_{|\omega|=\ell-1} F_{k,\omega}(s)
                                   \qquad(\ell=2^k,\ s>0).          \tag{12}
\]

### A fixed integral word and the common group

Let \(l\) be the size of \(X\) using the same unsimplified syntax in every group.
In a final independent \(C_2\wr\mathbb Z\) use the matrix units \(P_{ij}\), \(0\le i,j<l\), of [C1228 (11)](Yin_C_A1228_v1.md#one-integral-group-ring-element), of diagonal trace \(2^{-l}\).
For a fixed positive integer power of two \(b_{\rm int}\) clearing the formal dyadic denominators set
\[
      x:=b_{\rm int}\left(1-\sum_i P_{ii}+\sum_{i,j}X_{ij}P_{ij}\right),
          \qquad B:=x^*x .
\]
This gives injectivity and
\[
           \tau\log B=2\log b_{\rm int},\qquad
           F_B(t)=2^{-l} F^{\rm sing}_X(t/2+\log b_{\rm int})
                                                        \quad(t>0). \tag{13}
\]
Indeed the complementary corner before scaling is the identity.
Thus \(d:=2\log_2 b_{\rm int}\) works.

The full group is
\[
             G:=J\times J'\times(C_2\wr\mathbb Z)
                            \times K\times(C_2\wr\mathbb Z).
\]
The group \(J\) is generated by \(z,x_0,y_0,u_0,S\).
The group \(J'\) is generated by \(a_o,b_o,z'\) and generators of \(P\).
The quotient of \(J\) by its involution group is torsion-free metabelian, and that of \(J'\) by \(\langle z'\rangle\) is an extension of the torsion-free metabelian \(P\) by the two integer arrays.
In particular \(J'\) has derived length at most four.
For \(K\), [C1235 (7)](Yin_C_A1235_v1.md#selecting-an-index) gives finite generation, derived length at most six and a torsion-free quotient by the normal elementary abelian group of lamps.
Taking the product, including the two additional wreath products, gives the asserted bounds and the single normal subgroup containing all finite subgroups.

All choices of codes are recorded together in \(\mathcal D\), and all choices of periods together in \(K\).
The labels \(h^r,\widetilde h^r\) in (4), (6) can be taken as two marked elements in addition to the fixed generators.
The remaining group ring coefficients come from fixed words in those generators.
In particular \(H,H_{\rm per}\) and the compressed operators used in (7) are expanded before the elimination and are never required as marked group elements.
This fixes \(x,l,b_{\rm int}\) and \(\kappa\) before the choice of any target, even for the countable assertion.

### Choosing the masses

Take \(f\) as in (1), fix its list index and put \(b(s):=e^s f(e^s)\), \(b_j:=b(j)\).
Monotonicity on a finite mesh and continuity of \(u^{-1}\) give local uniformity of (1) on compact sets of \(u>0\).
Thus \(b(s+y)/b(s)\rightarrow1\) locally uniformly in \(y\).
Integration over unit intervals in \(s\) gives \(\sum_j b_j<\infty\), and telescoping consecutive ratios gives \(\log b_j=o(j)\) and \(f(t)=t^{-1+o(1)}\).

Put
\[
                        D_*:=2^{1-l}\kappa\log M .
\]
For each sufficiently large \(j\) let \(\ell_j=2^{k(j)}\) be the least power of two at least \(4\log_2(1/b_j)\).
Then \(\ell_j\rightarrow\infty\), \(\ell_j=o(j)\) and \(b_j\ge2^{-\ell_j/4}\).
Starting at \(j_0\) large enough for \(k(j)\ge1\), put
\[
       I_k:=\{j\ge j_0:k(j)=k\},\qquad
       B_k:=D_*^{-1}\sum_{j\in I_k} b_j .
\]
We may take \(j_0\) so large that \(\sum_k B_k+\sum_{I_k\ne\varnothing}2^{-k}<1\), since the least occupied \(k\) tends to infinity.
Round each \(B_k\) up to a multiple of \(2^{-k}\).
Expand the remaining mass to one in binary and add its \(k\)-th digit times \(2^{-k}\) to the corresponding rounded value.
This gives
\[
          \sum_k w_k=1,\qquad 2^k w_k\in\mathbb Z_{\ge0},
                     \qquad 0\le w_k-B_k\le 2/\ell\quad(\ell=2^k).
                                                               \tag{14}
\]
Choose \(2^k w_k\) words of length \(k\) in order of increasing length, avoiding all extensions of previously chosen words.
There are \(2^k(1-\sum_{i<k}w_i)\) available words, so this is possible.
Their disjoint cylinders have total probability one, as required in (3)–(5).

At length \(\ell=2^k\) with \(I_k\ne\varnothing\), assign to each \(j\in I_k\) exactly
\[
                      N_j:=\left\lfloor
                           \frac{2^{\ell-1}b_j}{D_* w_k}\right\rfloor
                                                               \tag{15}
\]
distinct strings \(\omega\) of length \(\ell-1\).
Their total number at \(k\) is at most \(2^{\ell-1}\), by \(B_k\le w_k\).
Moreover \(N_j\rightarrow\infty\) by \(b_j\ge2^{-\ell/4}\), and we can enlarge \(j_0\) at the outset to ensure positivity.
The unused part of the site proportion \(w_k\) is at most
\[
       w_k-B_k+w_k 2^{1-\ell}\# I_k\le C/\ell ,
                                                               \tag{16}
\]
since \(\# I_k\le D_* B_k 2^{\ell/4}\).
This also holds for empty classes.

For the \(N_j\) strings take the midpoints \(y:=(i-1/2)/N_j\), \(1\le i\le N_j\), in order.
Choose the two periods by the [tuning in C1234](Yin_C_A1234_v1.md#statement) so that
\[
                     \delta\sim 2\ell\log M\,e^{-j-y}.
                                                               \tag{17}
\]
Indeed these targets tend to zero uniformly within \(j\), so use that result on the sequence ordered by increasing \(j\).
Use the finite pair \((1,1)\) on all unused strings.
By (8) and the uniform bounds on \(\mu\), on the assigned strings we have
\[
 \begin{split}
       z_{k,\omega}&:=-\log a_{k,\omega}=j+y+o(1),\\
       v_{k,\omega}&:=2^{-l}\kappa w_k\,2^{1-\ell}
                            \frac{\delta}{\ell a_{k,\omega}}
                       \sim D_* w_k\,2^{1-\ell} .
 \end{split}                                                    \tag{18}
\]
The compensating factor is \(\delta/(\ell a_{k,\omega})\rightarrow2\log M\).
In particular no moment condition on the code length enters (14).

### Recovering the asymptotic equivalent

Consider first the assigned strings and the sum
\[
        A(t):=\sum_{\rm assigned} v_{k,\omega} a_{k,\omega}
                                      e^{-t a_{k,\omega}} .
\]
We use the kernel calculation of [C1236](Yin_C_A1236_v1.md#from-the-rate-distribution-to-the-full-tail) at index \(-1\).
For a fixed \(j\), put mass \(v_{k,\omega}/b_j\) at \(z_{k,\omega}-j\) for each of its assigned strings.
By (15) and (18) the total mass tends to one and these measures converge weakly to uniform measure on \([0,1]\) by midpoint sums.
Their supports lie in a fixed bounded interval.
For \(t=e^s\), each term in \(e^s A(e^s)\) equals \(v_{k,\omega}\mathcal K(s-z_{k,\omega})\) with \(\mathcal K(u):=e^{u-e^u}\).
For bounded \(|j-s|\), the contribution at \(j\) divided by \(b(s)\) is
\[
                      \int_0^1\mathcal K(s-j-y)\,dy+o(1),
\]
uniformly by local uniformity of the ratios of \(b\) and uniform continuity of the kernel on compact sets.
For all \(j\ge j_0\) and large \(s\) we have \(b_j/b(s)\le C e^{|j-s|/2}\) by telescoping the consecutive ratios.
For \(j>s\) the kernel on the indicated supports is at most \(C e^{s-j}\), and for \(j<s\) it decays faster than any exponential in \(s-j\).
The resulting summable bounds allow the restriction on \(|j-s|\) to be removed.
The integrals over consecutive intervals sum in the limit to \(\int_{\mathbb R}\mathcal K(u)\,du=1\).
Thus \(A(t)\sim f(t)\).

Multiplying each summand by \(1-\delta\) or its reciprocal preserves this equivalent.
The factors tend uniformly to one as \(j\rightarrow\infty\), and each fixed finite set of indices contributes only an exponentially decreasing sum.
Likewise \(A(t+O(t^{2/3}))\sim f(t)\) by (1).
For unused strings the periods are fixed, so \(\delta=1/8\) and \(a_{k,\omega}\ge c/\ell\).
By (16) their total leading contribution to the upper bound in (9), after (11)–(13), is at most
\[
                   C\sum_{k\ge1} 2^{-2k}\exp(-ct/2^k)
                                      =O(t^{-2})=o(f(t)).
\]
Indeed split at \(2^k=t\) and sum geometrically above it and with exponential decay in \(t/2^k\) below it.

Finally (11)–(13) apply (9) at arguments \(t/2+O(t^{1/3})\).
The exponential terms there therefore use \(t+O(t^{2/3})\) in \(A\), with the coefficients in (18) and the two factors just considered.
The additive errors sum to \(O(e^{-c t^{1/3}})\) by (12).
Both comparisons now give (2).
All choices (14)–(17) are independent between list indices, completing the simultaneous assertion.

## Current assessment

[Selected decision](#decision-reviewed-critical-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:31 |
| status | open |
| reason | The argument for the critical index awaits inspection of the carries, the prefix test, the joined intervals, elimination of the inverse gates and the allocation of site proportions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All functions in (1), the fixed integral word, logarithmic determinant, solvable groups and countable realization. |
| argument | [Argument](#argument) | Equations (3)–(18), including the intervals, uniform spectral comparison and packing by code lengths. |
| dependency | [C1231](Yin_C_A1231_v1.md#decision-reviewed-counter) | The bit-flip implementation and matrix units on the chains, adapted to the two infinite rows in (3). |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Commutators indexed by differences, unitary transfer, singular comparison and rational matrix units. |
| dependency | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Distinct indices for all strings, marked subgroups at the prescribed periods and the structure of the wreath product factor. |
| dependency | [C1234](Yin_C_A1234_v1.md#decision-reviewed-tunable-loss) | The first return, logarithms of the pivots, independent edge law, negative quarter moments, concentration, rank comparison and tuning of the probabilities. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant coefficient Schur recursion (13)–(19) for the nested inverses. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and multiplicativity for affiliated operators with integrable positive logarithm under the summed trace. |
| dependency | [C1236](Yin_C_A1236_v1.md#decision-reviewed-tail-criterion) | The exponential kernel and its summation over unit intervals, applied at index minus one with the new masses (18). |

### Decision reviewed-critical-tails

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:43 |
| status | proved |
| reason | The carry inspects an integrable number of bits even when the code length has infinite mean. The length in the denominator of the leading weight cancels against the size of the logarithm. The uniform estimates for the joined intervals and inverse operands allow every integrable target in (1). The countable prefix construction after (14) is the binary converse of the extended Kraft inequality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All functions in (1), the fixed integral word, logarithmic determinant, solvable groups and countable realization. |
| argument | [Argument](#argument) | Equations (3)–(18), including the intervals, uniform spectral comparison and packing by code lengths. |
| dependency | [C1231](Yin_C_A1231_v1.md#decision-reviewed-counter) | The bit-flip implementation and matrix units on the chains, adapted to the two infinite rows in (3). |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Commutators indexed by differences, unitary transfer, singular comparison and rational matrix units. |
| dependency | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Distinct indices for all strings, marked subgroups at the prescribed periods and the structure of the wreath product factor. |
| dependency | [C1234](Yin_C_A1234_v1.md#decision-reviewed-tunable-loss) | The first return, logarithms of the pivots, independent edge law, negative quarter moments, concentration, rank comparison and tuning of the probabilities. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant coefficient Schur recursion (13)–(19) for the nested inverses. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and multiplicativity for affiliated operators with integrable positive logarithm under the summed trace. |
| dependency | [C1236](Yin_C_A1236_v1.md#decision-reviewed-tail-criterion) | The exponential kernel and its summation over unit intervals, applied at index minus one with the new masses (18). |
| dependency | [VV16, Theorem 1](../literature/pdf/VV16--arxiv-v1.pdf#page=1) | Uniform approximation for the path comparison of measures on a common compact interval. |
| support | [Vou24, slides 20–22](../literature/pdf/Vou24.pdf#page=20) | Attribution of the extended Kraft inequality and its converse used in the direct count after (14). |
| review | [R1189](../audits/reviews/Yin_R_A1189_v1.md#finding) | All statements, the uniform estimates, elimination of the auxiliary inverses and the simultaneous prescription. Includes the source of the prefix-code comparison. |
