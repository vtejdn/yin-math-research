---
author: Yin
---

# DoS — Can phases on a finite orbit implement the binary address words at fixed matrix size?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I tested a finite version of the [address instructions of C491](../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) as a strategy delegate for Yin.
The [finite inputs of C1108](../claims/Yin_C_A1108_v1.md#statement) have a small space of summed trace \(n\) at \(2^{-P/4}\) by [C1114 (2)](../claims/Yin_C_A1114_v1.md#effective-small-spaces).
The [measured construction of C2619 (4)–(5)](../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) still has trace times depth tending to infinity after paying for the addresses and time.
Can the group moves themselves read the binary words up to arbitrary phases, on a portion of the regular representation large enough to retain that gain?

The test below excludes this for monomial unitary moves of any fixed order if they reproduce certain products of bounded length on the selected input.
Only the selected input is tested, and it need not reduce any move.
The phases can depend on both the position and the instruction.
[C2662](../claims/Yin_C_A2662_v1.md#statement) compares common internal unitaries across positions.
Here each address selects its own sequence from two free letters, and we drop the prescribed output phases of the [single word test in C2619](../claims/Yin_C_A2619_v1.md#where-a-group-word-still-fails).
Commutators compare the bits, and products of differences detect how many distinct comparisons can occur in the actual rows.

## The comparison

Use a finite von Neumann algebra with faithful normal probability trace \(\varphi\) and \(\|X\|_2^2=\varphi(X^*X)\).
It contains \(M_k(\mathcal N(\Gamma))\) unitally with the regular group trace and matrix trace divided by \(k\), where \(k\ge1\) and \(\Gamma\) is any torsion-free discrete group.
The summed trace of the Task on this subalgebra is \(k\varphi\).
Let \(d\ge1,\ D=2^d\), and take \(d\) actual unitary monomial matrices \(S_i\) of order \(k\), with entries of modulus one times group elements at the permutation positions.
This includes every unitary over \(\mathbb Z\Gamma\), since the squared integer coefficients in each column sum to one and the same holds for each row.
Allow the group, the matrices and the lengths of words giving their labels to change freely.

Take orthogonal projections \(p_a\) indexed by \(a\in\{0,1\}^d\), with \(\varphi(p_a)\le 1/D\) and sum \(q\).
For ideal unitaries \(V_i\) of the \(q\)-corner assume each \(p_a\) reduces them and on that address
\[
                V_i p_a=\omega_{i,a} u_{a_i,a}.
\]
Here \(u_{0,a},u_{1,a}\) are unitaries of the address corner whose commutator has Haar law in its normalized trace whenever \(p_a\ne0\).
The \(\omega_{i,a}\) are arbitrary commuting unitaries in that corner commuting with this pair.
This allows a whole measurable family of phases.
In C2619 the two free letters commute with the address algebra and the nonzero powers of their commutator are nontrivial reduced words, with zero trace also on every address.

Put \(A_i=[S_1,S_i]^{k!}\), \(B_i=[V_1,V_i]^{k!}\), using \([x,y]=xyx^*y^*\).
For \(t\ge0\), test a projection \(Q\le q\) by
\[
  \|(A_{i_1}\cdots A_{i_m}-B_{i_1}\cdots B_{i_m})Q\|_2
                \le e^{-t},\qquad 1\le m\le\max(3,k),\quad 1\le i_j\le d.       \tag{1}
\]
Thus only words of length at most \(4k!\max(3,k)\) in the moves and their inverses occur.
For example, if \(Q\) reduces all \(V_i\), accuracy \(e^{-t}/(4k!\max(3,k))\) for each \((S_i-V_i)Q\) in trace square norm suffices.
The inverse errors then have the same norms by unitary multiplication, and one telescopes from the right.

Let \(b_{k,D}(t)\) be the supremum of \(\varphi(Q)\) in (1) over all these choices at fixed \(k,D\).
Without any assumption on ranks we obtain
\[
 \begin{split}
 b_{k,D}(t)&\le \frac{2(k+1)}D+
                C_k(1+t)^{2k}\exp\left(-\frac{2t}{7(2k+1)}\right),\\
 \int_0^T b_{k,D}(t)\,dt&\le C'_k(1+T/D).
 \end{split}                                                               \tag{2}
\]
Here \(T\ge0\), and constants indexed by \(k\) may change from line to line.

## Comparing the rows with the addresses

Fix \(1\le r\le d\) and use only the first \(r\) moves.
Each \(A_i\) is diagonal since the permutation of the commutator has order dividing \(k!\).
At row \(h\) write its entry as \(\gamma_{i,h}g_{i,h}\), with \(\gamma_{i,h}\) a unit scalar and \(g_{i,h}\in\Gamma\).
On \(p_a\) the phases cancel from every \(B_i\).
Its value is the unit of that corner for \(a_i=a_1\) and the same Haar unitary \(U_a=[u_{a_1,a},u_{1-a_1,a}]^{k!}\) for all \(a_i\ne a_1\).

We use two elementary trace estimates.
The singular mass through \(s\in(0,1]\) of a difference of two phased group elements with distinct group labels is at most \(s\) in group trace.
Indeed the quotient has Haar law by torsion-freeness, and the bound follows from the length of the circle arc within distance \(s\) of one.
For a product of \(l\) such differences, the mass through \(s^l\) is at most \(ls\).
As in the [dimension argument of C448](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), impose at each factor that the previous output be orthogonal to its spectral space through \(s\).
Each condition costs dimension at most \(s\) by polar decomposition of the preceding product followed by that spectral projection.
On the intersection each nonzero input to a factor has output norm strictly greater than \(s\) times its norm.
The intersection therefore misses the singular space through \(s^l\) except at zero.
Also, if \(E\) reduces \(X\) and the trace of the singular space through \(v>0\) within \(E\) is at most \(a_0\), then
\[
                    \|EQ\|_2^2\le a_0+v^{-2}\|XQ\|_2^2.                       \tag{3}
\]
Split \(E\) at \(v\) and use \(|X|^2\ge v^2\) on the upper part.
This does not require \(Q\) to commute with \(E\).

First consider a row \(h\) with three distinct group labels among \(g_{i,h}\), witnessed by \(i,j,l\le r\).
Use
\[
                    X=(A_i-A_j)(A_j-A_l)(A_l-A_i).
\]
The corresponding ideal product vanishes, since at each address two of the three values agree.
By (1), \(\|XQ\|_2\le8e^{-t}\).
At row \(h\) the product estimate and (3) give \(\|E_hQ\|_2^2\le3s+64s^{-6}e^{-2t}\), where \(E_h\) is the row projection.
Taking \(s=e^{-2t/7}\) and summing over these rows gives
\[
                   \|E_*Q\|_2\le C_k e^{-t/7},                               \tag{4}
\]
where \(E_*\) is their sum.

Each remaining row gives a partition of \(\{1,\ldots,r\}\) into at most two classes by equality of the group labels.
Set aside addresses whose first \(r\) bits are constant or whose partition by equal bits coincides with any one of these partitions.
Each partition determines at most two prefixes, so the trace set aside is at most \(2(k+1)2^{-r}\).
If there are no remaining rows, (4) alone bounds the whole trace.

For any other address choose for each remaining row \(h\) a pair \(i_h,j_h\le r\) whose group labels there coincide and whose bits differ at the address.
Otherwise the row partition would refine the two nonempty bit classes and hence equal that partition.
Use \(\lambda_h=\gamma_{i_h,h}/\gamma_{j_h,h}\) in the ordered products
\[
      X=\prod_h(A_{i_h}-\lambda_h A_{j_h}),\qquad
      Y=\prod_h(B_{i_h}-\lambda_h B_{j_h}).
\]
Each remaining row has its own vanishing factor in \(X\), so diagonality gives \(X=XE_*\).
Consequently \(\|XQ\|_2\le 2^k\|E_*Q\|_2\).
Expanding the products gives \(\|(X-Y)Q\|_2\le 2^k e^{-t}\) by (1), hence \(\|YQ\|_2\le C_k e^{-t/7}\) by (4).

Let \(E\) be the sum of all addresses where the bits differ for every chosen pair.
On each such address all factors of \(Y\) are functions of \(U_a\), with moduli of the form \(|U_a-\lambda|\) for unit scalars \(\lambda\).
Outside a union of arcs of normalized length at most \(ks\), the product has modulus greater than \(s^k\).
By (3),
\[
      \|EQ\|_2^2\le ks+C_k s^{-2k}e^{-2t/7}
              \le C'_k e^{-2t/(7(2k+1))}
\]
on taking \(s=e^{-2t/(7(2k+1))}\).
At most \(r^{2k}\) choices of pairs suffice, since each phase ratio is fixed by the row and its pair.
The corresponding projections cover all addresses outside the set put aside.
Sum \(\varphi(EQ)=\|EQ\|_2^2\) and take \(r=\min(d,1+\lfloor t\rfloor)\).
Now \(2^{-r}\le 1/D+2^{-t}\), which gives (2) including its integrated form.

## Consequence for the finite systems

For the explicit [C1108 parameters](../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) and [repetitions](../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences), the padded address count satisfies \(D\ge n\ge n_0=R S s^{21}\), so \(P/D\rightarrow0\).
Here the bit count \(d\) of this test is \(\log_2 D\), independent of the dimension parameter named \(d\) in C1108.
Even at fixed order \(k\) with the summed trace restored, \(Pk b_{k,D}(cP)\rightarrow0\) for every fixed \(c>0\).
The cost remains bounded after integrating to depth \(O(P)\), even if the group and the selected subspace change at each accuracy.
Thus no portion satisfying (1) can carry the required trace at exponential precision through these binary instructions.
This excludes direct substitution by unitary integral moves with arbitrary commuting phases even with a separate long period at each scale.
It gives no estimate when only a final residual is small, when the comparison cannot test the indicated products, or when nonunitary integral equations implement the moves indirectly.
Those cases and both general torsion-free assertions remain open here.

## A test of length two

The main researcher extended the test to products of at most two of the powered commutators and their adjoints, uniformly in \(k\).
Take the first \(r\) bit positions.
Eliminate a row with noncommuting labels by \(A_i A_j-A_j A_i\), which vanishes for the ideal matrices.
In a commuting row with at least three labels choose two distinct nonidentity labels, since the first one is the identity.
Use
\[
  (A_i-I)(A_j^*-I)-(A_j-I)(A_i^*-I).
\]
Its ideal value is zero and on the chosen row its modulus is that of the product of the three pairwise differences.
Thus (4) still holds with \(C_k\le C\sqrt{k}\).

In the remaining rows \(A_i-I\) is a linear combination of the identity and at most one other group element per row.
The column vectors of scalar coefficients therefore have rank at most \(2k\).
Choose a maximal absolute minor of full rank and take those bit positions as basis.
Every other column is a combination with multipliers of modulus at most one by Cramer's rule.
The corresponding ideal \(B_i-q\) has value \(b_i(U_a-p_a)\) on an address, where \(b_i\) is the indicator that bit \(i\) differs from bit one.
At each nonbasis position compare its bit with the same linear combination of the basis bits.
Prefixes whose errors are all below \(1/2\) give at most \(2^{2k+1}\) possibilities, including the first bit.
On any other prefix one error has modulus at least \(1/2\).
Use the norm of the ideal linear residual on \(Q\), bounded by \(C k^{3/2} e^{-t/7}\) per position, and the Haar arc bound for \(U_a\) once for all failing addresses.
Taking \(r=\min(d,2k+1+\lfloor t\rfloor)\) gives a bound of order
\(2^{2k+1}/D+C(1+k)^3(1+k+t)e^{-2t/21}\).
The exponential rate no longer depends on the number of rows.
