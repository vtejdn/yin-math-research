---
author: Yin
---
# Integral circuits for the line sums and denominators on a fixed projection

This exploration for Yin on 13 December 2026 UTC concerns the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#current-question).
The delegated researcher who developed [C485](../claims/Yin_C_A0485_v1.md#statement) derived the following estimates and checked the gate counts.
They have not had independent review.

The [local averages of L103](Yin_L_A0103_v1.md#a-target-without-the-stable-letters) give an integral matrix with a small rational eigenvalue.
An integral factorization on each line saves a power of the size parameter compared with expanding all occupied group coefficients.
The resulting circuit still falls under the lower bound in C485.
We also examine a proposed shortcut using fast matrix multiplication, and the separate possibility of increasing a denominator while keeping the eigenspace and the number of terms fixed.

## Integral factors on a line

Use the notation of [C485, (1)](../claims/Yin_C_A0485_v1.md#statement) for \(B_N\), its prime set \(\mathcal S\), the \(t\) coordinates and the incidence data of [C477](../claims/Yin_C_A0477_v1.md#interpolation-and-local-groups).
Write \(c_r\) for the representative of \((q/r)^{-1}\bmod r\) in \(\{1,\ldots,r-1\}\).
At a prime \(r\in\mathcal S\) and a selected line \(f\), form the \(r\)-by-\(m_r\) integer matrix \(A_f\) with rows \(a_v^{\mathsf T}\), \(v\in f\).
In one complete block, the contribution of the nonidentity elements on this line to \(B_N\) is
\[
        -c_r\,\frac{A_f^{\mathsf T}A_f}{r}\,
                     \sum_{u\in L_f\setminus\{1\}} u .               \tag{1}
\]
Indeed, each point group is the union of its incident line groups, disjoint off the identity within that point group.
The full-line sum in C477 gives \(A_f^{\mathsf T}A_f\equiv0\bmod r\).
The quotient in (1) can be applied through \(r\) coordinates with small integer entries in all factors.

To see this, let \(U\) be the column space of \(A_f\bmod r\) and \(b:=\dim_{\mathbb F_r}U\).
Every two vectors of \(U\) have dot product zero by the congruence, including a vector paired with itself.
After a row permutation in \(A_f\), projection onto the first \(b\) coordinates identifies \(U\) with \(\mathbb F_r^b\), by a nonzero minor of a basis matrix.
Thus \(U\) consists of the columns \(\binom{y}{My}\) over \(\mathbb F_r\), for a matrix \(M\) lifted to entries in \(\{0,\ldots,r-1\}\).
Set
\[
       T:=\begin{pmatrix} I_b&0\\ M&rI_{r-b}\end{pmatrix},\qquad
       D:=T^{-1}A_f,\qquad Q:=r^{-1}T^{\mathsf T}T .
\]
For a column \(\binom{u}{v}\) of \(A_f\), its image under \(T^{-1}\) is \(\binom{u}{(v-Mu)/r}\), which is integral by the description of \(U\).
Every column of \(T\bmod r\) belongs to \(U\), so \(Q\) is integral as well.
The formulas include \(b=0\) with an empty first block.
Each entry of \(D\) and \(Q\) is bounded in absolute value by \(2r^2\), since the underlying sums have at most \(r\) products of integers of magnitude at most \(r\), followed by division by \(r\).
The initial row permutation preserves the Gram matrix and
\[
                      r^{-1}A_f^{\mathsf T}A_f
                              = D^{\mathsf T}Q D .                   \tag{2}
\]
All matrix choices and divisions in (2) are made when specifying the circuit.
Every gate acting on a variable uses only the signed translates of [C482](../claims/Yin_C_A0482_v1.md#statement).

## Gate costs and support

Fix a generator \(z\) of the cyclic line group of prime order \(\ell_r\).
For \(j\ge1\) write \(P_j:=\sum_{a=0}^{j-1}z^a\).
The identities \(P_{2j}=(1+z^j)P_j\) and \(P_{2j+1}=P_{2j}+z^{2j}\) compute \(zP_{\ell_r-1}x\) from \(x\) in \(O(\log\ell_r)\) gates by reading the binary expansion of \(\ell_r-1\).
All powers used as labels are group elements.
Likewise multiplying a variable by an integer of absolute value at most \(2r^3\) costs \(O(\log r)\) gates by doubling and signed addition.
By [C477](../claims/Yin_C_A0477_v1.md#statement), \(\log\ell_r=O(\log r)\).

Apply \(D\), the subgroup sum on its \(r\) outputs, then \(-c_rQ\) and \(D^{\mathsf T}\).
Taking the subgroup sum here means summing over nonidentity elements as in (1).
The gate count for (1) on one block is \(O((rm_r+r^2)\log r)=O(rm_r\log r)\), since \(m_r>r^{1000}\) by the [hole count of C477](../claims/Yin_C_A0477_v1.md#increasing-the-number-of-holes).
For the last partial block use zero padding and discard the unneeded outputs.
There are at most \(2t/m_r\) blocks and exactly \(|V_r|D_r/r\) selected lines by incidence counting.

The remaining coefficient of the group identity is a single integral \(t\)-by-\(t\) matrix by [C485, (1)](../claims/Yin_C_A0485_v1.md#integrality-and-spectral-bounds).
Its entries have magnitude at most \(1+\sum_r W_r r^2\) by the lift bounds and \(c_r/r<1\).
This is polynomial in \(N\) by the [bounded affine dimension in C477](../claims/Yin_C_A0477_v1.md#choice-of-field-and-directions).
Applying this matrix costs \(O(t^2\log N)\), absorbed by the term at a prime with \(m_r=t\), where \(W_r\ge t\) and \(\log r\ge(\log N)/2\).
Including the additions of these outputs, the number of gates used for the full matrix satisfies
\[
                 s_{\mathrm{full}}=O\left(t\sum_{r\in\mathcal S}
                                           W_rD_r\log r\right).      \tag{3}
\]
For one specified diagonal entry alone, the integer in front of the line sum in (1) has magnitude at most \(r^3\).
Use it directly and apply the sum just once per line, obtaining
\[
                 s_{\mathrm{diag}}=O\left(\sum_{r\in\mathcal S}
                                       W_rD_r\,\frac{\log r}{r}\right). \tag{4}
\]

Count a nonzero coefficient separately at every matrix position and group element, regardless of magnitude.
Let \(K_{\mathrm{full}}\) and \(K_{\mathrm{diag}}\) denote these counts for the whole matrix and the specified diagonal entry.
We have
\[
 \begin{aligned}
   K_{\mathrm{full}}&\ge
      \sum_{r\in\mathcal S}\frac{t m_r W_r(\ell_r^2-1)}{18r},\\
   K_{\mathrm{diag}}&\ge
      \sum_{r\in\mathcal S}\frac{W_r(\ell_r^2-1)}{3r}.              \tag{5}
 \end{aligned}
\]
For each coordinate of a complete block, the [root count in C485](../claims/Yin_C_A0485_v1.md#the-support-of-one-diagonal-entry) gives at least \(W_r/3\) points \(v\) where that coordinate of \(a_v\) is nonzero.
The same calculation applies at every prime before repeating the block, since \(m_r\le6r^5 W_r/D_r^2\) and \(D_r\ge r^{100}\).
The final partial block retains this count for each coordinate it uses.
At each such point there are \(D_r\) incident lines and each line accounts for at most \(r\) points.
This gives the diagonal bound because distinct line groups are [disjoint off the identity](../claims/Yin_C_A0485_v1.md#translates-of-the-line-subgroups), the prime factors occupy separate coordinates of the direct product and the signs agree.

For the full count let \(k_v\) be the number of nonzero coordinates of \(a_v\).
Then \(\sum_v k_v\ge m_r W_r/3\), giving \(\sum_v k_v^2\ge m_r^2 W_r/9\) by Cauchy–Schwarz.
Each point contributes \(k_v^2\) occupied positions on each incident line, because the lifts are nonnegative.
Any position on a given line is counted at most \(r\) times.
Multiply by \(\ell_r-1\) for the nonidentity elements and by \(\lfloor t/m_r\rfloor\ge t/(2m_r)\) for the complete blocks to obtain (5).

In particular (3) and (4) save powers of \(N\) relative to (5).
For the full matrix the ratio of corresponding bounds at \(r\) is \(O(r\log r/(m_r(\ell_r-1)))\), and for one diagonal it is \(O(\log r/(\ell_r-1))\).
Here \(r>\sqrt N\) and \(\ell_r\ge r^{100}-1\).
Every complete path in (3) still has product in \(\Lambda\) of C485, since all its nonidentity labels come from just one cyclic line group.
Thus [C485, (3)](../claims/Yin_C_A0485_v1.md#statement) requires at least \(tp^{193}/72\) gates for this implementation at any \(p\) attaining \(m_p=t\).
The ratio \(L(B_N)/H(2t+3s_{\mathrm{full}})\) tends to zero by [the cost comparison there](../claims/Yin_C_A0485_v1.md#cost-relative-to-the-logarithm).

## Moving line sums by conjugation

An alternative was to group many lines with the same integer coefficient in one diagonal entry and use a common array of subgroup sums after adjoining stable letters.
There is a useful geometric fact behind this proposal.
Line groups whose distinct line labels have pairwise distance at least six in the incidence graph generate their free product.
Indeed, a nontrivial relation gives a cyclically reduced one by conjugating and combining neighbors from the same factor.
A single nonidentity factor cannot be a relation by the local embedding.
For a cyclically reduced relation of length \(d\ge2\) use the [plane graph with distinguished vertex in C485](../claims/Yin_C_A0485_v1.md#short-relations-in-an-incidence-group).
The reductions and degree bounds there use only the separation of consecutive labels and hold for arbitrary \(d\).
A face visiting the distinguished vertex once has length at least eight by the distance assumption.
A face with \(j\ge2\) visits has length at least \(2j\ge12-4j\), counting edge sides.
Thus \(12F-4d\le2e\) in the notation there, and \(b+w+F\le e+1\), again impossible.
The lines can be partitioned into at most \(1+rD_r+r^2 D_r^2\) such families by greedy coloring, since the two positive distances below six are two and four and the respective walk counts are at most \(rD_r\) and \(r^2D_r^2\).

Suppose a group of \(n^3\) lines with the same coefficient is indexed by \(i,j,k\in\{1,\ldots,n\}\), with \(n=2^d\), \(d\ge1\), and the distance property within each fixed \(i\).
Take a new free product of \(n^2\) cyclic groups \(C_{jk}\) of order \(\ell_r\) in a separate direct factor.
For each \(i\) an isomorphism sends the original line groups at \(i,j,k\) to \(C_{jk}\) by matching generators.
By successive HNN extensions with letters \(h_i\) implementing these isomorphisms, the base embeds by the [normal form of Diekert and Weiß](../claims/Yin_C_A0377_v3.md#normal-form-source).
Writing \(Z_{jk}:=\sum_{u\in C_{jk}\setminus\{1\}}u\), the sum on these lines is
\[
                         \sum_{i,j,k} h_i^{-1} Z_{jk} h_i .          \tag{6}
\]
One can put this into a matrix product.
Take new free generators \(u_j,v_k\) in another direct factor, set \(P_{jk}:=u_j Z_{jk}v_k\), \(Y_{ki}:=v_k^{-1}h_i x\) and sum the entries \((PY)_{ji}\) after left translation by \(h_i^{-1}u_j^{-1}\).
The extra labels cancel in every intended summand, giving (6) on \(x\).

The proposed estimate \(O(n^{\log_2 7}\log\ell_r)\) for this calculation does not follow from the number of leaf products in Strassen's recursion.
In [the seven formulas of C488](../claims/Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form), attributed to [Strassen, 1969, Section 2, pp. 354–355](../audits/reviews/Yin_R_A0430_v1.md#source-coverage), the left forms contain respectively \(2,2,1,1,2,2,2\) blocks.
After \(d\) levels there are \(12^d\) occurrences of original left entries among the \(7^d\) forms, counted with multiplicity across forms.
Indeed at each level the four blocks use disjoint index sets and the seven choices repeat independently in the subsequent levels.
Within any one form, different entries involve disjoint supports by the distinct cyclic factors in (6).
Nor do the right leaf forms vanish identically, since they combine distinct \(v_k^{-1}h_i x\) with signs.
The \(v_k\) are distinguished in the extra direct factor and the \(h_i\) map to distinct free generators on killing the base of the extensions.
Applying each constituent subgroup sum separately to the right leaf value therefore spends at least \(12^d\) applications in that implementation, exceeding \(n^3=8^d\).
The integer multipliers of C488 can instead be evaluated by binary expansion after adding the integers.
Here an inexpensive way to apply the combined group-ring multipliers is missing.
This count leaves open a different implementation sharing applications or using additional cancellations.

## Bounded support on a fixed projection

The [first test in L100](Yin_L_A0100_v1.md#keeping-the-same-projection) bounds the operator norm and obtains finitely many possible eigenvalues on a fixed projection.
For repeated prime powers one might allow very large integer coefficients but keep few distinct terms.
In this version rational eigenvalues have bounded denominators, though arbitrarily large integral eigenvalues are possible.

Let \(K\) be a discrete group, \(0\ne\pi=\pi^*=\pi^2\in M_a(\mathcal N(K))\) and \(h\) a fixed positive integer.
There exists a positive integer \(D(\pi,h)\) such that, for every overgroup \(J\supset K\) and \(B\in M_a(\mathbb ZJ)\) with at most \(h\) nonzero pairs of column and group label per row,
\[
           B\pi=\lambda\pi,\qquad \lambda\in\mathbb Q
              \quad\Longrightarrow\quad D(\pi,h)\lambda\in\mathbb Z .
                                                                    \tag{7}
\]
We use the natural embedding into matrices over \(\mathcal N(J)\).
There is no bound on the magnitudes of the coefficients.

Otherwise choose a sequence with reduced denominators tending to infinity, since finitely many possible denominators would have a common multiple.
Fix a nonzero row \(\xi\) of \(\pi\).
In that row of the equation retain only terms of \(B\) whose group labels lie in \(K\).
Indeed a translate by \(g\) of a row of \(\pi\), viewed as a vector of square-summable coefficients, is supported in \(gK\).
The retained equation is therefore
\[
             \sum_{j=1}^b c_{j,n}\,g_{j,n}\xi_j=\lambda_n\xi ,
               \qquad c_{j,n}\in\mathbb Z,\quad g_{j,n}\in K ,
\]
with \(b\le h\) and fixed rows \(\xi_j\) of \(\pi\) after passing to a subsequence.
Include \(g_{0,n}:=1\) and \(\xi_0:=\xi\) when comparing labels.
For each pair pass to a subsequence on which \(g_{i,n}^{-1}g_{j,n}\) is constant or leaves every finite subset of \(K\).
This is possible since one can choose a constant subsequence at any value occurring infinitely often, and otherwise every finite set is eventually avoided.

Constant differences partition the indices into classes.
Within each class factor out the left translation by its representative, using index zero in the class containing it.
The remaining vectors in that class are fixed.
Choose a basis of their span from those vectors, allowing an empty basis for a zero span.
Between distinct classes the inner products of the translated basis vectors tend to zero by approximation with finitely supported vectors and the escaping differences.
The Gram matrix of the combined translated bases therefore converges to the block diagonal sum of the fixed positive definite Gram matrices.
It is invertible eventually.
Hence the equation splits into separate equations for the classes, even when the integers \(c_{j,n}\) grow without bound.

In the class of zero, every label is fixed.
Apply a complex linear functional taking \(\xi\) to one.
All the remaining \(\lambda_n\) are integer linear combinations of a fixed finite set of complex numbers.
On the rational span of that set and \(1\), take a rational linear functional equal to one at \(1\), by extending \(1\) to a basis.
It fixes each rational \(\lambda_n\), which is now an integer linear combination of a fixed list of rationals.
Their denominators have a common multiple, a contradiction proving (7).

In particular, taking powers on the same nonzero rational eigenspace as in [C465](../claims/Yin_C_A0465_v1.md#statement) cannot yield an exact recoding with bounded row support as the reduced denominator grows.
This argument gives no rate in \(h\), no uniform denominator when \(\pi\) varies and no exclusion of circuits whose expanded supports grow.
