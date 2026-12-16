---
author: Yin
---

# Sparse selection on permutations of independent half projections

On 16 December 2026 UTC the delegated researcher for Yin continued the [interval question](../strategies/Yin_S_A0039.md#intervals-for-powers-of-one-function) of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
Assume failure of complex strong Atiyah for torsion-free groups, so [C491](../claims/Yin_C_A0491_v1.md#statement) gives a fixed rational projection of trace one half on a torsion-free group.
The question is how to obtain the sparse selection needed in [C733](../claims/Yin_C_A0733_v1.md#statement) using only torsion-free overgroups.
The main researcher suggested using the graphical group itself as actor in [C732 v2](../claims/Yin_C_A0732_v2.md#separating-two-values-at-one-vertex).
This is an exploratory argument without independent review.
The [two independent periods of C737](../claims/Yin_C_A0737_v1.md#keeping-one-term-in-the-row-of-powers) address the torsion-free application by another construction.
The bounds on the restricted adaptive observation procedure below concern only that procedure.

## What survives in the torsion-free construction

The graphical group can act directly.
One need only label the graph on the free orbits, and no separate test for membership in those orbits is necessary.
There is a different obstruction to using the same path labels as in C732.
When the auxiliary clock acts by permuting independent bits in cycles of length bounded by a fixed power of \(\log q\), an interval of polynomial length and small relative width cannot be detected even by adaptive tests of depth \((\log q)^{3/2-\epsilon}\).
Here \(q\) is the clock period, with no restriction on the number of bits.
Without the cycle length bound there is still an obstruction for tests on a fixed list of \(O(\log q)\) bits.
This excludes direct use of the uniform path uniqueness condition in [C732](../claims/Yin_C_A0732_v2.md#a-colouring-by-a-fixed-number-of-binary-coordinates) when the selected states can be read from such paths everywhere.
The result leaves open a construction whose output requires many coincident equations and is not locally readable.

Let \(P\) be the torsion-free group with the half projection and put \(K=P^I\) for a finite set \(I\).
In its group von Neumann algebra the independent copies of the projection give a partition \((e_v)_{v\in\Omega}\), \(\Omega=\{0,1\}^I\), with all traces \(2^{-|I|}\), as in [C491](../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits).
Write \(e_B=\sum_{v\in B}e_v\) for \(B\subseteq\Omega\).
Let a finite group \(\Gamma\) act by permuting \(I\), thus acting on \(\Omega\) and on \(K\).
Choose two lists of generators, red and blue, each generating \(\Gamma\).
For a generator \(s_i\) take the directed edge \(v\to s_i v\) with label \(g_{i,c_i(v)}\).
The index \(i\) specifies the generator and its list.
The lists and the possible colour values \(c_i\) have bounded sizes, and the colour tests have fixed rational regular expressions with varying group labels.
Also choose \(E\subseteq\Omega\) with such a projection, meeting every free orbit.
A fixed regular expression uses sums, products, adjoints, rational constants, group labels and relative inverses.

Let \(B\subseteq\Omega\setminus E\) consist of at most one point of each free orbit, with no points from other orbits.
On the free orbits split the vertices of \(B\) by red and blue incidences as in [C732](../claims/Yin_C_A0732_v2.md#separating-two-values-at-one-vertex).
Suppose this graph is graphically \(C(6)\).
Then \(e_B\) is given by a fixed rational regular expression in a torsion-free overgroup of \(K\).

Indeed take \(H\) on the alphabet with relations the labels of the closed paths of the split graph on these orbits.
By [Gruber, arXiv v2, Theorem 2.18 and Corollary 2.19, p. 16](../literature/pdf/Gru15--arxiv-v2.pdf#page=16) this group is torsion-free.
Use also the injection of each component into its Cayley graph from [Lemma 4.1, pp. 25–26](../literature/pdf/Gru15--arxiv-v2.pdf#page=25), since \(C(6)\) implies \(Gr(6)\).
I checked these statements in the original on 16 December 2026 UTC and use them as external inputs.
Unused letters may be kept as free generators.
There is a homomorphism
\[
                    H\longrightarrow\Gamma,\qquad
                    g_{i,c}\longmapsto s_i^{-1}.                    \tag{1}
\]
In fact, reading a closed path on the right, the image of its label is the inverse of the composition of its successive moves on the left.
That composition fixes the starting point of the unsplit free orbit, and is therefore the identity.

Use the semidirect product \(K\rtimes H\) for the action through (1).
Both the kernel \(K\) and quotient \(H\) are torsion-free.
In the left regular representation, each \(g_{i,c}^{-1}\) carries \(e_v\) to \(e_{s_i v}\) by conjugation.
For unknown vectors \(y,z\) impose
\[
 \begin{split}
        y&=\sum_c g_{i,c}^{-1} e_{\{c_i=c\}} y \quad(i\text{ red}),\\
        z&=\sum_c g_{i,c}^{-1} e_{\{c_i=c\}} z \quad(i\text{ blue}),\\
        e_E(y-z)&=0,\qquad x=y-z.
 \end{split}                                                         \tag{2}
\]
Expressions for the colour projections and \(e_E\) in further torsion-free overgroups of \(K\) can be combined here by amalgamating over \(K\).
The [amalgam normal form used in C698](../claims/Yin_C_A0698_v1.md#intervals-in-group-extensions) preserves torsion-freeness and right cosets preserve the spectral measures.
We can thus check the system with the actual bit projections before these extensions.
By [C516](../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) the projection on the closed image on \(x\) uses a fixed rational regular expression.

Use the orthogonal sum of the subspaces \(e_v\ell^2(K\rtimes H)\).
The equations (2) transport the red values \(y_v=e_v y\) and blue values \(z_v=e_v z\) by the inverses of their respective edge labels.
For a nonfree orbit choose a point and a nonidentity stabilizer element.
Write this element as the composition of red steps and inverse red steps.
The resulting closed walk forces \(y_v\) to be fixed by an element of \(H\) mapping to the chosen stabilizer element by (1).
It has infinite order, so its left translation has no fixed vector by square summability on its orbits.
Thus \(y\) vanishes there and the same argument gives the vanishing of \(z\).

On a free orbit fix \(v_0\in E\) and send it to the identity under the component injection \(p\) into \(H\).
Write \(v_R,v_B\) for the two copies, which coincide at the unsplit vertices.
The solutions there are exactly
\[
            y_v=p(v_R)^{-1}\xi,\qquad z_v=p(v_B)^{-1}\xi,
                   \qquad \xi\in e_{v_0}\ell^2(K\rtimes H).
\]
Indeed each list connects its vertices, the two initial values agree at \(v_0\), and the edge relation \(p(w)=p(v)g\) for a step with label \(g\) verifies the equations.
The two values coincide outside the split point, including all of \(E\).
At a split point \(v\) the image on \(x_v\) is dense in \(e_v\ell^2(K\rtimes H)\).
In fact after identifying the latter with the initial space by \(p(v_R)\), the map is \(1-p(v_R)p(v_B)^{-1}\).
The group element in this difference preserves the initial space, and is nonidentity by injectivity, hence of infinite order.
The adjoint has zero kernel there.
The orbit has only one split point, so these independent choices over the orbits give exactly \(e_B\) as the image projection.

## An obstruction for adaptive observations of the clock

Let \(h\) act by permuting any finite family of independent fair bits in a group von Neumann algebra with normalized trace \(\tau\).
The action can also include fixed changes from a bit to its complement.
Write \(\alpha\) for conjugation by \(h\).
Let \(P_0,\ldots,P_{q-1}\) be mutually orthogonal projections with \(P_j=\alpha^j(P_0)\), \(\alpha^q(P_0)=P_0\), and put
\[
        E_*=\sum_{j=0}^{q-1}P_j,\qquad Q=\sum_{j=0}^{n-1}P_j,
               \qquad u=n/q,\qquad 1\le n\le q.
\]
The projections \(P_j\) need not belong to the bit algebra.
Suppose along a sequence \(q\to\infty\) that \(n\ge q^\gamma\) for fixed \(\gamma>0\) and \(u\to0\).
Assume for the adaptive assertion that the cycles of the permutation of the sites have length at most \((\log q)^{C_0}\) for fixed \(C_0\).
This includes the [prime power cycles in C491](../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits).
Let \(F\) be the indicator of an event on the bits tested by a deterministic decision tree.
Each query reads one bit at a site chosen as a function of earlier answers.
For any fixed \(0\le\beta<1/2\), if
\[
                  \operatorname{depth}\le(\log q)^{1+\beta},
                  \qquad \tau F=O(u),
\]
then
\[
                              \tau(FQ)=o(u).                         \tag{3}
\]
Thus if \(\tau E_*\) stays bounded below by a positive constant, these tests cannot capture a fixed fraction of the interval even in trace.
In particular (3) rules out the small rank error in [C706 (7)](../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) when \(nd\ge c q\) and the other hypotheses there hold.
Indeed that error is at most \(\alpha_0 u/400\) with \(\alpha_0\le\tau E_*\), giving \(\tau F=O(u)\) and \(\tau(FQ)\ge399\alpha_0 u/400\).
No determinant class assumption is needed.

### A random shift of a prescribed set of bits

Write \(\lambda=\log q\) and \(t=\lfloor\lambda^{1+\beta}\rfloor\).
Start with independent fair bits conditional on prescribed values at a set of at most \(t\) sites.
Shift this configuration by \(a\) iterations of the given permutation, allowing the indicated complements.
Take \(a\) uniformly on an arbitrary interval of integers of length at least \(q^\kappa\) for some fixed \(\kappa>0\).
Then the probability of acceptance by any decision tree of depth at most \(t\) differs by \(o(1)\) between any two such intervals, uniformly over all data.

To prove this, sample a fresh fair configuration at the output, independently of \(a\).
Overwrite the shifted prescribed sites by their required values.
This gives the correct law since all remaining bits are independent and fair, also in the presence of complements.
Condition on this fresh configuration.
The only information about \(a\) needed by a query is whether a prescribed site has moved to the queried site and, if so, which prescribed value it carries.
For a signed action use the ordinary permutation of pairs (site, bit value) that applies the permutation and prescribed flips.
Prescribing one site and its value marks one pair, and a query checks the two pairs above the site.
Include a query of both pairs also in the unsigned case.
Thus a test on a cycle of length \(m\) asks whether \(a\) modulo \(m\) lies in a particular list of at most \(k_m\) residues, where here \(k_m\) counts the marks in this particular cycle.
The lists depend on the queried position in that cycle.
A match identifies the corresponding mark.
We need at most \(2t\) such tests.

The cycles of the action on the pairs have length at most \(\lambda^{C_1}\) for \(C_1=C_0+1\) eventually, since their length is at most twice the underlying cycle length.
Use the prime power residues of \(a\) determining the tests.
As a reference law, for each prime independently draw its residue uniformly modulo the highest power occurring among these cycle lengths.
This choice need not be implemented by the clock.

Fix \(b\) and \(\epsilon>0\) with \(\beta<b<1/2\) and \(w=\beta+b+\epsilon<1\).
Expose at once all reference coordinates for primes at most \(\lambda^{1-\epsilon}\), and also those for every prime dividing a cycle length with more than \(\lambda^b\) marks among the retained cycles.
Do the corresponding exposures of actual residues under either interval law.
The number of possible initial answers is at most
\[
          \exp\big(O((\lambda^{1-\epsilon}+t/\lambda^b)
                                \log\lambda)\big)=q^{o(1)} .        \tag{4}
\]
Indeed each prime power is at most \(\lambda^{C_1}\), and each heavily marked cycle introduces at most \(C_1/(1-\epsilon)\) additional primes above the small-prime cutoff.

For each remaining cycle test, check all already exposed coordinates.
For each still unexposed prime dividing the cycle length, test whether the residue modulo that prime belongs to the projection of the possible list.
At a miss, the cycle test fails.
At a hit, reveal its whole highest prime power coordinate.
Once all coordinates of the cycle have been revealed the test is determined exactly.
This enlarged procedure has at most \(C t\) prime tests for a fixed \(C\), since there are at most \(C_1/(1-\epsilon)\) large primes per cycle.
Each test on a still unexposed prime has reference mass at most
\[
                            p=\lambda^{b-1+\epsilon}
\]
before conditioning on earlier misses at the same prime.
Here and in the bounds below it is the unconditional fraction of the listed residues that is used.

Choose \(w<a_1<a_2<1\), put \(H=\lceil\lambda^{a_1}\rceil\) and \(J=\lceil\lambda^{a_2}\rceil\).
Stop the procedure when \(H\) new primes have been hit.
In the reference experiment this stopping probability is at most
\[
                   \binom{\lceil Ct\rceil}{H}p^H=o(1).             \tag{5}
\]
To see this condition first on the initial answers.
Fix the indices of the first \(H\) hits in the sequence of prime tests.
Once the values at earlier hits have been chosen, all intervening misses can be followed as prescribed, discarding their probability costs.
At the next hit the total unconditional weight of the possible values of its newly exposed coordinate is at most \(p\).
The \(H\) coordinates are distinct, so summing the products of their weights gives at most \(p^H\).
Impossible paths contribute zero.
This proves (5), since \(tp=O(\lambda^w)\) and \(\binom{n'}{h}\le(en'/h)^h\) by bounding a term of \((1+h/n')^{n'}\).

There are at most \(q^{o(1)}\) terminal transcripts of the stopped procedure, since (4) bounds the initial choices and the hit indices and values add \(O(H\log\lambda)\) to the logarithm.
For one transcript fix the prescribed exact values of the exposed coordinates and discard it if an earlier test on them is inconsistent.
For each remaining prime the misses forbid a union of residue sets.
Write \(p_j\) for the fraction forbidden at prime \(j\).
The sum of these fractions is at most \(Ctp\), counting all the individual tests.
Truncate inclusion-exclusion on the forbidden events after \(J-1\) terms, with error at most the sum of the \(J\)-fold intersections.
This bound follows pointwise from the alternating binomial partial sums for the number of events occurring, keeping the condition on the exposed coordinates throughout.
In the reference law the latter sum is bounded by
\[
               \frac{(Ctp)^J}{J!}\le(eCtp/J)^J,                     \tag{6}
\]
using independence, the multinomial expansion and the exponential series.
This tends to zero even after summing over the hit indices and values.
For summing over the initial choices, retain the factor equal to the probability of the exposed initial values in (6), so those choices cost no extra factor.

For either interval law, each intersection of up to \(J\) forbidden events with the exact exposures is a disjoint union of systems of congruences, one residue per relevant prime power.
The [Chinese remainder theorem used in C663](../literature/pdf/Hun74.pdf#page=157) gives a single residue class modulo their product in each system.
Its interval probability differs from its reference probability by at most \(q^{-\kappa}\) by counting complete periods and a remainder.
The number of these systems per transcript over all terms through order \(J\) is at most \(\exp(O(J\log\lambda))\), since there are at most \(Ct\) tested primes and at most \(Ct\lambda^b\) individual forbidden residues.
This bound times the number of transcripts and \(q^{-\kappa}\) tends to zero.
Applying the comparison also to the \(J\)-fold error terms and using (6), the sum of absolute differences of transcript probabilities from the reference law tends to zero.
This includes the stopped transcripts, which thus have total probability \(o(1)\) under both interval laws.

On the other transcripts the acceptance indicator is determined by the answers in the transcript and the fixed fresh bits.
Averaging over the latter gives the claimed comparison, since the error estimates were independent of them.

### Returning to the interval projection

For \(M\ge1\) put \(A_M=M^{-1}\sum_{a=0}^{M-1}\alpha^a F\) and take \(T=\lfloor q^{\gamma/2}\rfloor\).
If \(\tau F>0\), condition on each accepting transcript of the original decision tree.
This fixes at most \(t\) bits and leaves all others independent and fair, since any configuration with those answers follows the same path.
Apply the comparison just proved, with \(\kappa=\gamma/3\), to the same decision tree on the shifted configuration.
It follows that the averages of \(\tau(F\alpha^a F)\) on any intervals of lengths \(T\) or \(q\) differ from one another by \(o(\tau F)\).
The bound is uniform in the starting point, and either sign convention for shifting an event gives the same conclusion.
For \(M,M'\in\{T,q\}\), expand \(\tau(A_M A_{M'})\) as an average of \(\tau(F\alpha^{b-a}F)\) over the two indices.
For each fixed \(a\), averaging over \(b\) uses just such an interval.
Subtracting the three averages gives
\[
                         \|A_T-A_q\|_2^2=o(\tau F).
\]
The assertion holds also when \(F=0\).
On the one hand \(\tau(A_q Q)=u\tau(FE_*)\le u\tau F\) by averaging the translates of \(Q\).
On the other hand \(|\tau(A_T Q)-\tau(FQ)|\le 2T/q\), since one step changes the interval by at most two projections of trace at most \(1/q\).
The Cauchy–Schwarz bound \(|\tau((A_T-A_q)Q)|\le o(\sqrt{\tau F})\sqrt u\) proves (3).

For instance suppose that every configuration can be tested for membership in a proposed selected set by following a path of \(O(\log q)\) steps.
At each step read a bounded number of bits and apply one of a list of specified signed permutations, chosen using the answers so far.
The bits of the successive configurations are obtained at the corresponding original sites with known signs once the earlier choices are given.
This gives a decision tree of depth \(O(\log q)\), even with different paths on different inputs.
In particular, if on all configurations the label sequence of one such path distinguishes the relevant vertices, as in the direct reading by a repeated red generator with uniform path uniqueness, membership can be decided by an arbitrary lookup of that sequence.
Thus this interpretation of the construction fails for the indicated short cycles.
If the labels give the required information only on a small subfamily of configurations, one must also test membership in the subfamily before applying this exclusion.

The cycle length condition matters.
When a prime power much larger than \(\lambda^{C_1}\) occurs together with its successive smaller powers, locating a mark modulo a smaller power can make the next test on the larger one quite likely.
Exposing the full prime power at its first hit can then destroy the bound (4).

## A fixed set of observations for arbitrary cycle lengths

Keep the hypotheses of (3) except for the cycle length restriction, and suppose \(F\) is any function with values zero and one of a specified set \(S\) of at most \(C\log q\) bits, with \(C\) fixed.
Then (3) still holds.
The number of possible sites is unrestricted and all site permutations are allowed.

Let \(R=Q-uE_*\) and project it in tracial \(L^2\) onto the algebra of the bits.
Denote the result by \(r\).
Since this algebra is invariant under \(\alpha\), the orthogonal projection commutes with \(\alpha\).
We have
\[
        \|r\|_2^2\le u,\qquad
        \|\alpha^j r-r\|_2^2\le 2j/q\quad(0\le j\le q),\qquad
        \alpha^q r=r,\qquad \sum_{j=0}^{q-1}\alpha^j r=0 .
\]
These follow from the orthogonal translates and the two boundary parts of the interval.
An orthonormal basis for the algebra consists of the products of the independent signs \(2p_i-1\) over all subsets of the sites.
The action permutes these products up to signs.
On one orbit of subsets of length \(L\), the absolute values of the coefficients of \(r\) are periodic with period \(d=\gcd(q,L)\).
The action to power \(L\) is either the identity or minus the identity on the corresponding subspace.
Consequently on the part \(r_L\) of \(r\) in this orbit, the power \(2d\) fixes \(r_L\) by the integer combination of \(2L\) and \(q\) giving their gcd, which divides \(2d\).
The average of any \(2d\) successive translates of \(r_L\) is zero by the last displayed identity.

Let \(T=\lfloor q^{\gamma/2}\rfloor\) and \(r' = T^{-1}\sum_{j=0}^{T-1}\alpha^j r\).
Then \(\|r-r'\|_2^2\le 2T/q=o(u)\).
On the orbits with \(d<\sqrt T\), the norm of the average on each orbit is at most \(2d\|r_L\|_2/T\) by summing whole periods first.
Their combined squared norm in \(r'\) is \(o(u)\).

For an orbit with \(d\ge\sqrt T\), fix a subset \(B\) in the orbit and write \(\pi\) for the permutation of sites.
The times \(j\) for which \(\pi^j B\subseteq S\) occupy at most \(q^{o(1)}\) residue classes modulo \(d\).
Indeed the period \(L\) of \(B\) is the least common multiple of the periods of its nonempty intersections with the site cycles.
For each prime dividing \(d\) choose a site cycle meeting \(B\) whose length is divisible by the corresponding full prime power in \(d\).
Keep just one copy of any repeated cycle and choose a point of \(B\) in each of the \(k\) retained cycles.
Where their images lie determines the time modulo \(d\).
If \(S\) has \(s_j\) sites in the \(j\)-th retained cycle, there are at most
\[
                        \prod_{j=1}^k s_j\le (C\log q/k)^k
\]
possible image tuples.
We have \(k=O(\log q/\log\log q)\), since the distinct primes have product at least \(k!\) and at most \(q\), and \(k!\ge(k/2)^{k/2}\) for \(k\ge2\).
The resulting bound is \(q^{o(1)}\) since \(x\log(C/x)\to0\) as \(x\downarrow0\).
The bound is uniform in the orbit and the choice of starting subset.

In \(T\) consecutive times the proportion of visits to subsets of \(S\) is thus at most \(q^{o(1)}(1/d+1/T)=o(1)\).
Apply the squared norm bound for an average by the average of squared norms after restricting to these basis vectors.
Each original squared coefficient contributes at most this proportion of itself.
Summing over the large-period orbits and combining with the previous two bounds, the projection of \(r\) onto the functions of \(S\) has squared norm \(o(u)\).
Since \(\|F\|_2^2=O(u)\), this gives \(\tau(FR)=o(u)\), proving (3).

The argument does not control adaptive tests at arbitrary large prime powers or arbitrary regular expressions.
A bounded public search on 16 December 2026 UTC for decision trees, shift invariance, cyclic shifts of partially prescribed Bernoulli configurations and adaptive modular queries turned up influence estimates and decision tree complexity results, with no input used for the interval comparison above.
