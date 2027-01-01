---
author: Yin
---

# Exact restriction after changing the arithmetic outputs and the logarithmic cost of the changes

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S proposed a long cycle for the final output of the simultaneous prime circuits.
I checked the construction and its change of logarithm and extended the test on the phases to a growing number of terms.
[C2896](Yin_C_A2896_v1.md#statement) obstructs full restriction of the original examples at bounded input size.
For the new output the restriction exists over the rational group ring, but transferring back to the bounded input cancels the leading loss from the primes.

## Statement

### A restriction with long cycles

Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, full logarithmic determinant \(\ell\) counting a kernel as \(-\infty\), and \(\mathcal P\) for the integral omitting the zero singular values.
Take integers \(k,b\ge1\).
Allow the torsion-free group \(W\), an infinite order central element \(c\) with \(W/\langle c\rangle\) torsion-free, and \(B\in M_k(\mathbb ZW)\) of total absolute coefficient sum at most \(b\) and augmentation \(I_k\) to vary.
For an integer \(D\ge2\) put \(H_D=B^D-cI_k\).

For every sufficiently large \(D\) let \(P=2^m\) with \(m\) the largest multiple of \(2000\) such that \(P^{1-\delta}\le D\), where \(\delta=10^{-9}\).
Use [C2801](Yin_C_A2801_v1.md#statement) with all weights one and its \(n\) outer coordinates, prime product \(Q\), scalar multiplier \(D_0\) and full diagonal pivot \(J\), including the scalar multiplier and all repetitions.
Set \(d=nD\).

There is a fixed \(k_*\ge k\) depending only on \(k,b\).
There are a torsion-free overgroup \(G\) of \(W\), a normal subgroup \(K\) of index \(d\) containing \(W\), and \(t\in G\) commuting with \(W\), generating \(G/K\) modulo \(K\), with \(t^d=c\).
They may depend on the input.
If \(W\) is finitely generated then so are \(K,G\).
For
\[
             Y=(B-t^n I_k)\oplus I_{k_*-k}\quad\text{over }\mathbb ZG
\]
take full restriction \(\Phi_K\) as in [C2896 (1)](Yin_C_A2896_v1.md#full-restriction).
The coefficient sum of \(Y\) is at most \(b+k_*\), counting \(t^n\) as a single label.
There is an integral matrix \(X\) of size \(k_*d\) over \(K\), with at most three signed terms per row and column, and
\[
      LXR=\Phi_K(Y),\qquad L,R\in{\rm GL}_{k_*d}(\mathbb QK),\qquad
                  \ell_G(Y)=D^{-1}\ell_W(H_D).                       \tag{1}
\]
The three matrices \(X,Y,H_D\) are simultaneously injective or noninjective.
Bounded invertibility of any one is equivalent to that of the other two.
For a number \(q\le b+k\) of circuit copies, the changes can be taken to satisfy
\[
 \begin{split}
       \ell_K(L)+\ell_K(R)
          &=kn\log(Q/D_0)-q\log\det J=(1+o(1))kn\log Q,\\
       \ell_K(X)&=n\ell_W(H_D)-kn\log(Q/D_0)+q\log\det J .             \tag{2}
 \end{split}
\]
When \(\ell_W(H_D)\) is finite the first equality holds for every pair in (1).
On a closed subspace of group dimension \(kn\), \(X\) has norm at most \(D_0(b^D+1)/Q\).
If \(H_D\) is injective then \(\mathcal P_K(X)/d\le-c_0 P/D\) with \(c_0>0\) uniform for sufficiently large \(D\), where \(P/D\to\infty\).
This loss is possible even for a fixed scalar \(B\) for which the unpadded part of \(Y\) has a uniform positive lower singular bound.

### What survives on the bounded input

Let \(\nu\) be the joint Brown measure of \(B,cI_k\), scaled to mass \(k\).
Then
\[
              \ell_G(Y)=D^{-1}\int \log|\lambda^D-z|\,d\nu(\lambda,z). \tag{3}
\]
Set
\[
           E_D=\frac1D\int_0^\infty
                      \nu\{|\lambda^D-z|\le e^{-t}\}\,dt .              \tag{4}
\]
For injective \(H_D\), unboundedness of \(E_D\) in this family is equivalent to unboundedness below of \(\mathcal P_G(Y)\).
An infinite value gives individual divergence.
For the following tests on (3)–(4) one can use any \(D\ge2\) with just the extension adjoining a central \(D\)-th root \(u_0\) of \(c\) to \(W\), and \(Y_0=B-u_0I_k\) in place of \(Y\).

* If the Brown law of \(B\) lies in the closed unit disk and \(D>k\), then \(\ell_G(Y)=0\), without assuming injectivity.
* If the Brown laws of \(B\) conditional on \(c\) have finite support almost everywhere, the full logarithm is nonnegative unless the factor \(y^D-z\) occurs in [C2916 (1)](Yin_C_A2916_v1.md#conditional-law), in which case it is \(-\infty\).
* For any fixed growth constant \(C\), the projected power test of [C2917 (2)](Yin_C_A2917_v1.md#a-finite-growth-test) on \(Y_0^*Y_0\) modulo \(\langle u_0\rangle\) gives a uniform lower bound on \(\mathcal P_G(Y)\) depending only on \(k,b,C\), including kernels.
  In particular this applies if the geometric mean of the corresponding Gram diameters is at most \(4+\eta(k)\) there.

There is also a test requiring only a sparse equation on the phases near the possible singularity.
Take a Laurent polynomial
\[
            F(u,z)=\sum_{j=1}^s a_j u^{p_j}z^{q_j},\qquad s\ge2
\]
with complex coefficients.
Suppose \(F(\lambda/|\lambda|,z)=0\) almost everywhere on \(\{|\lambda^D-z|<1/2\}\) for \(\nu\).
Require \(f(w)=F(w,w^D)\ne0\) as a polynomial, let \(\beta>0\) be its largest coefficient modulus after collection and put
\[
                  R_0=\max\left(1,\frac{\pi\sum_j|a_j p_j|}{D\beta}\right).
\]
For an absolute constant \(C_1\ge1\) one has
\[
              E_D\le\frac{k}{D}\left(\log(2R_0)
                                  +(s-1)(1+\log(C_1 sD))\right).      \tag{5}
\]
In particular for distinct exponent pairs with \(|p_j|<D/2\) and nonzero coefficients this gives \(E_D=O(k s\log(2sD)/D)\), with no dependence on the second exponents.
A bound \(s=O(D/\log(2D))\) then suffices for a uniform bound at fixed \(k\).

## Argument

### The groups and the cyclic equations

As \(D\) tends to infinity, \(P^{1-\delta}\asymp D=o(P)\) by the choice of consecutive admissible exponents.
The [cost estimates of C2801](Yin_C_A2801_v1.md#costs-and-the-final-columns) give \(D_0=P^{O(1)}\), \(\log Q\asymp P\) and \(\log\det J=o(nP)\).
Indeed the main and extra pivot logarithms per copy are bounded by \(m_0\log Q+O(SP^9\log Q)\) there, which is \(o(n_0P)\), and scaling the pivot adds at most \(O(nP^{0.1}\log P)\) in total.
By augmentation write \(B-I_k\) as a sum of at most \(b\) signed single-entry matrices with entries \(1-g\) for \(g\ne e\) in \(W\), expanding multiplicities.
Include another \(k\) differences \(1-c\) for the diagonal, giving \(q\) occurrences in total.

Adjoin a central \(t\) to \(W\) with \(t^d=c\), by taking the quotient of \(W\times\mathbb Z\) by \(\langle(c,-d)\rangle\).
The projection to the second coordinate modulo \(d\) has kernel the embedded \(W\), since a multiple of \(d\) in that coordinate can be moved into \(W\).
The quotient onto \(W/\langle c\rangle\) has infinite cyclic kernel generated by \(t\), so the new group is torsion-free.
For each of the \(q\) occurrences of a difference \(1-g\), with \(g\ne1\) in \(W\), amalgamate a fresh copy of the group of C2801 by identifying its central letter \(\zeta\) with \(g\).
Both cyclic subgroups are infinite.
By [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) the factors embed, and torsion-freeness persists since cyclically reduced words of syllable length at least two have reduced positive powers.
Extend the map onto \(\mathbb Z/d\) by zero on every new factor.
Call the final group \(G\) and the kernel \(K\).
If \(W\) is finitely generated, both are finitely generated by the finite construction and finite index.
Only commutation of \(t\) with \(W\) is used.
Here finite generation of the finite index subgroup follows by rewriting a word using the finitely many coset transitions of generators.
In the first extension \(u_0=t^n\) has order \(D\) modulo \(W\).
The subgroup \(\langle W,u_0\rangle\) has the analogous presentation for \(u_0^D=c\), since these \(D\) coset representatives are distinct.
Its quotient by \(\langle u_0\rangle\) is \(W/\langle c\rangle\).

In the cosets \(t^jK\), \(0\le j<d\), the first part restricts to \(n\) cycles of length \(D\).
On one cycle the equations are \(Bx_0-cx_{D-1}\) and \(Bx_i-x_{i-1}\) for \(1\le i<D\).
Solving backwards with pivots \(-I_k\) leaves \(H_D x_{D-1}\).
Thus up to integral shears and signed permutations \(\Phi_K(Y)\) is a direct sum of \(n\) copies of \(H_D\) and identities.
The change of basis is unitary on the regular Hilbert spaces, and right translations identify the diagonal traces at the \(d\) coset representatives.
Thus restriction multiplies the full logarithm as well as the omitted logarithm by \(d\).
The full logarithm is additive under multiplication of bounded square operators and the shears have logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Signed permutations are unitary.
This proves the last equality of (1) with \(n/d=1/D\), including a possible infinite loss.
The same proof uses just the one cycle of \(Y_0\) over \(W\).
Subgroup inclusions preserve the spectral measures, so \(Y\) and \(Y_0\) have the same two logarithms even with their different identity summands.

### Matching the circuit

Each copy of C2801 takes \(n\) inputs and separate pivot variables.
Keep its pivot equations and premultiply its bottom output by the inverse diagonal of its \(\xi\) labels.
After eliminating \(J\) the output is \(D_0(1-g)I_n/Q\) because \(\zeta\) commutes with those labels in that copy.
Feed each occurrence the corresponding input coordinate across the \(n\) copies of the \(k\)-column, sharing inputs as needed.
Combine the outputs according to
\[
            H_D=(I_k+B+\cdots+B^{D-1})(B-I_k)+(1-c)I_k .
\]
For the geometric sum, starting from the combined first output \(v\), repeat \(w\mapsto v+Bw\) exactly \(D-1\) times starting at \(w=v\).
This needs \(O_{k,b}(nD)\) signed additions even before the pivots are eliminated.
The C2801 circuits and their variables cost \(O_{k,b}(nP^{1-\delta})\).
Use the [signed linearization of C1222](Yin_C_A1222_v1.md#connecting-successive-outputs) with binary trees for copies, unit pivots on the defining rows and the combined outputs as final equations.
There is one equation per variable, including the \(kn\) original inputs paired with the \(kn\) final outputs.
Taking \(k_*\) large enough in terms of \(k,b\) and padding with identities gives an integral \(X\) of size \(k_*d\) with at most three signed terms per row and column.
Zero values can be supplied by a variable with its defining equation equal to that variable, using copies if needed.
All the gates give integral equations, including when a multiplication by a group letter translates a value.
The matrix has norm at most three by the absolute row and column sums.

Eliminating the defining rows first and the \(q\) pivots \(J\) second gives \(n\) copies of \((D_0/Q)H_D\) besides the pivots and identities.
Consequently \(LXR=\Phi_K(Y)\) for invertible \(L,R\) over \(\mathbb QK\).
The extra normalizations are multiplication of the \(q\) pivots by \(J^{-1}\) and of the final \(kn\) rows by \(Q/D_0\).
These operations and the two eliminations prove the equivalences concerning injectivity and bounded invertibility.
They give (2) by additivity, so if both full logarithms are finite the sum of the two change costs is forced.
The estimate \(\ell_W(H_D)\le k\log(b^D+1)=O_{k,b}(D)\) gives the asserted negative bound for injective \(H_D\) since \(D=o(P)\).
Solve the pivot and gate equations with arbitrary values of the original \(kn\) inputs and zero padding coordinates.
This bounded graph is closed, with dimension \(kn\) by projection onto the retained inputs.
All outputs except the final rows vanish, and the graph norm dominates the original input norm, proving the claimed small singular estimate.

### An example with a uniform gap

For example take \(W=\mathbb F(a,b_1)\times\langle c\rangle\) and \(B=3-a-b_1\).
Then \(\operatorname{Re}B\ge 3-\sqrt3>1\) by the [free tree estimate of C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
Thus \(Y,H_D,X\) have bounded inverses for each sufficiently large \(D\), by the norm gap for \(B^{-1}\) and the actual eliminations.
The unpadded part of \(Y\) has a uniform lower singular bound \(2-\sqrt3\).
In any unitary representation \(B\) does not decrease norms, and equality on a vector forces both \(a,b_1\) to fix it by taking the real inner product with that vector.
Hence \(B^Dx=cx\) holds exactly on the \(W\)-invariants.
Indeed equality of the endpoint norms forces equality at every step starting with \(x\), and then \(cx=x\).
The [unitary module of C2896](Yin_C_A2896_v1.md#the-free-pair) for \(X\) is therefore \(\mathbb C[K/W]^n\), by the invertible changes over the rational group ring.
For one final equation the map from \(\mathbb CK\) to \(\mathbb C[K/W]\) records every action on such invariant vectors, since each \(W\)-coset acts on a given invariant vector by one fixed translate.
Conversely the identity coset vector in \(\ell^2(K/W)\) is \(W\)-invariant and its translates detect every nonzero permutation module vector.
For its resolution tensor the free pair resolution of ranks \(1,2\) in C2896 with the two-term cyclic resolution of ranks \(1,1\) using \(c-1\).
This resolves the trivial module for the direct product by splitting the augmented complexes over the scalar field.
Induce to \(K\) using freeness of \(\mathbb CK\) as a right \(\mathbb CW\)-module.
The resulting ranks per copy are \(1,3,2\).
Thus the alternating rank is zero, explaining why the divisibility test from the free pair does not exclude \(d=nD>n\).

### The logarithm on the cycles

The second marginal of \(\nu\) is \(k\) times Haar probability since \(c\) has infinite order.
Apply [C1511 (1)](Yin_C_A1511_v1.md#statement) in the matrix algebra with its normalized trace to the commuting pair, then rescale by \(k\).
This gives (3) by (1), and (4) is the corresponding negative part after scalar substitution, by integration of level sets.
The positive part is at most \(k\log(b^D+1)/D\), which is uniformly bounded.
The assertion on \(E_D\) now follows for injective \(H_D\).
In particular, arbitrarily negative values in this family would occur on a fixed template after taking a subsequence, since both size and coefficient sum of \(Y\) are bounded.

For the disk assertion let \(D>k\) and suppose the Brown law of \(B\) is supported on the closed unit disk.
Then \(T=u_0^{-1} B\) has Brown law in that disk by joint substitution with the commuting unitary \(u_0^{-1}\), working in the subgroup generated by \(W,u_0\).
Every group label of \(T\) has degree \(-1\) modulo \(D\).
In the [primitive cycle count of C2208](Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) for \(\mathrm t(T^j)\), a contributing repeated cycle has primitive group product equal to the identity by torsion-freeness.
Its primitive length is a multiple of \(D\), so \(\mathrm t(T^j)\in D\mathbb Z\) for all \(j\ge1\).
By [the first moment](Yin_C_A0927_v1.md#matrices-and-bounded-traces) and polynomial substitution its modulus is at most \(k\).
All positive moments therefore vanish.
Integrating the series for \(\log|1-r\lambda|\) against the Brown law of \(T\) gives zero for \(0<r<1\).
For \(r\ge1/2\), \(|1-r\lambda|\ge r|1-\lambda|\) on the disk.
The uniform bound \(\log 2\) from above and reverse Fatou first give a nonnegative finite integral at one, then the lower bound gives dominated convergence and equality to zero.
Multiplying \(I-T\) by \(-u_0\) proves the assertion.

The finite conditional law assertion follows immediately from C2916 (2) and its full logarithm test for \(y^D-z\).
For the growth test work in \(\langle W,u_0\rangle\) with central subgroup \(\langle u_0\rangle\).
The coefficient sum of \(Y_0^*Y_0\) is at most \((b+k)^2\).
This gives the lower bound by C2917 (4) and its Gram application, because the larger group and identity summands preserve the omitted logarithm.

### Estimates for a growing number of terms

We first record the dependence of the constant on the number of terms in [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
That calculation gives, with \(m\) circle Haar probability and maximum coefficient modulus one,
\[
               m\{|f|\le x\}\le C_1s\,x^{1/(s-1)},\qquad 0<x\le1       \tag{6}
\]
for a Laurent polynomial with at most \(s\) terms.
Here is the detail giving linear dependence.
For \(l\ge2\) actual terms, shift one extreme frequency to zero so a coefficient of modulus one has absolute frequency at least half the span \(L\).
The derivative in radians divided by \(L\) has at most \(l-1\) terms with maximum modulus at least \(1/2\).
The real and imaginary parts separately have at most \(2L+1\) intervals of monotonicity unless constant.
On each such interval the integral of the absolute derivative of that part where the part has modulus at most \(x\) is at most \(2x\).
On \(\{|f|\le x,\ |f'|\ge Ly\}\) at least one of the two parts has derivative of modulus at least \(Ly/\sqrt2\), with the derivative taken after the shift.
This costs at most an absolute constant times \(x/y\) in measure.
For \(l=2\) the derivative has constant modulus \(L\).
For \(l>2\) use \(y=x^{(l-2)/(l-1)}/2\) and induction on the remaining event, normalizing the derivative by its actual maximum coefficient modulus.
The new sublevel parameter is at most \(2y\), so its power \(1/(l-2)\) contributes precisely the required power \(x^{1/(l-1)}\) as an upper bound.
The constant therefore increases by at most an absolute amount at each step.
The monomial case is immediate, proving (6).

Suppose now that \(|\lambda^D-z|\le\epsilon<1/2\).
Then \(\lambda\ne0\) and \(u=\lambda/|\lambda|\) satisfies \(|u^D-z|\le2\epsilon\) by the reverse triangle inequality.
A \(D\)-th root \(w\) of \(z\) lies within angular distance \(\pi\epsilon/D\) of \(u\) by the chord bound.
On the prescribed event outside its null set this gives
\[
               |f(w)|=|F(w,z)-F(u,z)|
                           \le\beta R_0\epsilon .
\]
The map \(w\mapsto w^D\) increases the Haar measure of a compact set by at most a factor \(D\), by partition into \(D\) arcs.
By (6) and the central marginal the event has mass at most
\[
               k\min\left(1,C_1sD(R_0\epsilon)^{1/(s-1)}\right).
\]
Use the trivial bound up to \(t=\log(2R_0)+(s-1)\log(C_1sD)\) in (4), then integrate this exponential estimate.
This proves (5).
Under the last exponent condition the frequencies \(p_j+Dq_j\) are distinct, so \(\beta=\max_j|a_j|\) and \(R_0\le\max(1,\pi s/2)\).

The construction provides no lower bound for (3) without further control of (4).
In particular, the small graph for \(X\) and the rational equivalence in (1) alone leave both torsion-free questions open.

## Current assessment

[Selected decision](#decision-reviewed-cycle-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:56 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Long-cycle restrictions, rational equivalence, exact costs, an example with bounded inverse, the Brown integral and the stated tests including the sparse estimate. |
| argument | [Argument](#argument) | Groups, circuit sizes and changes, example and unitary module, cyclic moment divisibility, logarithms, growth test and sublevel estimate. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal residual weights, arithmetic circuits, diagonal pivots, repetitions, central element and cost bounds. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Combining outputs, sparse linearization and the spectral estimate for the free tree. |
| dependency | [C2896](Yin_C_A2896_v1.md#decision-reviewed-output-divisibility) | Full restriction and the unitary module calculation for comparison. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form and the cited vertex embeddings. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithm multiplicativity and unit shear formula. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Joint Brown measure for the commuting pair and polynomial substitution. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | First moment for bounded matrices. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Primitive cycles contributing to power traces. |
| dependency | [C2916](Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) | Full logarithm test for finite conditional laws. |
| dependency | [C2917](Yin_C_A2917_v1.md#decision-reviewed-projected-powers) | Uniform bound under the finite projected growth test. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel argument with dependence on the number of terms made explicit here. |
| support | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Earlier fixed-term circle estimate used in the original proposal by agent-S. |

### Decision reviewed-cycle-costs

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:02 |
| status | proved |
| reason | I accept the proof after R2908. The review verifies the full change costs and the phase bound. The extra source locators displayed for C377 v3 were unrelated to development or assessment of this result. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Long-cycle restrictions, rational equivalence, exact costs, an example with bounded inverse, the Brown integral and the stated tests including the sparse estimate. |
| argument | [Argument](#argument) | Groups, circuit sizes and changes, example and unitary module, cyclic moment divisibility, logarithms, growth test and sublevel estimate. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal residual weights, arithmetic circuits, diagonal pivots, repetitions, central element and cost bounds. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Combining outputs, sparse linearization and the spectral estimate for the free tree. |
| dependency | [C2896](Yin_C_A2896_v1.md#decision-reviewed-output-divisibility) | Full restriction and the unitary module calculation for comparison. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form and the cited vertex embeddings. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithm multiplicativity and unit shear formula. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Joint Brown measure for the commuting pair and polynomial substitution. |
| dependency | [C927](Yin_C_A0927_v1.md#decision-reviewed-power-locality) | First moment for bounded matrices. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Primitive cycles contributing to power traces. |
| dependency | [C2916](Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) | Full logarithm test for finite conditional laws. |
| dependency | [C2917](Yin_C_A2917_v1.md#decision-reviewed-projected-powers) | Uniform bound under the finite projected growth test. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel argument with dependence on the number of terms made explicit here. |
| support | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Earlier fixed-term circle estimate used in the original proposal by agent-S. |
| review | [R2908](../audits/reviews/Yin_R_A2908_v1.md#finding) | Independent review of the entire statement and argument, construction, gaps, change costs, phase estimates and use of the stated inputs. |
