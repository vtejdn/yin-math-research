---
author: Yin
---

# Positive singular products and the kernel of four sparse differences

<a id="statement"></a>
## Four differences on the leading block of a long chain

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [longer centered example](Yin_C_F0804_v1.md#statement) with \(X=W_1\) and \(Z=W_3-W_4\).
The argument allows any homogeneous \(p=p_n\) with
\[
           0<c_-\le np/\log n\le c_+<\infty
\]
eventually, including \(p=7\log n/(64n)\).
Keep the twenty-five mutually independent real symmetric letters with zero diagonal and independent strict upper entries \(a(M-p)\), where \(M\) is Bernoulli of probability \(p\) and \(a=(np(1-p))^{-1/2}\).
These arrays satisfy (L-off) and (D-trunc) since \(a\rightarrow0\).
Take any coupling across sizes.

In the notation of that example put
\[
\begin{split}
 \Gamma&=\operatorname{col}_{j=1}^4(W_{2j-1}-W_{2j}),\qquad
 A=\begin{pmatrix}0&\Gamma^*\\ \Gamma&I_4\end{pmatrix},\qquad
 Y=\sum_{j=1}^{24} W_j-24 W_{25},\\
 Q&=\begin{pmatrix}
 A&E_0X&0&0\\ 0&I&Y&0\\ 0&0&I&Z\\ 0&0&0&I
 \end{pmatrix},\qquad
 M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
\end{split}
\]
where \(E_0\) inserts the first channel of \(A\), \(D=W_9\), \(B=\operatorname{col}_{j=10}^{17} W_j\) and \(C=[W_{18}\ \cdots\ W_{25}]\).
For a fixed \(t>0\) use the affine realization
\[
        S_t=\operatorname{diag}(I_5,t^{-1/2}I_3),\qquad
        R_t=D-C(S_tQ)^\dagger S_t B .                                  \tag{1}
\]
At the free standard semicirculars the denominator is boundedly invertible by the [four-difference lower bound](Yin_C_F0740_v1.md#pencil).
All the realizations have the same free value, with Brown probability denoted by \(\mu\) and scalar trace on the output channel.
At finite sizes let \(\nu_t\) give weight \(1/n\) per algebraic multiplicity to the eigenvalues of \(R_t\).
Write \(U_\nu(z)=\int\log|z-y|\,d\nu(y)\).

Almost surely the normalized log of the product of the positive squared singular values of \(\Gamma\) tends to the free logarithmic integral in (3) below.
The [kernel](#columns) is supported on at most \(2n^{1-\delta}\) sites for some fixed \(\delta>0\) eventually, and the Moore–Penrose inverses of \(\Gamma,A,Q\) satisfy [polynomial bounds](#local).
At \(p=7\log n/(64n)\) the dimension of \(\ker\Gamma\) is asymptotic to \(n^{1/8}\) almost surely through all sizes, with at most one dimension beyond the isolated coordinates.
These estimates were obtained by a development agent for Yin on 2026-12-27.
They do not themselves give a spectral convergence statement for (1).

<a id="argument"></a>
<a id="volume"></a>
## The volume on the nonzero singular space

For a positive semidefinite matrix let \(\det_+\) be the product of its positive eigenvalues, with empty product one.
We first prove that for some \(\delta>0\), almost surely eventually \(k=\dim\ker\Gamma\le 2n^{1-\delta}\), and almost surely
\[
           \frac1n\log\det_+(\Gamma^*\Gamma)
             \ \longrightarrow\ h=\tau\log(\Gamma(s)^*\Gamma(s)).        \tag{3}
\]
Here \(s\) denotes the free tuple and \(\tau\) its trace.
We use an integer minor to control the product on the exceptional columns.

All letter norms are bounded almost surely eventually by a fixed constant.
We use the [comparison by walk shapes of Bandeira and van Handel](../audits/literature/BvH16/readme.md#yin-walks) at the level of its counting argument.
We give the moment estimate for the actual signed differences since the entries here before comparison are not Gaussian.
Write \(d=\log n,\ q=2p(1-p)\).
For one letter and an independent copy, the difference divided by \(a\) has independent symmetric signs on Bernoulli support of probability \(q\) above the diagonal, with zero elsewhere and symmetric reflection.
Denote this matrix by \(G\).
By Jensen and the trace bound, \(\mathbb E\|W_j\|^{2r}\le a^{2r}\mathbb E\operatorname{Tr}G^{2r}\) for \(r=\lceil d\rceil\).
Compare with the symmetric Gaussian matrix \(H_m\) of order \(m=\lceil nq\rceil+r\) with independent standard real normal entries above its zero diagonal.
A contributing walk pattern has no loops, all its distinct edges occur evenly, and it has \(v\le r+1\) vertices and \(e\ge v-1\) distinct edges.
Counting injective labels in order of first appearance gives a contribution at most
\[
       n^v q^e\le n(nq)^{v-1}
         \le (n/m)m(m-1)\cdots(m-v+1)
\]
to the trace moment of \(G\).
The Gaussian even moments are at least one.
Thus \(\mathbb E\operatorname{Tr}G^{2r}\le n\mathbb E\|H_m\|^{2r}\).
A \(1/4\)-net of at most \(9^m\) real unit vectors controls the norm by twice the maximum absolute quadratic form, each such form Gaussian with variance at most two.
The union bound \(2\cdot9^m e^{-u^2/16}\) for norms above \(u\), integrated above a sufficiently large multiple of \(\sqrt m\), gives \(\mathbb E\|H_m\|^{2r}\le(C_1\sqrt m)^{2r}\) since \(r\le m\).
As \(a\sqrt m\) is bounded, Markov at a sufficiently large fixed norm bound gives summable failure.
All net cardinalities here and below follow by packing disjoint balls of half the mesh around a maximal separated set.

<a id="columns"></a>
### Separating columns with few neighbors

View \(\Gamma/a\) as four stacked signed adjacency matrices, independently supported on graphs of edge probability \(q\).
Rows have indices \((j,i)\), \(1\le j\le4\) and \(1\le i\le n\).
For a column set \(F\) let \(N(F)\) be its neighboring rows and
\[
            \Delta(F)=\sum_{\text{rows }l}(\deg_F(l)-1)^+ ,
\]
where \(\deg_F(l)\) counts the nonzeros in columns \(F\) on row \(l\).
Below all the graph estimates hold eventually almost surely.
Write \(c=c_-\), so \(nq\ge c d\) eventually.
Set \(\rho=c/100\) and \(\delta=\min(c/4,1/4)\).

The set \(B_0\) of columns of degree below \(\rho d\) has size at most \(n^{1-\delta}\).
In fact, for \(s_0=\lfloor n^{1-\delta}\rfloor+1\) fixed columns, the count of their edges to exterior sites is binomial with \(4s_0(n-s_0)\) trials of probability \(q\).
For inclusion in \(B_0\) the count is at most \(\rho d s_0\).
Using the exponential of the negative count in Markov bounds the probability by
\[
         \exp\big(\rho d s_0-4s_0(n-s_0)q(1-e^{-1})\big)
                       \le e^{-2 c d s_0}.
\]
This is summable after the union over at most \((en/s_0)^{s_0}\) choices.
Also every column has degree \(O(d)\) by the upper exponential bound for the binomial count and a union bound.

For some sufficiently small fixed \(\zeta>0\), simultaneously
\[
     \Delta(F)\le (\rho/16)|F|d\qquad(1\le |F|\le\zeta n/d).            \tag{4}
\]
Indeed set \(s=|F|\) in this estimate.
For each fixed \(b>0\) and \(sq\le1\), a binomial \(H\) of parameters \(s,q\) has \(\mathbb E e^{b(H-1)^+}\le 1+C_b(sq)^2\), by summing the terms of order two and higher using \(\binom{s}{j}\le s^j/j!\).
These exterior row counts are independent.
The internal contributions are bounded by twice the internal edge count, binomial with \(4\binom{s}{2}\) trials, independently of those exterior rows.
Hence \(\log\mathbb E e^{b\Delta(F)}\le C'_b s^2d^2/n\).
Take \(b\rho/16>6\), then choose \(\zeta\) so \(sq\le1\) and \(C'_b\zeta<1\).
The bound \(e^{-5sd}\) for failure now suffices after all unions.

Starting with \(B_0\), add any remaining column having at least \(\rho d/2\) nonzeros in the current neighboring rows until this is impossible.
Each addition increases \(\Delta\) by at least \(\rho d/2\).
Consequently (4) stops the construction before the count doubles if \(B_0\ne\varnothing\).
With empty initial set no addition is possible.
Write \(B_*\) for the resulting set, \(L=N(B_*)\), \(I=[n]\setminus B_*\), and
\[
                          H=\Gamma_{L^c,I}.
\]
We have \(|B_*|\le2 n^{1-\delta}\) and \(|L|=O(n^{1-\delta}d)\).
Each column of \(H\) still has at least \(\rho d/2\) nonzeros.

<a id="spread"></a>
### Estimates for a vector supported on a small fraction

For a sufficiently small fixed \(\xi>0\), almost surely eventually, for every \(F\subset I\) of size \(s\le\xi n\) and every real vector \(x\) supported there,
\[
   \#\{i\in F:|x_i|\ge u\}\ge s/2
                \quad\Longrightarrow\quad
                      \|H x\|^2\ge c_1 s u^2                            \tag{5}
\]
with some \(c_1>0\), for all \(u>0\).
For \(s\le\zeta n/d\), count the edges from the indicated large coordinates.
At most \(2\Delta(F)\) of those edges arrive at rows meeting \(F\) more than once.
The others give at least \(\rho d s/8\) separate terms of modulus at least \(a u\), proving (5).

For \(\zeta n/d\le s\le\xi n\), we work on the original first graph at the exterior rows, before any deletion.
Scale to \(u=1\).
For fixed \(F,x\) each exterior row has probability at least a constant \(\omega>0\) of giving modulus at least \(\sqrt{s/(4n)}\).
Indeed the number of hits on the large coordinates has mean at least \(sq/2\), bounded below positively.
It reaches at least half its mean with probability bounded below by the second moment inequality.
Conditional on the support in \(F\), the sum with independent signs then has second moment at least \(a^2sq/4=s/(2n)\) and fourth moment at most three times the squared second moment.
Using half the second moment as the threshold for the squared modulus gives the assertion with threshold \(\sqrt{s/(4n)}\), which we use throughout.

Here are the details for uniformity, following the [two-sample row test](Yin_C_F0416_v1.md#choice).
Assume \(\xi<1/20\).
For a fixed \(F\), if a witness has fewer than \(\omega n/8\) rows passing the threshold, an independent copy of the exterior rows has at least \(\omega n/2\) successes for that witness with conditional probability at least \(1/2\) eventually by independence.
A witness can be selected on the finite sample space.
Interchange each pair of original and copied rows by an independent fair coin.
The joint law is unchanged.
For fixed paired rows, all patterns of success on the two lists are given by at most \(4n\) affine hyperplanes in the \(s\) real coordinates, comparing both signs to the threshold.
Every such pattern is attainable away from the hyperplanes by multiplying the vector by a factor sufficiently close to one from above, retaining all strict failures.
The number of open cells is at most \(\sum_{j\le s}\binom{4n}{j}\) by inserting hyperplanes successively and counting the split regions on the new hyperplane.
For each pattern the difference of the two success counts after the swaps is a sum of independent symmetric variables bounded by one.
A difference of at least \(3\omega n/8\) has probability at most \(e^{-c_2 n}\) by the exponential moment bound \(\cosh u\le e^{u^2/2}\).
Including all choices of \(F\) costs at most \(\exp(C_2 s\log(en/s))\) per \(s\).
Choosing \(\xi\) sufficiently small gives summability, since \(\omega\) only uses the lower degree bound and \(\zeta\).
After removing \(L\) at least \(\omega n/16\) successful rows remain.
This proves (5).

<a id="tail"></a>
### The part beyond the largest coordinates

Let \(x\) be any real column on \(I\) and let \(u_1\ge u_2\ge\cdots\) be the decreasing absolute values of its coordinates.
Put \(r=\|H x\|\), \(f(s)=(\sum_{j>s} u_j^2)^{1/2}\) and \(m=\lfloor\xi n\rfloor\).
By (5) on the first \(s\) coordinates in this order and the operator norm bound on \(H\),
\[
         \sqrt s\, u_{\lceil s/2\rceil}\le C_3(r+f(s)),\qquad
          f(\lfloor s/2\rfloor)\le C_4(r+f(s))
                                      \quad(1\le s\le m).              \tag{6}
\]
We claim \(f(m)\le C_5 r\) simultaneously for all \(x\), almost surely eventually.
We take a net of bounded images from the first \(m\) columns, so no bound on the possibly much larger input coefficients is needed.

Indeed, if \(r<\epsilon f(m)\), \(0<\epsilon<1\), let \(F\) be the first \(m\) sites in the ordering, and normalize the tail \(v=x_{I\setminus F}/f(m)\) to norm one, extending by zero.
Then
\[
  \|v\|_\infty\le C_6/\sqrt n,\qquad
     \|Hv+w\|<\epsilon,\quad
          w\in\operatorname{ran} H_{:,F},\quad \|w\|\le C_7 ,
\]
where the first inequality is (6) and the last bound follows from the middle one and the operator norm.
Take all choices of \(B_*,L,F\) of the stated sizes, without keeping any conditions on their selection.
For fixed choices, expose the entries touching \(F\) in all four matrices.
The real range for \(w\) has dimension at most \(m\) and is fixed.
Take a net of mesh \(\epsilon/C_8\) within the deterministic allowed vectors \(v\), where \(C_8\ge1\) bounds \(\|\Gamma\|\), and a net of mesh \(\epsilon\) in the indicated ball for \(w\).
Use the norm bound only in making the implication to a net pair with \(\|Hv+w\|\le3\epsilon\).
The number of pairs is at most \((C_9/\epsilon)^{n+m}\).

For each fixed pair choose \(J\subset I\setminus F\) of \(\lfloor\alpha n\rfloor\) coordinates with \(|v_j|\ge1/(2\sqrt n)\).
Such a choice is possible for fixed sufficiently small \(0<\alpha<1/20\) by the upper coordinate bound and unit norm.
Expose all further entries except the edges between \(J\) and the sites outside \(J\cup F\cup B_*\), in all four graphs.
At rows outside \(L\) with site outside this same union, the remaining contributions to \(\sqrt n(Hv+w)\) are independent across the rows, including across graphs.
There are at least \(7n/2\) such rows eventually.

For each of those rows the probability of modulus at most \(6\epsilon\) is at most \(C_{10}\epsilon+o(1)\), uniformly in the frozen shift for fixed \(\epsilon\).
In fact the number of hits in \(J\) is at least \(c_3 d\) except with probability \(o(1)\) by the binomial count.
Given the support, the remaining signs have coefficients of absolute value at least \(a/2\).
Change signs to make the coefficients positive.
Use [the signed interval argument of Erdős](../audits/literature/Erd45/readme.md#interval-theorem) after division by \(a/2\), giving absolute coefficients at least one and allowing an interval strictly shorter than two.
In an interval of length \(a/2\) before division the subsets of positive signs giving a sum there form an antichain, since a strict inclusion increases the sum by at least \(a\).
A uniform permutation chain meets at most one element of an antichain, so its fair subset probability is at most the maximum point probability for the fair binomial count, \(O(d^{-1/2})\) by the central binomial bound.
At most \(C_{11}(1+\epsilon/a)\) intervals cover the desired range.
This proves the assertion.

If \(\|Hv+w\|\le3\epsilon\), at most \(n/4\) entries of the scaled vector can exceed \(6\epsilon\).
Thus at least \(3n\) of the independent tests pass.
The number of choices of their rows and of the sets \(B_*,L,F\) is at most \(e^{C_{12} n}\).
Together with the net bound this gives failure probability at most
\[
       e^{C_{12} n}(C_9/\epsilon)^{n+m}
                              (2C_{10}\epsilon)^{3n}
\]
for large \(n\), on the earlier norm and support estimates.
It is summable for a sufficiently small fixed \(\epsilon\).
This gives the claim.

<a id="singular"></a>
### From the order statistics to the product

For the singular values in increasing order we now have
\[
          s_j(H)\ge c_4 (j/n)^{C_{13}},\qquad 1\le j\le |I| .           \tag{7}
\]
Indeed in the real span of the first \(j\) right singular vectors choose a unit vector of maximum absolute coordinate at most \(1/\sqrt j\).
One obtains it by normalizing a vertex of the intersection of this space with the unit coordinate cube.
At least \(j\) coordinates must be saturated there, since otherwise there would be a nonzero direction in the space vanishing on them and both small displacements would stay in the cube.
For this vector \(f(\lfloor j/2\rfloor)\ge1/\sqrt2\).
Start with \(f(m)\le C_5 r\) and iterate (6) until the index is at most \(\lfloor j/2\rfloor\), using at most \(C_{14}\log(2n/j)\) steps.
Since \(r\le s_j(H)\) this proves (7).
Real singular bases suffice for the complex matrix norm and singular values of this real matrix.

The absolute values of the original stack have the [weak singular limit](Yin_C_F0477_v1.md#arrays).
Padding \(H\) by zeros changes \(o(n)\) rows and columns, so the same weak convergence holds for \(H\), by interlacing and \(|I|/n\rightarrow1\).
The norm bound controls the positive logarithms, and (7) gives uniform integrability of the negative logarithms for the unpadded \(H\), since the first \(\lfloor\theta n\rfloor\) losses divided by \(n\) sum to \(O(\theta\log(2/\theta))\) as \(\theta\downarrow0\).
Thus \(n^{-1}\log\det(H^*H)\rightarrow h\).

A vector in \(\ker\Gamma\) vanishes on \(I\) by restricting to the rows outside \(L\) and applying (7).
In particular \(k\le |B_*|\).
With \(V=\Gamma_{:,B_*}\), choose orthonormal coordinates on \((\ker V)^\perp\) in its input.
The Gram determinant on these coordinates followed by the remaining input coordinates on \(I\) equals \(\det_+(\Gamma^*\Gamma)\).
Orthogonally projecting the latter columns away from \(\operatorname{ran} V\) retains every row outside \(L\).
The Gram determinant formula and monotonicity on positive definite matrices therefore give
\[
        \det_+(\Gamma^*\Gamma)
            \ge \det_+(V^*V)\det(H^*H)
            \ge a^{2\operatorname{rank}V}\det(H^*H).
\]
For the last inequality the sum of squared maximal nonzero minors of \(V/a\) is a positive integer, and equals the product of its positive squared singular values by the exterior power formula.
The logarithmic cost is \(O(n^{1-\delta}\log d)=o(n)\).
For the upper bound apply weak convergence to \(\log\max(x,\epsilon)\) on the bounded spectrum of \(\Gamma^*\Gamma\), correcting at the \(k=o(n)\) zeros, then let \(\epsilon\downarrow0\).
This proves (3).

<a id="local"></a>
### A polynomial lower bound even on the positive singular space

The proof also gives a bound for individual positive singular values without a limit in the weight parameter.
In fact, almost surely eventually \(B_*=B_0\) and for a fixed \(C_{15}\),
\[
                 \|\Gamma^\dagger\|+\|A^\dagger\|+\|Q^\dagger\|
                                                      \le n^{C_{15}} .
\]
Work in the union graph of the four mismatch graphs.
Join two vertices of \(B_0\) if their distance in the union graph is at most four.
All components of this graph on \(B_0\) have bounded size eventually.
Indeed, for a fixed integer \(r\), a connected family of \(r\) distinct members is witnessed by a tree of links realized by paths of length at most four.
The union of the paths has \(v\le 4r\) vertices and \(e\ge v-1\) distinct edges.
There are finitely many abstract patterns at this \(r\), and at most \(n^v\) choices of the vertices of each pattern.
The required edges have probability at most \((4q)^e\).
Independently, the \(r\) chosen vertices have low degree into the exterior of all \(v\) vertices with probability at most \(n^{-2cr}\) by the earlier binomial estimate with \(n-v\) exterior sites.
Thus the total probability is \(O_r(n^{1-2cr}(1+\log n)^{4r})\), summable for \(cr>1\).
A larger connected component would contain a connected family of that fixed size.

Also any two distinct columns share at most three rows eventually.
For a fixed pair the number shared is binomial with \(4(n-2)\) trials of probability \(q^2\), since neither of the pair's own sites can give a shared row.
The union bound for at least four is \(O(n^2(nq^2)^4)\), summable.
All the members of \(B_0\) sharing rows with a given exterior column lie in one component, since their pairwise distances are at most four through that column.
Thus each exterior column has only boundedly many entries in \(N(B_0)\), and no first addition in the construction of \(B_*\) is possible eventually.

The columns indexed by different components of \(B_0\) have disjoint row supports.
For each component the integer minor argument bounds the product of its positive singular values below by \(a^r\) for large \(n\), since its size is below \(r\).
The norm bound therefore gives \(\|V^\dagger\|\le C_r a^{-r}\) for \(V=\Gamma_{:,B_*}\).
For \(x\perp\ker\Gamma\), (7) bounds \(\|x_I\|\le n^{C_{16}}\|\Gamma x\|\), by looking at the rows outside \(L\).
Also \(x_{B_*}\perp\ker V\), so
\[
        \|x_{B_*}\|\le\|V^\dagger\|
                          \big(\|\Gamma x\|+\|\Gamma\|\|x_I\|\big).
\]
This proves the assertion for \(\Gamma\).
For \(A\), the second equation determines the last four components given the first, and then the first component perpendicular to \(\ker\Gamma\) is obtained by applying \((\Gamma^*\Gamma)^\dagger\) to a bounded linear combination of the data.
For \(Q\), solve the last three equations first and use \(A^\dagger\) on the remaining compatible data.
Both calculations are on the ranges of the matrices and give solutions orthogonal to the respective kernels, proving the other bounds.

<a id="isolation"></a>
### The size of the kernel at the specified probability

Set \(p=7\log n/(64n)\).
The isolated set \(K_0\) in the four mismatch graphs has size asymptotic to \(n^{1/8}\) almost surely through all sizes.
To see this put \(\pi=(1-q)^{4(n-1)}\) and \(\Lambda=n\pi\sim n^{1/8}\), and write \(J_i\) for the isolation indicator of site \(i\).
For \(m\) distinct sites, the joint centered moment is
\[
    \mathbb E\prod_{i=1}^{m}(J_i-\pi)
       =\pi^m\sum_{S\subseteq[m]}(-1)^{m-|S|}
                                (1-q)^{-4\binom{|S|}{2}}
       =O_m\big(\pi^m q^{\lceil m/2\rceil}\big).
\]
The first equality counts each edge internal to \(S\) only once.
For the second, expand the product over internal pairs of \(1+((1-q)^{-4}-1)\).
The alternating sum cancels every graph whose vertices do not cover all \(m\) sites, and the others have at least \(\lceil m/2\rceil\) edges.

In the expansion of the \(2l\)-th centered moment of \(|K_0|\), group terms with \(v\) distinct vertices, of which \(s\) occur only once.
Each repeated power \((J_i-\pi)^j\) is a bounded multiple of \(J_i-\pi\) plus a constant of order \(O_l(\pi)\), by its two possible values and its expectation.
Using the joint estimate on the remaining distinct factors costs at most \(C_l\Lambda^v q^{\lceil s/2\rceil}\) including the choices of sites.
Since \(v\le l+s/2\) and \(\Lambda q\rightarrow0\), this is \(O_l(\Lambda^l)\).
Markov for any fixed \(l>8\) now gives summability at every fixed relative tolerance.

In fact \(\ker\Gamma\) is the coordinate subspace on \(K_0\) with at most one extra one-dimensional summand eventually almost surely.
For this probability the exterior degree estimate in the component argument improves from \(n^{-2cr}\) to \(n^{-0.8r}\).
Indeed \(4nq/d\rightarrow7/8\), and one may use \(c=7/128\) from the outset and the exponential moment at \(-5\) in place of \(-1\), since \((7/8)(1-e^{-5})-5\rho>0.8\).
The connected family count at \(r=3\) is then summable.
The same count for two disjoint pairs, each linked by a path of length at most four, uses at most two connected components in their union, hence \(e\ge v-2\).
It costs \(O(n^{2-4(0.8)}(1+\log n)^8)\), again summable.
Thus there is at most one nonsingleton component, of size two.
The columns outside \(B_0\) have already been excluded from the kernel.
Distinct remaining components have disjoint row supports.
After deleting the zero columns, a single nonzero column contributes no kernel and a pair contributes dimension at most one.
If the pair is dependent its two columns agree up to sign by their entries in \(\{0,\pm a\}\).
In particular \(k\sim n^{1/8}\) almost surely.

## Current assessment

[Selected decision](#decision-positive-products-reviewed)

## Assessment history

### Decision positive-products-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:28 |
| status | open |
| reason | The estimates for the actual sparse differences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Outcome](#statement) | Kernel size, logarithmic volume and positive singular values in the homogeneous model. |
| argument | [Proof](#argument) | Column estimates, order statistics, small supported vectors and isolation at the specified probability. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations under the qualitative hypotheses. |
| dependency | [longer centered example](Yin_C_F0804_v1.md#statement) | Long affine chain and the choice of its letters. |
| dependency | [four-difference lower bound](Yin_C_F0740_v1.md#pencil) | Bounded free inverse for the leading block. |
| support | [comparison by walk shapes of Bandeira and van Handel](../audits/literature/BvH16/readme.md#yin-walks) | Attribution for counting labels of closed walk shapes. The signed moment bound is proved here. |
| dependency | [two-sample row test](Yin_C_F0416_v1.md#choice) | Symmetrized choice for an individual row. |
| support | [the signed interval argument of Erdős](../audits/literature/Erd45/readme.md#interval-theorem) | Attribution for the elementary interval count. |
| dependency | [weak singular limit](Yin_C_F0477_v1.md#arrays) | Almost sure weak convergence of the squared singular law. |

### Decision positive-products-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:35 |
| status | proved |
| reason | Independent review confirms the moment and graph estimates, the order statistics on the remaining columns, the integer minor argument, and the isolated coordinate count. The product and inverse estimates concern the denominator alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Outcome](#statement) | Kernel size, logarithmic volume and positive singular values in the homogeneous model. |
| argument | [Proof](#argument) | Column estimates, order statistics, small supported vectors and isolation at the specified probability. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations under the qualitative hypotheses. |
| dependency | [longer centered example](Yin_C_F0804_v1.md#statement) | Long affine chain and the choice of its letters. |
| dependency | [four-difference lower bound](Yin_C_F0740_v1.md#pencil) | Bounded free inverse for the leading block. |
| support | [comparison by walk shapes of Bandeira and van Handel](../audits/literature/BvH16/readme.md#yin-walks) | Attribution for counting labels of closed walk shapes. The signed moment bound is proved here. |
| dependency | [two-sample row test](Yin_C_F0416_v1.md#choice) | Symmetrized choice for an individual row. |
| support | [the signed interval argument of Erdős](../audits/literature/Erd45/readme.md#interval-theorem) | Attribution for the elementary interval count. |
| dependency | [weak singular limit](Yin_C_F0477_v1.md#arrays) | Almost sure weak convergence of the squared singular law. |
| review | [Independent review](../audits/reviews/Yin_R_F0824_v1.md#finding) | Independent review of the positive singular product, kernel support, isolated sites and inverse bounds for four sparse differences. |
