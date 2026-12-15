---
author: Yin
---

# Recovering two columns from shared changes of reflected entries

<a id="goal"></a>
## A proposed use of the disk for summable bounds

The lead agent and an agent-S considered a different use of the [successful injections](Yin_L_F0080_v3.md#fibers) for the almost-sure question in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The [Krylov proposal](Yin_L_F0080_v5.md#krylov) requires observability from arbitrary successful differences.
Here the aim is to exploit the fact that the **same** edge may be moved in two different row tests.
This is a program for the scalar affine case.
It still needs proof.

For \(X=\sum_j c_j W_j\) and \(M=X-zI\), write
\[
         f_j(z)=n^{-1}\log\|\textstyle\bigwedge^{n-j}M\| .
\]
Try first to exclude a fixed gap on a positive area between \(f_j\) and \(f_{j-1}\) for fixed \(j\ge2\).
The functions are subharmonic and have integral lower bounds from the characteristic polynomial after paying for the omitted singular values.
One should localize to a fixed disk with \(f_j\le b+\epsilon\) throughout, \(f_j\ge b-\epsilon\) on most of it and \(f_{j-1}\le b-a\) throughout for some fixed \(a>0\) much larger than \(\epsilon\).
Nearby samples used for changes would need only the last upper bound.
If the probabilities fail to be summable, work on a subsequence where they are at least \(n^{-D}\) for a fixed \(D\).

Take a large minor of order \(n-j\) near the disk center.
Its modulus should stay above \(e^{(b-O(\sqrt\epsilon))n}\) on most of the disk, by submean and the upper bound.
Solving with this pivot gives \(j\) columns of rational functions, with residuals controlled by minors of order \(n-j+1\).
Use two columns, writing \(t_i(z)\in\mathbb C^2\) for the row at site \(i\).
For geometry one may change their common basis at each level.
For subharmonic estimates keep the polynomial numerators.

At a visible left coordinate \(i\), the principal square deleting this site should retain a large exterior product of order \(n-j\).
If a new incident row and its reflection preserve the upper bound for \(f_{j-1}\), the new row must be small on the remaining \(j-1\) right directions of the principal square.
In fact adjoining a row with the principal columns still fixed gives an exterior product at least the product of the top \(n-j\) principal singular values times the row norm on their right orthogonal complement.
The old near kernel with coordinate \(i\) zero approximates these directions if the principal singular gap is sufficient.
Consequently a change by a single marked position \(l\), compensated by changes in a small common pool \(U\), would give
\[
                 t_i(z)\wedge(t_l(z)-p_{il}(z))\simeq 0 .               \tag{1}
\]
Here \(x\wedge y=x_1 y_2-x_2 y_1\), and \(p_{il}\) uses fixed scalar coefficients on \(t_U\) from the changed positions.
The precision sought is exponential.
The [positive-fraction test](../claims/Yin_C_F0428_v1.md#statement) suggests using a basis normalized after removing a few large sites, so most indices have polynomial visibility and each direction has few nearly parallel sites.
The [exterior recurrence](../claims/Yin_C_F0398_v1.md#compression) relates this to the exceptional compression.

<a id="pool"></a>
## Moving all but one specified coordinate

The lead agent proposes strengthening the injection argument as follows.
On each good unordered pair use a common rare mark of probability \(\lambda/n\), \(\lambda\to\infty\) slowly, with candidate values separated by at least \(1/(3n)\) on eligible positions.
One can use fixed large groups of labels and condition on the other labels in a row.
With polynomially rare success one may still require a polynomial lower bound for the successful fraction on the fiber of the actual sample, except on a much rarer event.
Use the diffuse cells in the earlier argument with exponent \(\tau\) close to one.
Except for a small fraction of the labels fixed by the cell, condition additionally on the realized value of one specified label.
For most samples this value has probability at least \(n^{-1-\epsilon}\) under the uniform law of the cell, since there are only \(n\) possibilities.
Then each atom on another \(r\ge1\) free positions has conditional probability at most
\[
                  n^{1+\epsilon-\tau(r+1)} .
\]
The earlier second-moment test therefore works also after this conditioning, with a pool of size about \(n^\delta\) for \(\delta>2(1-\tau)+\epsilon\).
Compare a success moving all free labels into the pool with a success leaving the specified label in place and moving the others there.
Their difference gives the single position and a bounded number of pool terms.
With a fixed group size there are at most polynomially many choices per position if both candidates on each edge are fixed before the marks.
This needs to work in both orientations for most actual edges.
The entries need not be centered after conditioning on the two candidates.

<a id="recovery"></a>
## Recovering coordinates from two directions

The strategy agent proposed a common count of polynomial signs for the possible supports of (1) across \(O(\log n)\) spectral samples.
At one sample there are just \(O(n)\) real coordinate variables.
Allocating these variables independently at each of \(\log n\) samples could cost \(\exp(O(n\log^2 n))\) patterns.
The probability available from \(n\lambda\) uniform marks restricted to \(n^{1-c}\) choices per row is about \(\exp(-c' n\lambda\log n)\), insufficient for that count when \(\lambda\) grows arbitrarily slowly.
The two orientations could reduce the number of variables.

For exact relations write
\[
                  t_l=p_{il}+r_{il}t_i,\qquad
                  t_i=p_{li}+r_{li}t_l .
\]
For transverse endpoints with \(r_{li}\ne0\), knowing \(t_i\) and the pool determines
\[
             t_l=p_{il}
                     -\frac{p_{il}\wedge(t_i-p_{li})}
                             {t_i\wedge(t_i-p_{li})}\, t_i .
\]
The denominator has modulus \(|r_{li}|\,|t_i\wedge t_l|\).
This is the agent's proposed propagation along a tree.
Two already known transverse neighbors also determine a point by intersection of their two affine lines.
Near zero multipliers can pin the receiving endpoint to its pool value.
Selection of tree edges from actual marks should be charged once for all spectral samples, with a separate supply of marks used for testing.

The lead agent proposes a dichotomy at depth \(H\) of order \(\log\log n\).
Take a fixed large constant mean degree for the first collection of edges, by independent thinning of the marked positions after the common certificates have been chosen.
At one spectral point keep a graph of polynomially transverse edges with most vertices present.
Declare \(i\to l\) strong if \(|r_{il}|\ge e^{-a'n/H}\), for fixed small \(a'>0\).
A strong arrow allows recovery of **its source** from the target with loss \(a'n/H+O(\log n)\) in the absolute log accuracy.
If most vertices have many outgoing strong arrows, a large induced subgraph should have fast growth of forward neighborhoods by sparsity of small sets in the marked graph.
A set of \(O(n/\log^2 n)\) roots could then meet all the needed neighborhoods.
Recover toward the sources and use transverse line intersections to reach almost all sites.

If many vertices have few strong arrows, many targets should have two weak incoming arrows with transverse sources.
Given approximations to both sources within \(\eta\), the error of line intersection at the target is bounded by a polynomial factor times \(e^{-a'n/H}\eta\) plus the initial residual at the edge.
Indeed moving an input direction in the line equation costs the length from the pool offset to the target, which contains the small multiplier.
For initialization use a single offset.
Thus each round can improve the precision on a positive fraction of the vertices.
A second intersection step with two neighbors in that fraction should transfer it to almost all vertices, by expansion between macroscopic sets.
Iterating \(O(H)\) times could reach exponential precision.
The rational degrees then remain polynomial, and only a fixed number of discrete choices per site and layer is needed on a bounded-degree graph.
One can also use \(O(\log n)\) depth when the discrete choices and degree costs permit it.

<a id="signs"></a>
## From samples to functions on the disk

At each spectral point allow omission of a small fraction of sites or edges.
The count needs to charge the pool coefficients of the training edges only once.
The remaining choices of local formulas, exceptional sets and root positions should cost at most \(\exp(O(n\log n))\) over all the samples.
The [polynomial sign estimate](../claims/Yin_C_F0409_v2.md#signs) or its underlying polynomial bound can be used after clearing nonzero denominators.
No independence of any fitted coordinates from the validating marks should be assumed.
The hope is that with summable failures, most rows have at least \(n^{1-c}\) admissible positions **in every prescribed positive fraction of sites**, even one chosen from the full matrix.
A union bound over the possible site sets costs only \(2^n\).

The strategy agent suggests testing two transverse rows \(i,k\).
If a common candidate position \(l\) passes (1) with each, its two components can be recovered linearly in the pool values using the two row directions, now as functions of \(z\).
With the same pair this bounds the dimension of the space of coordinate functions on all common positions by \(O(|U|)\).
One could select \(n^{O(c)}\) pairs covering all but a small fraction of the sites, as long as \(c,\delta\) are small.
This would give a fixed physical compression of small dimension for the original near kernels on a disk.

A single spectral sample cannot directly certify a uniform exponentially small relation, as seen from \(z^n\) on the unit disk.
The lead agent proposes using \(C\log n\) independent uniform samples in a disk on which the analytic bounds above hold.
For any actual matrix there are only polynomially many candidate scalar wedge expressions before the recovery formulas are used.
Sampling could therefore guarantee that passing on most sample points implies passing on most of the disk.
Clear the pivot denominators and apply submean to the logarithm of each polynomial numerator to make these estimates uniform on a smaller disk.
For pairs used to recover coordinates, a fixed transverse minor must also be sufficiently large on most of that smaller disk.
When many pairs are used, a joint lower bound or a way of avoiding all their small denominators remains necessary.

This plan still requires the probability estimates and the common compression argument.
It also leaves gaps at indices growing with \(n\).
At index one the principal square has no remaining forced right direction when one coordinate is set to zero.
The [quadratic obstruction](Yin_L_F0080_v3.md#disk) remains relevant there.
