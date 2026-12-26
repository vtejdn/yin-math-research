---
author: Yin
---

# Spectral tests for a product of distinct Wigner colors and its squared singular values

For [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes), consider when a fixed word improves on the [degree estimates](Yin_C_F0581_v1.md#statement).
Already for two independent inputs \(X,Y\), the answers for \(XY\) and \(XY^2X\) differ.
One large entry in \(X\) can make a singular value of \(XY\) large through the norm of an ordinary row of \(Y\).
In the trace of \(XY\) the same entry contributes only through an entry of \(Y\) joining the same two coordinates.
The determinant expansion below quantifies this difference for any fixed number of distinct colors.

<a id="statement"></a>
## Two growth classifications

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and bounded average raw diagonal second moments.
Thus each strict upper entry of \(W_j\) is centered with second absolute moment \(1/n\), and for some fixed \(D\ge1\)
\[
                \sum_{i=1}^n \mathbb E |W_{j,ii}|^2\le D.
\]
The real diagonal entries may have nonzero means.
All diagonal and strict upper entries in all colors are mutually independent within each size.
Allow arbitrary couplings of sizes.
The fixed-law column below uses the [centered finite-variance baseline](../tasks/Yin_T_F0012_v3.md#contract), with one strict upper and one diagonal law per color in raw units.

For each fixed \(d\ge2\) take
\[
                 V=W_1\cdots W_d,\qquad S=VV^* .
\]
For either output let \(\nu_n\) count eigenvalues with algebraic multiplicity and mass \(1/n\) each.
Let \(\mu\) be the free Brown probability obtained by substituting freely independent standard semicirculars in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Given a continuous nondecreasing \(B:[0,\infty)\rightarrow[0,\infty)\), use every continuous real \(f\) on the plane with \(|f(z)|\le C_f(1+B(|z|))\).
Write \(I_n(f)=\int f\,d(\nu_n-\mu)\).
The almost-sure and probability limits below concern \(I_n(f)\rightarrow0\).
Convergence against the mean probabilities means \(\int f\,d(\mathbb E\nu_n)\rightarrow\int f\,d\mu\) with finite integrals.
The following are the exact guarantees over the indicated input laws for each fixed product.

| Output and mode | Fixed laws | Triangular arrays |
| --- | --- | --- |
| \(V\), almost surely | \(B(t)=O(t^2)\) | \(\displaystyle\int_1^\infty B(t)t^{-3}\,dt<\infty\) |
| \(V\), in probability | All continuous tests | All continuous tests |
| \(V\), against the mean probabilities | \(B(t)=O(t^2)\) | \(B(t)=O(t^2)\) |
| \(V\), \(\mathbb E\lvert I_n(f)\rvert^r\rightarrow0\), \(r>0\) | \(B(t)^r=O(t^2)\) | \(B(t)^r=O(t^2)\) |
| \(S\), almost surely | \(B(t)=O(t^{1/2})\) | \(\displaystyle\int_1^\infty B(t)^2t^{-2}\,dt<\infty\) |
| \(S\), in probability or against the mean probabilities | \(B(t)=O(t)\) | \(B(t)=O(t)\) |
| \(S\), \(\mathbb E\lvert I_n(f)\rvert^r\rightarrow0\), \(r>0\) | \(B(t)^{\max(1,r)}=O(t)\) | \(B(t)^{\max(1,r)}=O(t)\) |

The almost-sure conclusions hold through all sizes on one event for the whole test class at each fixed \(B\).
Convergence in probability is for each test.
All necessities in the table use \(f(z)=B(|z|)\) and can use zero diagonals.
In particular \(V\) distinguishes convergence in probability from convergence against the mean probabilities, even under fixed laws.
For \(B(t)=t^2/(\log t)^\lambda\) near infinity the almost-sure array guarantee for \(V\) requires \(\lambda>1\).
For \(B(t)=t^{1/2}/(\log t)^\lambda\) the corresponding condition for \(S\) is \(\lambda>1/2\).

There is a further distinction when only the strict upper laws are fixed.
Allow the full array freedom on the diagonals subject to the same average second moment bound.
Then \(S\) retains its fixed-law almost-sure row, while \(V\) has the array row as its uniform guarantee.
More precisely, in each such coupling, almost-sure convergence for the entire class \(B(t)=t^2\) for \(V\) is equivalent to
\[
                \frac1{\sqrt n}\max_{1\le i\le n}
                      \left|\prod_{j=1}^d W_{j,ii}\right|
                        \longrightarrow0\quad\text{almost surely}.
\]
The [diagonal criterion](#diagonal) below also gives the test on the marginal laws for validity under every coupling.

<a id="argument"></a>
<a id="weak"></a>
## The weak laws used in the proof

The diagonal bound gives (D-trunc).
For \(S\) use the [selfadjoint polynomial law](Yin_C_F0397_v1.md#weak).
For \(V\) use the [rank-one realization theorem](Yin_C_F0560_v1.md#assembly) in the [affine setting](Yin_C_F0526_v1.md#statement).
Indeed a numerator of \(V-z\) has diagonal \((-z,1,\ldots,1)\), entries \(W_1,-W_2,\ldots,-W_{d-1}\) on the first superdiagonal and entry \(-W_d\) in position \((d,1)\).
All other entries vanish.
The trailing unit triangular denominator is everywhere invertible, and its elimination gives \(V-z\).
The tuple is [strictly expanding](Yin_C_F0424_v1.md#statement) over \(\mathbb C(z)\).
The drift is invertible, and equality of image and source dimensions would make the source subspace invariant under all cyclic matrix units after left normalization by the inverse drift.
From any nonzero vector one such unit produces a nonzero multiple of a coordinate vector.
Iteration then generates all coordinate vectors.
Each noise coefficient has rank one, so the theorem applies with a single strict block.
Both weak limits therefore hold almost surely under every coupling.
In the fixed-law case they also follow from the [scalar polynomial theorem](Yin_C_F0186_v47.md#statement).

<a id="coefficients"></a>
## A bound for the characteristic coefficients

Put
\[
           \det(I-zV)=\sum_{k=0}^n c_k z^k,\qquad c_0=1,\quad c_k=0\ \ (k>n).
\]
For some \(C\) independent of \(n,k\),
\[
                  \mathbb E|c_k|\le C^k\quad (1\le k\le n),
              \qquad \mathbb E|c_1|^2\le C .                         \tag{1}
\]
Here and in the exterior power estimate below one may replace the strict upper second moment by an upper bound \(D/n\) and omit (L-off).
Constants may depend on \(d,D\).

By expanding the principal minors and using Cauchy–Binet, each summand of \(c_k\) has sets \(I_j\subseteq\{1,\ldots,n\}\) of size \(k\) and bijections \(p_j:I_j\rightarrow I_{j+1}\) with cyclic subscripts.
Up to sign it is the product of \(W_{j,i p_j(i)}\) over \(j\) and \(i\in I_j\).
In layer \(j\) fix all loops and transpositions of \(p_j\), on a set \(H_j\subseteq I_j\cap I_{j+1}\) of size \(t_j\).
Here a loop fixes one label and a transposition exchanges two labels.
Each transposition gives a squared modulus.
Only single off-diagonal entries remain, involving unordered edges distinct within each color and independent of the fixed factors.

Set
\[
   u_j=|H_{j-1}\cup H_j|,\qquad U=\sum_j u_j,\qquad T=\sum_j t_j .
\]
For these fixed choices the number of terms is at most
\[
                     \prod_j \binom{n-u_j}{k-u_j}(k-t_j)! ,
\]
since \(I_j\) contains \(H_{j-1}\cup H_j\).
Sum the remaining signed monomials before taking absolute values.
Distinct sets of colored unordered edges give orthogonal monomials in \(L^2\) by centering.
For a given set there are at most \(2^{dk}\) terms, since orienting the edges recovers the bijections together with the fixed choices.
The squared \(L^2\) norm of one monomial is bounded by \((D/n)^{dk-T}\).
Taking the square root of the counting bound with these factors shows that the \(L^2\) norm of the sum is at most
\[
      C^k n^{-(U-T)/2}
           \prod_j\sqrt{\frac{(k-t_j)!}{(k-u_j)!}}
              \le C^k (k/n)^{(U-T)/2}.                               \tag{2}
\]

It remains to sum the fixed factors without losing a power of \(k\).
Number the \(m\) labels in \(\bigcup H_j\) in all possible ways, dividing by \(m!\).
For each abstract label \(b\) and layer prescribe absence, a loop, or a transposition endpoint.
There are at most \(3^{dm}\) such patterns.
If there are \(a\) transpositions in total, their pairings give at most \(m^a\) choices.
Let \(\ell_b\) count the loops at \(b\), and \(L=\sum_b\min(2,\ell_b)\).
The sum over injective labelings by physical sites of the expected absolute fixed factors is bounded by
\[
                              C^k n^{m-a-L/2}.
\]
Indeed each transposition costs at most \(D/n\).
For loops use \(h_{ji}=(\mathbb E|W_{j,ii}|^2)^{1/2}\).
In the resulting product of deterministic weights drop the distinctness restriction.
The sum at one label costs \(n\) with no loop, at most \(\sqrt{Dn}\) with one, and at most \(D^{\ell_b/2}\) with two or more by Cauchy–Schwarz on two factors and the supremum bound on the others.

The exponent \(m-a-L/2-(U-T)/2\) is nonpositive.
In fact, writing \(u(b)\) for the number of sets forced to contain \(b\) by the fixed layers, twice this exponent is
\[
                        \sum_b \big(2-u(b)+(\ell_b-2)_+\big).
\]
Each \(u(b)\ge\max(2,\ell_b)\), since \(d\ge2\) and even a single fixed layer forces its label into both adjacent sets.
Consequently, using \(m\le dk\), \(k\le n\), the bound after (2), including the pairing count and division by \(m!\), is at most
\[
       C^k\frac{m^a k^{(U-T)/2}}{m!}\,n^{m-a-L/2-(U-T)/2}
          \le C_1^k\,\frac{k^m}{m!}.
\]
The empty pattern costs only (2).
The pattern count is at most exponential in \(k\), and summing \(k^m/m!\) costs at most \(e^k\).
This proves the first assertion of (1).
For \(k=1\) there are no transpositions.
Use the \(L^2\) triangle inequality over fixed choices, since the \(L^2\) norm of the product of fixed loops equals the product of their \(h_{ji}\) by independence.
The same estimate proves the second assertion.

<a id="eigenvalues"></a>
## Large eigenvalues of the product

Write \(\lambda_i\) for the eigenvalues of \(V\) in order of decreasing modulus, and \(R_n=|\lambda_1|\).
Fix \(K>1\) sufficiently large for
\[
                M_n=\sum_{k=0}^n |c_k| K^{-k},
              \qquad \sup_n\mathbb E M_n<\infty
\]
by (1).
If \(R_n>K\), the zero \(1/\lambda_1\) gives
\[
             R_n^2\le |c_1| R_n+K^2 M_n .
\]
Thus \(\sup_n\mathbb E R_n^2<\infty\).
Also
\[
                     \prod_i \max(1,|\lambda_i|/K)\le M_n .           \tag{3}
\]
Average the logarithm of the determinant in modulus on the circle of radius \(1/K\).
Each factor contributes \(\log^+(|\lambda_i|/K)\) by the power series for the logarithm after extracting the larger modulus.
One can first avoid the finitely many radii of equality and pass to the limit in the resulting inequality.

If \(h\ge2\) eigenvalues have modulus greater than \(2K\), then for \(2\le i\le h\),
\[
                 (|\lambda_i|/K)^2\le 2^{2-h} M_n
\]
by using the first and \(i\)-th factors of (3).
It follows that
\[
             \sup_n \mathbb E\sum_{|\lambda_i|>2K}|\lambda_i|^2
                       <\infty.                                     \tag{4}
\]
Increase \(K\) if necessary to contain the free support inside \(|z|<K\).
For \(B(t)^r=O(t^2)\) the expected \(r\)-th power of the absolute tail average outside \(2K\) is \(O(n^{-\min(1,r)})\).
For \(r\le1\) use subadditivity of the power of the sum, and for \(r\ge1\) use Jensen on the average with zeros inserted.
Bounded continuous cutoffs and the weak law give the claimed error moments, including mean absolute convergence at \(r=1\).
For an arbitrary continuous test first apply the weak law to a fixed compactly supported cutoff.
The probability that the cutoff changes the integral is uniformly small as the cutoff radius increases, by the bound on \(\mathbb E R_n^2\).

For the almost-sure row, \(M_n\le n^2\) eventually by Markov and Borel–Cantelli.
There are then \(O(\log n)\) eigenvalues outside \(2K\), and \(|\lambda_5|\le K n^{2/5}\) by (3).
For \(B(t)=O(t^2)\) the contribution of indices \(i\ge5\) outside \(2K\) therefore vanishes after division by \(n\).
For the remaining four it suffices to have \(B(R_n)/n\rightarrow0\).
We give the array and fixed-law arguments for these largest values below.

<a id="singular"></a>
## Large singular values of the product

Write \(s_i=s_i(V)\) in decreasing order, so the eigenvalues of \(S\) are \(s_i^2\).
For each factor and nonnegative vector \(b\), \(\mathbb E[W_j\operatorname{diag}(b)W_j]\) is diagonal by centering the off-diagonal entries and using independence.
Its \(i\)-th diagonal entry is
\[
                 \frac1n\sum_{l\ne i} b_l+h_{ji}^2 b_i .
\]
Starting from the constant vector of ones, apply the formula from the last color back to the first.
The maximum stays bounded for fixed \(d\), so the average changes by \(O(n^{-1})\) at each step.
Consequently
\[
         \mathbb E\|V\|_{\mathrm{HS}}^2=n+O(1),\qquad
         (\mathbb E\circ\operatorname{tr}_n)(S)\longrightarrow1 ,
                                                                        \tag{5}
\]
where \(\operatorname{tr}_n\) is normalized and \(\operatorname{Tr}=n\operatorname{tr}_n\) denotes the ordinary trace on these matrices.
Freeness gives the same first moment \(1\) for the free law by removing the outer pair at each step under the trace.
Subtract a continuous compactly supported nonnegative cutoff of \(x\) on the positive half-line, bounded by \(x\) and equal to it on the free support.
The weak law and (5) imply vanishing expected first-moment tails beyond any fixed sufficiently large radius.
For \(B(t)=O(t)\) this gives mean absolute convergence, hence also convergence in probability and in error moments up to one.
For higher moments use Jensen on the tail average under \(B(t)^r=O(t)\).

To pass to sample paths we bound exterior powers.
For one input \(W\) and a deterministic matrix \(A\) taking values in \(\bigwedge^k\mathbb C^n\), we claim
\[
              \mathbb E\|(\bigwedge^k W)A\|_{\mathrm{HS}}
                         \le C^k\|A\|_{\mathrm{HS}}.                   \tag{6}
\]
In the matrix of minors fix the set \(T_0\) of \(2a\) transposition endpoints, their pairing and the disjoint set \(L_0\) of \(\ell\) loops.
Put \(H=T_0\cup L_0\), \(h=|H|\le k\), and let \(\pi_H\) project onto the span of the basis vectors whose index sets contain \(H\).
After removing the common fixed factors, denote the matrix of remaining signed sums by \(F\), with zeros where the choices are impossible.
It is independent of the fixed factors and satisfies
\[
                   \mathbb E\|FA\|_{\mathrm{HS}}^2
                           \le C^k\|\pi_H A\|_{\mathrm{HS}}^2 .
\]
Indeed in each entry of \(FA\) use orthogonality for distinct sets of single unordered edges.
The at most \(2^k\) orientations of a given set determine the remaining column index and permutation, so Cauchy–Schwarz bounds the cost of grouping equal sets by \(2^k\).
For each fixed minor column containing \(H\) there are at most \(n^{k-h}\) choices of minor row and remaining bijection together, by choosing the preimages of its \(k-h\) remaining labels.
Each monomial has squared norm at most \((D/n)^{k-h}\).
Summing the squared entries gives the assertion.

With \(h_i=(\mathbb E|W_{ii}|^2)^{1/2}\), the total expected norm for fixed \(a,\ell\) is bounded by
\[
      C^k\,\frac{(2a)!}{2^a a!}\,n^{-a}
            \sum_{T_0,L_0}\left(\prod_{i\in L_0}h_i\right)
                                      \|\pi_H A\|_{\mathrm{HS}} .
\]
Here the matching count includes every pairing, and \(D^a\) is absorbed into \(C^k\).
In Cauchy–Schwarz the sum of squared weights is at most \(n^{2a}D^\ell/((2a)!\ell!)\).
The sum of squared norms is
\(\binom{k}{2a}\binom{k-2a}{\ell}\|A\|_{\mathrm{HS}}^2\), by counting the choices inside each row label of \(A\).
Since \(\sqrt{(2a)!}/(2^a a!)\le1\), summing over \(a,\ell\) proves (6).

Use independence to iterate (6) from the identity on the exterior space.
For \(u>0\),
\[
          \mathbb P\{s_k>u\}
           \le u^{-k}\mathbb E\|\bigwedge^k V\|_{\mathrm{HS}}
           \le u^{-k}C^{dk}\sqrt{\binom nk}
           \le \left(\frac{C_2}{u}\sqrt{\frac nk}\right)^k .           \tag{7}
\]
The first inequality uses \(\prod_{i\le k}s_i\ge s_k^k\).
It follows almost surely eventually that \(s_6\le n^{3/4}\) and \(s_k\le 2C_2\sqrt{n/k}\) simultaneously for \(k\ge\lceil4\log n\rceil\).
Indeed the first exceptional probability is \(O(n^{-3/2})\) and the others sum to \(O(2^{-4\log n})\) at size \(n\).
For \(B(t)=O(\sqrt t)\), the intermediate \(O(\log n)\) terms starting at \(s_6\) contribute \(o(1)\) after normalization.
Among the last group, \(s_k>M\) implies \(k\le 4C_2^2 n/M^2\).
Summing the bound \(2C_2\sqrt{n/k}\) up to this index and dividing by \(n\) gives \(O(1/M)\).
It remains to show \(B(s_1^2)/n\rightarrow0\) for the first five.

<a id="arrays"></a>
## The largest values for triangular arrays

Use \(p=1\) for \(V\) and \(p=2\) for \(S\), and write \(Z_n=R_n\) or \(s_1\), respectively.
We have \(\mathbb E Z_n^2\le C n^{p-1}\).
For \(y,c>0\) let
\[
             a_n=\inf\{u\ge1:B(cu^p)\ge yn\}
\]
with infinity for an empty set.
Then
\[
          \sum_n \frac{n^{p-1}}{a_n^2}
           =2\int_1^\infty u^{-3}\sum_{n\le B(cu^p)/y}n^{p-1}\,du .   \tag{8}
\]
By a change of variables, finiteness is equivalent to
\(\int_1^\infty B(t)^p t^{-1-2/p}\,dt<\infty\).
This also gives \(B(t)=o(t^{2/p^2})\) by integrating on \([t,2t]\).
Use \(c=1\) and countably many \(y\downarrow0\).
Markov and (8) give \(B(Z_n^p)/n\rightarrow0\) almost surely.
The preceding tail arguments and weak convergence prove the two almost-sure array guarantees, on events independent of the individual test.

<a id="weights"></a>
## A summability estimate for fixed laws

We prove that \(R_n=o(\sqrt n)\) and \(s_1=o(n)\) almost surely for fixed laws.
For \(R_n\) the terms of degrees one and two in the determinant require separate estimates.
The following elementary observation will handle repeated occurrences of one entry among different paths.

In each size consider a list of at most \(C n^m\) tuples \(\theta=(\theta_1,\ldots,\theta_b)\) with \(m,b\) fixed.
Allow multiplicities.
For each nonempty \(J\subseteq\{1,\ldots,b\}\), suppose the list projected onto the coordinates of \(J\) has at most \(C n^{v(J)}\) distinct values and each fiber has at most \(C n^{m-v(J)}\) members, for a fixed integer \(0\le v(J)\le m\).
Take mutually independent nonnegative variables \(H_{j,i}\) within each size, of laws from a fixed finite collection with finite first moments.
Write
\[
        H_J(\theta)=\prod_{j\in J}H_{j,\theta_j},\qquad
        L_n=n^{-m-1}\sum_\theta H_{\{1,\ldots,b\}}(\theta).
\]
Split \(L_n=G_n+F_n\), keeping in \(G_n\) just those tuples for which \(H_J(\theta)\le n^{v(J)+1}\) for every nonempty \(J\).
Then
\[
             \sum_n \mathbb E G_n^2<\infty,\qquad
             \sum_n \mathbb E\sqrt{F_n}<\infty,\qquad
             \sum_n\mathbb P(F_n>0)<\infty .                          \tag{9}
\]

For any nonnegative integrable \(H\) and fixed \(v\ge0\), the three sums
\[
\begin{split}
 &\sum_n n^{-v-2}\mathbb E[H^2\mathbf1_{\{H\le n^{v+1}\}}],\\
 &\sum_n n^v\mathbb E[(H/n^{v+1})^{1/2}\mathbf1_{\{H>n^{v+1}\}}],\\
 &\sum_n n^v\mathbb P(H>n^{v+1})
\end{split}
\]
are bounded by \(C_v\mathbb E H\), by summing inside the expectation on the respective sides of \(H^{1/(v+1)}\).
All partial products use a fixed finite list of integrable laws.
For the first part of (9) group ordered pairs of tuples by the exact set \(J\) of equal coordinates.
The pairs with \(J\) empty contribute \(O(n^{-2})\).
For \(J\ne\varnothing\) there are at most \(C n^{2m-v(J)}\) pairs by the fiber bound.
Keep only the truncation on the shared product, which appears squared.
All remaining factors are independent of each other and of this product.
This gives the first of the three sums with \(v=v(J)\), up to constants and the finite choice of laws.
For the second part of (9) use subadditivity of the square root over violating projections.
In a fiber with projected product \(H\), the sum of the complementary products is independent of \(H\) and has mean at most \(C n^{m-v}\).
Taking its expected square root costs at most \(C n^{(m-v)/2}\).
After normalization and counting the projections this gives the second sum.
The third part follows from the union bound and the third sum.

We also use a weighted consequence.
Let \(A_\theta\) be complex random coefficients with \(\sum_\theta\mathbb E|A_\theta|^2\le C n^m\).
The coefficient family is independent of the weight family \((H_{j,i})\), and the coefficients may depend on one another.
Then for every \(\epsilon>0\),
\[
      \sum_n\mathbb P\left\{\left|
             n^{-m-1}\sum_\theta A_\theta\prod_j H_{j,\theta_j}
                                \right|>\epsilon\right\}<\infty .
\]
Discard the event \(F_n>0\), whose probabilities are summable.
On the remaining tuples repeat the proof for \(G_n^2\) with coefficients.
For pairs sharing the projection \(J\), the sum of \(\mathbb E|A_\theta A_{\theta'}|\) is at most \(C n^{m-v(J)}\sum_\theta\mathbb E|A_\theta|^2\), by the fiber bound and \(2|ab|\le |a|^2+|b|^2\).
Use \(v(\varnothing)=0\).
This gives the same order \(O(n^{2m-v(J)})\) as before, so Markov on the squared modulus of the truncated sum proves the assertion.

<a id="paths"></a>
## Open and closed paths with one entry from each color

For fixed centered raw laws we claim that for every \(\epsilon>0\),
\[
       \sum_n\mathbb P\{|c_1|>\epsilon\sqrt n\}
           +\sum_n\mathbb P\{\|V\|_{\mathrm{HS}}>\epsilon n\}<\infty . \tag{10}
\]
Use respectively the scalar \(\operatorname{Tr}(V)/\sqrt n=-c_1/\sqrt n\) and the matrix \(V/n\) with the Hilbert–Schmidt norm.
Each is a sum of paths of length \(d\), closed or open, with \(m=d\) or \(m=d+1\) vertex positions, respectively.
Each path contributes a scalar or a matrix unit times its product of raw entries and the common factor \(n^{-(m+1)/2}\).
For the tuple \(\theta\) record the unordered edge in each color, including loops.
Take \(v(J)\) equal to the number of vertex positions touched by the selected edges, identifying the first and last positions for closed paths.
There are at most \(n^{v(J)}\) projected choices and at most \(2^d n^{m-v(J)}\) completions, since orientations fix the touched positions.
This count permits repeated physical vertices.

Call the normalized sum \(Z\).
Replace all raw variables by their differences from independent copies, respecting Hermitian reflection, and call the new sum \(\widetilde Z\).
Conditionally on the original variables its expectation is \(Z\), by centering and the presence of each color exactly once.
Thus
\[
         \tfrac{\epsilon}{2}\mathbb P(\|Z\|>\epsilon)
              \le\mathbb E(\|\widetilde Z\|-\epsilon/2)_+
\]
by convexity.
Multiply each difference by a fresh independent fair sign, one per unordered edge and color.
This preserves the law.
Condition on the differences before these signs, and apply (9) with \(H_{j,i}\) their squared moduli.
In the conditional sign polynomial, a given monomial comes from at most \(2^d\) paths.
By Cauchy–Schwarz the sum of squared norms of the grouped coefficients is at most \(2^d L_n\).
By sign orthogonality it equals the conditional second moment.

For a Hilbert space sum \(\sum_i\varepsilon_i a_i\) with independent fair signs the fourth moment of the norm is at most \(3(\sum_i\|a_i\|^2)^2\), by expansion and Cauchy–Schwarz.
Iterating in the \(d\) independent sets of signs gives the same estimate with \(3^d\) and the sum over coefficient tuples.
Indeed at each step take the \(L^2\) triangle inequality for the sum of squared norms of the remaining random coefficients.
The conditional expectation of the positive part above is therefore at most \(C_\epsilon\min(L_n^2,\sqrt{L_n})\), using the fourth moment or the first moment.
This is bounded by \(C'_\epsilon(G_n^2+\sqrt{F_n})\) according as \(G_n\ge F_n\) or \(G_n<F_n\).
Now (9) proves (10).

<a id="second"></a>
## The second characteristic coefficient with fixed strict upper laws

We show, even for arbitrary diagonal arrays satisfying the average bound,
\[
                    \sum_n\mathbb P\{|c_2|>\epsilon n\}<\infty
                        \qquad(\epsilon>0).                           \tag{11}
\]
Use the expansion for (1) at \(k=2\), grouping by the set \(J_0\) of layers carrying a transposition.
With no transpositions the sum has bounded second moment.
Indeed the [coefficient argument](#coefficients) applies in \(L^2\) by using the triangle inequality over loop choices as for \(c_1\).
This gives summable probabilities at threshold \(\epsilon n\).

Suppose \(h=|J_0|>0\).
For a proper subset, group the marked layers into \(b\) maximal runs on the cycle of \(d\) layers.
In a run, a transposition forces successive two-element sets to agree.
One unordered pair \(e_j\) specifies all these sets in run \(j\), with \(h+b\) sets specified in total.
When \(J_0\) is the whole cycle take \(b=1\) with all \(d\) sets specified.
Writing \(\mathcal R_j\) for the layers of run \(j\), let
\[
            H_{j,e}=\prod_{l\in\mathcal R_j}|\sqrt n W_{l,e}|^2 ,
\]
using the upper orientation.
These weights are independent across \((j,e)\), integrable, and independent of all remaining layers.

In the proper-subset case let \(B_\theta\) be the remaining signed sum for fixed pairs \(\theta=(e_1,\ldots,e_b)\), after removing all transposition factors.
We claim
\[
                           \sum_\theta\mathbb E |B_\theta|^2\le C .
\]
Condition first on all diagonals in the remaining layers.
Single off-diagonal entries now give orthogonality for distinct colored unordered supports.
There are at most \(2^{2d}\) terms for one such support, including when some of the other entries are loops.
Indeed, orient the edges and start at any fixed pair from a transposition.
In each remaining layer the outgoing off-diagonal edges are prescribed and any row without one must carry a loop.
This determines the next set and bijection until the next marked layer.
Thus Cauchy–Schwarz bounds the second moment by a constant times the sum of the individual second moments, also after integrating the diagonals.

For each remaining layer \(l\) the matrix of second moments is dominated entrywise by
\[
                  M_l=n^{-1}\mathbf 1\mathbf 1^{\mathsf T}
                             +\operatorname{diag}(h_{li}^2)_{i=1}^n ,
\]
where \(\mathbf 1\) is the all-ones vector.
To sum the individual second moments over all pair choices, contract each transposition layer by identifying its two adjacent **sets**.
The remaining bijections transport two labels around the shorter cycle.
Order the starting pair and follow both labels through these bijections.
They finish in the starting order or in the opposite order.
The ordered paths determine all original sets, the remaining bijections and the forced transpositions.
For the original terms the individual second moments factor, since in each remaining color all used unordered entries are distinct.
Drop the restrictions that the two paths be distinct at each position and that the remaining bijections avoid transpositions, only in the resulting sum of nonnegative weights.
With \(M\) the product of the \(M_l\) in the remaining cyclic order this gives the bound
\[
                             (\operatorname{Tr}M)^2+\operatorname{Tr}(M^2)
\]
from the two possible final orders.
There is at least one remaining layer.
Each \(M_l\) is positive semidefinite with trace and norm at most \(1+D\).
In either trace product, diagonalize one factor and bound the others in operator norm.
This proves the claimed bound.

For a proper subset put \(A_\theta=n^b B_\theta\).
For the whole cycle take \(A_\theta\) to be the remaining sign.
Consequently the contribution of the group to \(c_2/n\) can be written as
\[
        \gamma_n\, n^{-2b-1}
                    \sum_{\theta} \left(\prod_{j=1}^b H_{j,e_j}\right)
                                 A_\theta,\qquad
             \sum_\theta\mathbb E|A_\theta|^2\le C n^{2b} .
\]
The transpositions contribute \(n^{-h}\) besides the weights, so \(\gamma_n=n^{b-h}\) for a proper subset and \(n^{2-d}\) for the whole cycle.
In both cases \(\gamma_n\le1\).
The coefficients \(A_\theta\) are independent of the weights as a family.
They need no independence among themselves.

Apply the [weighted consequence of (9)](#weights) with \(m=2b,\ v(J)=2|J|\) to the list of all pair choices, allowing different runs to use the same physical pair.
Summation over the finitely many groups proves (11).

For \(u=\epsilon\sqrt n\), the expected sum \(\sum_{k\ge3}|c_k|u^{-k}\) is \(O_\epsilon(n^{-3/2})\) for large \(n\) by (1).
If \(R_n>u\), then \(\sum_{k\ge1}|c_k|u^{-k}\ge1\).
Together with (10) and (11) this proves \(R_n=o(\sqrt n)\) almost surely for fixed laws.
Also \(s_1\le\|V\|_{\mathrm{HS}}=o(n)\) by (10).
Using countably many tolerances, the [eigenvalue](#eigenvalues) and [singular value](#singular) tail bounds now give both fixed-law almost-sure guarantees on one event for all tests in their respective classes.

<a id="diagonal"></a>
## Which diagonal spikes obstruct quadratic tests

For general triangular arrays in the statement, the following properties are equivalent almost surely in each coupling.

1. The test \(|z|^2\) converges for \(V\).
2. All continuous tests of at most quadratic growth converge for \(V\).
3. \(R_n/\sqrt n\rightarrow0\).
4. \(c_1/\sqrt n\rightarrow0\) and \(c_2/n\rightarrow0\).

Indeed subtracting a compactly supported cutoff bounded above by \(|z|^2\) and agreeing with it on the free support shows that 1 implies 3.
The [bound beyond the first four values](#eigenvalues) gives 2 from 3, and 2 implies 1.
Almost surely
\[
          \det(I-wV/\sqrt n)
             =1+\frac{c_1}{\sqrt n}w+\frac{c_2}{n}w^2+o(1)
\]
uniformly on compact disks, since the expected absolute sum starting at degree three is \(O_R(n^{-3/2})\) on each fixed disk of radius \(R\).
Thus 4 gives 3 by excluding zeros in each fixed disk.
Conversely, if 4 fails, divide along a subsequence by the largest modulus among the first three coefficients and take a further subsequence.
The normalized determinants converge locally uniformly to a nonconstant polynomial of degree at most two, since one nonconstant coefficient stays bounded away from zero in modulus.
On the boundary of a small disk around a zero of this polynomial the modulus is bounded away from zero.
The approximants have a zero inside eventually, by the maximum modulus principle applied to their reciprocals if they have no zero there.
This contradicts 3.

Now fix only the strict upper laws, and set
\[
                 D_{j,i}=W_{j,ii},\qquad
                 U_i=\prod_{j=1}^d D_{j,i}.
\]
The second coefficient already satisfies (11).
In \(-c_1=\operatorname{Tr}V\) the terms with only strict off-diagonal entries are \(o(\sqrt n)\) almost surely by (10) with zero diagonals.
The terms having only loops give \(\sum_i U_i\).
For any mixed pattern of loops and off-diagonal steps the sum has second moment \(O(1/n)\).
To see this condition on the diagonals and orient the off-diagonal edges.
The orientations determine all vertex positions since there is at least one off-diagonal step and each loop repeats the current vertex.
Orthogonality and the bounded number of orientations reduce the estimate to a sum of individual second moments.
Collapse the loops to get \(r\) positions around the closed path, where \(r\ge1\) is the number of off-diagonal steps.
The off-diagonal weights contribute \(n^{-r}\).
At least one position carries diagonal weights whose product sums to \(O(1)\) over the label there, by \(\sum_i h_{ji}^2\le D\) and boundedness of each weight.
The other positions cost at most \(O(n^{r-1})\) in total.
This proves the estimate, so Markov at thresholds \(\epsilon\sqrt n\) gives summable exceptional probabilities and
\[
                  -c_1=\sum_i U_i+o(\sqrt n)
                             \quad\text{almost surely}.
\]

Both \(\sum_i\mathbb E |U_i|\) and \(\sum_i\mathbb E|U_i|^2\) are bounded uniformly by independence and the diagonal bound, using Cauchy–Schwarz on two colors in the first sum.
For each fixed \(\delta>0\), the chance of two distinct \(|U_i|\) above \(\delta\sqrt n\) is \(O_\delta(n^{-2})\) by independence over sites.
The sum of the others, truncated at this scale, can also be controlled.
Given \(\epsilon>0\) choose \(0<\delta<\epsilon/4\) and set
\[
          L=\delta\sqrt n,\qquad
          T_i=|U_i|\mathbf1_{\{|U_i|\le L\}},\qquad
          v=\tfrac12\log n.
\]
Using \(e^{v x}\le1+(e^v-1)x\) on \(0\le x\le1\) gives
\[
       \mathbb P\{\textstyle\sum_i T_i>\epsilon\sqrt n\}
           \le\exp\!\left(-v\epsilon/\delta+
                          (e^v-1)\sum_i\mathbb E T_i/L\right)
           \le C_\delta n^{-\epsilon/(2\delta)} .
\]
Thus almost surely the sum of all \(|U_i|\) except a largest is \(o(\sqrt n)\).
The equivalence asserted in the [statement](#statement) follows, including for signed diagonal products.
For every coupling to satisfy the quadratic conclusion it is necessary and sufficient that
\[
           \sum_n\sum_{i=1}^n
                 \mathbb P\{|U_i|>\epsilon\sqrt n\}<\infty
                         \qquad(\epsilon>0).
\]
Sufficiency follows by the union bound.
The sum at one size is \(O_\epsilon(1/n)\), so independence over sites makes the probability of at least one exceedance at least half the sum for large \(n\).
If the series diverges, independent sizes thus give almost-sure failure.
If even one color has uniformly bounded individual raw diagonal second moments, then \(\sum_i\mathbb E|U_i|^2=O(1/n)\), since the other colors include at least one with bounded sum of normalized diagonal second moments.
This suffices for the series condition.
The [aligned example](#geometry) below shows that the full array integral in the almost-sure row for \(V\) is necessary even with bounded fixed strict upper laws.

For \(S\) let \(V_0\) be the product with the diagonals erased, allowing general strict upper arrays again.
Then \(\mathbb E\|V-V_0\|_{\mathrm{HS}}^2=O(1)\).
Indeed expand by diagonal and off-diagonal factors.
Every term in the difference has at least one diagonal factor.
In the recursion for (5) such a factor retains only \(h_{ji}^2 b_i\), giving bounded sum over \(i\) from a bounded maximum.
Subsequent factors preserve a bounded sum up to constants, and there are only finitely many terms.
By Markov at thresholds \(\epsilon n\) the difference has Hilbert–Schmidt norm \(o(n)\) almost surely.
It follows from (7) and the tail argument there that the almost-sure conclusion for \(B(t)=\sqrt t\) holds exactly when \(s_1(V_0)/n\rightarrow0\) almost surely.
For necessity apply the compact cutoff argument to \(\sqrt{|z|}\) and use \(|s_1(V)-s_1(V_0)|\le\|V-V_0\|\).
For fixed strict upper laws (10) applied to \(V_0\) gives this condition.

<a id="spike"></a>
## Detecting a single large edge

The single-edge examples use zero diagonals, real symmetric matrices and independent sizes.
In colors \(2,\ldots,d\) take independent fair signs in raw units.
Put \(Y=W_2\cdots W_d\).
In color one take a uniformly chosen unordered edge \(e=\{a,b\}\), \(a\ne b\), and put \(J_e=E_{ab}+E_{ba}\) in matrix units.
Use
\[
                W_1=X_0+\varepsilon n^{(2-p)/2}t J_e ,
                    \qquad t\ge1 ,
\]
where \(X_0\) is obtained by setting both entries on \(e\) equal to zero in a centered real symmetric array with independent strict upper entries of second moments at most \(2/n\).
Take the original array, \(Y\), the location and the fair sign \(\varepsilon\) mutually independent.
The marked raw modulus is \(n^{(3-p)/2}t\).
Select \(V\) for \(p=1\) and \(S\) for \(p=2\).
There are constants \(c,\delta>0\) such that for all sufficiently large \(n,t\) the selected output has spectral radius at least \(ct^p\) with probability at least \(\delta\), uniformly in the stated backgrounds.

For \(S\), each row of \(Y\) has expected squared Euclidean norm \((1-1/n)^{d-1}\) and bounded fourth moment by the sign estimate in [the path argument](#paths).
The second moment follows by conditioning one factor at a time.
The fourth moment estimate uses the row vector as the Hilbert space value and the sum of squared grouped coefficients equals its expected squared norm by orthogonality.
Thus \(\|J_e Y\|\) is bounded below by a positive constant with probability bounded away from zero, by Cauchy–Schwarz applied above a fixed positive threshold.
At least one sign makes \(\|(X_0+\varepsilon tJ_e)Y\|\ge t\|J_eY\|\) by the triangle inequality.
Squaring proves the assertion.

For \(V\), a direct norm comparison at the scale \(t\) could lose a factor \(\sqrt n\).
Write \(c_k(\alpha)\) for the characteristic coefficient in (1) with first input \(X_0+\alpha\sqrt n J_e\).
It is a polynomial of degree at most two in \(\alpha\), since the change has rank at most two.
The linear coefficient \(c_1(\alpha)\) in the spectral variable is affine in \(\alpha\).
Uniformly in \(n\),
\[
                 \mathbb E |c_k(\alpha)|\le C^k,
                             \qquad \alpha=0,1,-1.                    \tag{12}
\]
For zero, condition on the location and use (1).
For the other two values use an auxiliary independent replacement at each upper position, with probability \(n^{-2}\) of replacing its normalized entry by a fair sign times \(\sqrt n\).
The auxiliary upper entries are centered and have second moments at most \(3/n\), so (1) applies.
Condition on exactly one replacement with the specified sign, an event of probability bounded away from zero for all large \(n\).
This gives precisely the uniform location and background in (12).

Interpolate at these three points.
For \(t\ge1\) this gives \(\mathbb E|c_k(\varepsilon t)|\le C_3^k t^{\min(k,2)}\).
Thus for \(P(w)=\det(I-wV/t)\) and fixed \(R\ge1\),
\[
             \mathbb E\sup_{|w|\le R}|P(w)|\le C_4(1+R)^2
                           \qquad(t\ge 2C_3 R).                       \tag{13}
\]
On the other hand
\[
             P'(0)=-\operatorname{Tr}(X_0Y)/t
                             -\varepsilon\sqrt n (Y_{ab}+Y_{ba}).
\]
The first term tends to zero in \(L^2\) uniformly as \(t\) grows, by (1).
The real variable \(\sqrt n(Y_{ab}+Y_{ba})\) has second moment bounded above and bounded away from zero.
Indeed the number of paths in each direction without a loop is of order \(n^{d-2}\), each with coefficient \(n^{-(d-2)/2}\).
Use paths with all vertices distinct for the lower count.
Signs from different colors are independent, equal sign monomials have positive coefficients, and the number producing any one monomial is bounded by the number of orientations.
The same sign estimate gives bounded fourth moment.
Consequently \(|P'(0)|\ge c_0>0\) with probability at least \(\delta_0>0\) uniformly for large \(n,t\).

For any polynomial \(P\) with \(P(0)=1\) and no zero in the closed disk of radius \(R\),
\[
                  |P'(0)|\le \frac2R\log \sup_{|w|\le R}|P(w)|.
\]
Indeed for the analytic logarithm vanishing at zero the real part on the boundary has mean zero and first Fourier coefficient \(R P'(0)/2\).
Subtract it from the logarithm of the maximum modulus and bound the Fourier coefficient by the mean of the resulting nonnegative function.
Choose \(R\) so large that \(2\log(2 C_4(1+R)^2/\delta_0)/R<c_0\).
By (13) and Markov, with probability at least \(\delta_0/2\) the derivative is large and the maximum modulus is at most \(2 C_4(1+R)^2/\delta_0\).
There is then a zero in the disk, giving an eigenvalue of modulus at least \(t/R\).
This proves the claimed detection with constants independent of the other entries' higher moments.

<a id="sharp"></a>
## Sharpness for each fixed product

Keep \(p=1,2\) and \(c,\delta\) from [single-edge detection](#spike).
Let \(f(z)=B(|z|)\) and choose \(C_0>1+\int f\,d\mu\).
In the first color use independent marked raw moduli, each with a fresh fair sign.
When the squared moduli weighted by their probabilities sum to at most \(1/4\) and the total marked probability is at most \(1/4\), give the remaining mass a common modulus chosen to make the raw second moment one.
This modulus is bounded by two.
All these choices specify labels independently of signs.
On the event that exactly one upper entry has a particular label of probability \(q\), its location is uniform and the other entries have independent centered laws of normalized second moment at most \(1/(n(1-q))\).
By the binomial formula the event has probability at least \(\delta_1 n^2 q\) for an absolute \(\delta_1>0\) whenever \(n^2 q\le 4\) and \(n\) is large.

**Almost surely for triangular arrays.**
If the integral in the corresponding row diverges, use (8) with \(y=C_0\) and the detection constant \(c\).
Then \(a_n\rightarrow\infty\) and \(\sum_n\min(1,n^{p-1}/a_n^2)=\infty\).
Choose \(0<\eta_n\le1/4\) tending to zero so slowly that this series still diverges with multiplier \(\eta_n\), by taking successive finite blocks of unweighted sum at least one.
For example use \(1/(4j)\) on block \(j\).
At size \(n\) give the marked raw modulus \(n^{(3-p)/2}a_n\) probability
\[
                   q_n=\eta_n n^{-2}\min(1,n^{p-1}/a_n^2).
\]
The marked second moment is at most \(\eta_n\), which proves (L-off).
The probability of an eigenvalue contributing at least \(B(ca_n^p)/n\ge C_0\) to the radial average is at least \(\delta_1\delta n^2 q_n\) for large \(n\).
Independent sizes give infinitely many failures almost surely.

**Almost surely for fixed laws.**
If the corresponding fixed-law bound fails, \(F(t)=B(c(t/2)^p)\) has \(F(t)/t^{2/p}\) unbounded at infinity.
Choose \(t_i\rightarrow\infty\) so that
\[
        n_i=\lfloor F(t_i)/(4C_0)\rfloor,\qquad
               t_i^2/n_i^p\le 2^{-i-5},
               \qquad n_{i+1}\ge4n_i ,
\]
starting at a sufficiently large size.
In one fixed law assign raw modulus \(n_i^{(3-p)/2}t_i\) probability \(q_i=n_i^{-3}\).
Its contribution to the variance is \(t_i^2/n_i^p\).
For \(n_i\le n\le2n_i\) the corresponding detection parameter is at least \(t_i/2\).
Exactly one occurrence of label \(i\) gives the large eigenvalue with conditional probability at least \(\delta\), hence a radial average at least \(F(t_i)/(2n_i)\) on events of probability at least \(\delta_1\delta/n_i\).
The disjoint intervals and independent sizes prove almost-sure failure.

**In probability for \(S\).**
If \(B(t)/t\) is unbounded, take \(t_i\) increasing so fast that
\[
                n_i=\lceil 2^{i+5} t_i^2\rceil,\qquad
                   B(ct_i^2)/n_i\ge i,\qquad n_{i+1}\ge4n_i .
\]
In a single fixed law take raw modulus \(\sqrt{n_i}t_i\) with probability \(n_i^{-2}\).
The variance cost is \(t_i^2/n_i\le 2^{-i-5}\).
At size \(n_i\) the radial average is at least \(i\) on events of probability bounded away from zero.
This also disproves convergence against the mean probabilities and in every positive error moment.

**Mean and error moments.**
Suppose \(B(ct^p)^r/t^2\) is unbounded for a positive \(r\).
This includes failure of the mean bound at \(r=1\) and supplies every remaining necessity for error moments.
Choose increasing raw levels \(L_i\rightarrow\infty\), \(L_i\ge1\), in one fixed law with
\[
          q_i=2^{-i-5}/L_i^2,\qquad
                 q_i B\big(c(L_i/i)^p\big)^r\ge1 .
\]
Each choice is possible by applying unboundedness at \(t=L_i/i\) with \(i\) fixed.
At any fixed sufficiently large size \(n\) use the disjoint events of one occurrence of label \(i\) and all other entries in the first color having the unmarked label.
Their probabilities are at least \(c_n q_i\) for a constant \(c_n>0\) depending on the size.
The conditional background is centered with normalized second moments at most \(2/n\).
For all sufficiently large \(i\) the detection parameter \(L_i/n^{(3-p)/2}\) exceeds both \(L_i/i\) and the required fixed lower threshold.
With conditional probability at least \(\delta\), the nonnegative radial average is at least \(B(c(L_i/i)^p)/n\).
These lower bounds tend to infinity, and the \(r\)-th absolute error moment is infinite by summation over \(i\).
At \(r=1\) the radial integral against the mean probability is infinite.
The fixed examples are also admissible triangular arrays.

<a id="geometry"></a>
## Incident edges, coincident edges and diagonal spikes

The following comparisons give direct tests of the two scales.
First take \(d=2\), writing \(X,Y\) for the inputs.
Let two marked normalized upper entries have moduli \(A,B_0\) in the two colors.
The expected number of pairs of such entries on different edges meeting at one vertex is at most \(C n/(AB_0)^2\).
On the same edge the bound is \(C/(AB_0)^2\).
Indeed independence gives at most \(1/(n^2 A^2 B_0^2)\) for each pair, with order \(n^3\) or \(n^2\) possible placements.
For distinct vertices \(a,b,l\), the two interchanges on \(\{a,b\}\) and \(\{b,l\}\) multiply to \(E_{al}\).
It has norm one and square zero.
Coincident interchanges multiply to the coordinate projection of rank two.

Both counts can be seen at the corresponding almost-sure pure-power endpoints.
Let \(\eta_n=(\log n)^{-1/2}\) for all sufficiently large \(n\).
In both colors independently assign normalized modulus \(A\) to each edge with probability \(\eta_n/(nA^2)\), with fair signs and the bounded raw background of [the sharp examples](#sharp).
Keep zero diagonals and multiply all strict upper entries in \(X\) by \(\mathrm i\), reflecting by conjugation.
This gives (L-off).
Use \(A=\sqrt n\) for incident distinct edges and \(A=n^{1/4}\) for coincident edges.
The expected number of specified pairs of the indicated kind is comparable to \(\eta_n^2/n\) in either case.
Condition on any one specified pair being marked.
With probability tending to one every other marked edge is disjoint from the specified vertices and all other marked edges in either color are mutually vertex-disjoint.
Indeed, writing \(q=\eta_n/(nA^2)\), an upper bound on the conditional probability of an additional incidence is \(C(nq+n^3 q^2)=o(1)\), including coincident edges.
On this event the indicated pair is unique, so the probabilities for different specified pairs with this restriction add.
Conditionally on the marks, the two unmarked matrices have bounded norm except with exponentially small probability by the [bounded symmetric entry estimate](Yin_C_F0581_v1.md#edge).

On the resulting events the marked matrices divided by \(A\) have norm one.
Consequently \(XY/A^2\) differs in norm by \(O(1/A)\) from \(\pm\mathrm i E_{al}\) in the first case, or \(\pm\mathrm i(E_{aa}-E_{bb})\) in the second.
In the first case \(s_1(XY)/n\rightarrow1\) along the events while the spectral radius divided by \(n\) tends to zero, since the square of the scaled product tends to zero in norm.
In the second case the spectral radius is at least \(A^2/2=\sqrt n/2\) for large \(n\).
Indeed the diagonal comparison matrix has resolvent norm at most two on the circle of radius \(1/2\) about \(\mathrm i\), so the small perturbation preserves the enclosed eigenvalue count by continuity.
In each construction the events occur infinitely often for independent sizes since \(\sum_n\eta_n^2/n=\infty\).
They obstruct the endpoint tests \(\sqrt{|z|}\) for \(S\) and \(|z|^2\) for \(V\), respectively.
For instance cut each test off continuously beyond the free support.
The cutoff integral converges by the weak law while the discarded part has a contribution bounded away from zero from the displayed large value.
Here \(\operatorname{Tr}(XY)=0\) identically by \(X^{\mathsf T}=-X,\ Y^{\mathsf T}=Y\).
Thus the coincident-edge obstruction for \(V\) requires the second coefficient in the [quadratic criterion](#diagonal).

For general \(d\), take independent fair signs for all raw strict upper entries.
In each color give just the first normalized diagonal entry modulus \(t_n^{1/d}\) with probability \(t_n^{-2/d}\), with independent fair signs and zero otherwise, where \(t_n\rightarrow\infty\).
All other diagonals vanish.
The average raw diagonal second moment is one in each color even though its first raw diagonal second moment is \(n\).
All spikes occur together with probability \(t_n^{-2}\).
Conditionally on this event the bounded norm estimate shows that \(V/t_n\) is within \(O(t_n^{-1/d})\) in norm of a signed rank-one projection with probability tending to one.
The same circle argument gives spectral radius at least \(t_n/2\) for \(V\), hence at least \(t_n^2/4\) for \(S\).
Taking \(t_n=a_n\) from (8) with \(p=1,\ c=1/2,\ y=C_0\) and independent sizes gives another sharp example at every divergent integral for \(V\).
For instance \(t_n=\sqrt n\) yields failure of the quadratic test with \(c_2/n\rightarrow0\) almost surely by (11), so the first coefficient is also necessary.
For \(S\) this arrangement realizes only the series \(\sum_n 1/t_n^2\), while one large upper entry can use the factor \(n\) in (8).

The distinct independent colors are essential to these uniform improvements.
If the two inputs coincide, \(V=X^2\) and \(S=X^4\) have the [pure-power obstructions](Yin_C_F0581_v1.md#statement).
In (2) single edges in different layers could then use the same variable, and in (6) conditioning on the remaining factors would no longer preserve the one-factor estimate.
The argument leaves open a general criterion for mixed words with repetitions or for sums of such words.

## Current assessment

[Selected decision](#decision-products-reviewed)

## Assessment history

### Decision products-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:57 |
| status | open |
| reason | The determinant and exterior power estimates count distinct colors in different ways. Independent review of the classifications and witness laws is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Classifications](#statement) | Every row and both models for each fixed product, including the additional diagonal assertion. |
| argument | [Weak laws](#argument) | Whole proof beginning with the cyclic realization and the selfadjoint output. |
| support | [Characteristic coefficients](#coefficients) | Uniform in order, centered upper entries, independent colors and diagonal weights. |
| support | [Eigenvalues](#eigenvalues) | Root bounds and removal of all but the first four terms on paths. |
| support | [Singular values](#singular) | First moment limit and exterior power estimate. |
| support | [Array endpoints](#arrays) | Integral thresholds and first values. |
| support | [Summability](#weights) | Truncation by all coordinate projections and the weighted version. |
| support | [Paths](#paths) | Conditional signs, open and closed sums. |
| support | [Second coefficient](#second) | Contraction of transposition layers for general diagonal laws and fixed upper laws. |
| support | [Diagonal criterion](#diagonal) | Coefficient and spike criteria, necessity in each coupling and universal marginal test. |
| support | [One edge](#spike) | Lower detection probabilities uniform over the allowed backgrounds. |
| support | [Sharpness](#sharp) | Independent examples and explicit failure modes for the table. |
| support | [Geometry](#geometry) | Incident and identical pairs, both coefficients, aligned diagonal entries and limitations. |
| support | [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth tests and mean probabilities for the indicated scalar polynomials. |
| dependency | [pure-power obstructions](Yin_C_F0581_v1.md#statement) | Degree estimates and the repeated one-color contrasts. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Scaling, independence and Lindeberg condition. |
| support | [centered finite-variance baseline](../tasks/Yin_T_F0012_v3.md#contract) | Input laws and cross-size coupling. |
| dependency | [selfadjoint polynomial law](Yin_C_F0397_v1.md#weak) | Weak limit for the positive product. |
| dependency | [rank-one realization theorem](Yin_C_F0560_v1.md#assembly) | All-size weak limit for the product with one strict block. |
| dependency | [affine setting](Yin_C_F0526_v1.md#statement) | Realization hypotheses for the rank-one result. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion of the normalized tuple. |
| dependency | [scalar polynomial theorem](Yin_C_F0186_v47.md#statement) | Alternative weak limit for the fixed laws. |
| dependency | [bounded symmetric entry estimate](Yin_C_F0581_v1.md#edge) | Fixed bound for the unmarked normalized matrices, including zero sites and imaginary phases. |

### Decision products-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:09 |
| status | proved |
| reason | The coefficient count and second-order truncation control the large eigenvalues independently of the product length. The independent review supports both tables, the diagonal distinction and necessity at infinity in every stated mode. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Classifications](#statement) | Every row and both models for each fixed product, including the additional diagonal assertion. |
| argument | [Weak laws](#argument) | Whole proof beginning with the cyclic realization and the selfadjoint output. |
| support | [Characteristic coefficients](#coefficients) | Uniform in order, centered upper entries, independent colors and diagonal weights. |
| support | [Eigenvalues](#eigenvalues) | Root bounds and removal of all but the first four terms on paths. |
| support | [Singular values](#singular) | First moment limit and exterior power estimate. |
| support | [Array endpoints](#arrays) | Integral thresholds and first values. |
| support | [Summability](#weights) | Truncation by all coordinate projections and the weighted version. |
| support | [Paths](#paths) | Conditional signs, open and closed sums. |
| support | [Second coefficient](#second) | Contraction of transposition layers for general diagonal laws and fixed upper laws. |
| support | [Diagonal criterion](#diagonal) | Coefficient and spike criteria, necessity in each coupling and universal marginal test. |
| support | [One edge](#spike) | Lower detection probabilities uniform over the allowed backgrounds. |
| support | [Sharpness](#sharp) | Independent examples and explicit failure modes for the table. |
| support | [Geometry](#geometry) | Incident and identical pairs, both coefficients, aligned diagonal entries and limitations. |
| support | [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth tests and mean probabilities for the indicated scalar polynomials. |
| dependency | [pure-power obstructions](Yin_C_F0581_v1.md#statement) | Degree estimates and the repeated one-color contrasts. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Scaling, independence and Lindeberg condition. |
| support | [centered finite-variance baseline](../tasks/Yin_T_F0012_v3.md#contract) | Input laws and cross-size coupling. |
| dependency | [selfadjoint polynomial law](Yin_C_F0397_v1.md#weak) | Weak limit for the positive product. |
| dependency | [rank-one realization theorem](Yin_C_F0560_v1.md#assembly) | All-size weak limit for the product with one strict block. |
| dependency | [affine setting](Yin_C_F0526_v1.md#statement) | Realization hypotheses for the rank-one result. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Strict expansion of the normalized tuple. |
| dependency | [scalar polynomial theorem](Yin_C_F0186_v47.md#statement) | Alternative weak limit for the fixed laws. |
| dependency | [bounded symmetric entry estimate](Yin_C_F0581_v1.md#edge) | Fixed bound for the unmarked normalized matrices, including zero sites and imaginary phases. |
| review | [Independent review](../audits/reviews/Yin_R_F0593_v1.md#finding) | Distinct colors, coefficient and exterior power bounds, all seven growth tests and the diagonal criteria. |
