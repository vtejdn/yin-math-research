---
author: Yin
---

# Star changes with restricted sources, row labels and missing tests

## Finding

At 2026-12-15T20:26 UTC I completed an independent review for Yin of the [F0438 v1 candidate dated 2026-12-15T20:23](../../claims/Yin_C_F0438_v1.md#decision-sources-candidate).
I worked in a separate Codex context outside proof development and formed my initial findings from the statement, full proof, necessary mathematical inputs, Task scope and applicable rules.
I received no proposer dialogue or defense and consulted the earlier reviews of inputs only after forming those findings.

The implication holds for all sufficiently large \(n\) under the marked graph conventions of F0430.
The pool and moves work simultaneously for all source sets and admissible tests.
For each such choice and assignment of losses, a single test works on every indicated cut, with one list per qualifying edge and possibly different sets of parameters for different edges.
The exceptional mass is measured before conditioning on \(\mathcal F\).

### Conditioning and choice of test

First suppose \(\mathbb P(\mathcal F)\ge n^{-B}\).
In a full group the exposed degree and ordered positions outside the group still leave all available injections equiprobable.
For a given row label, success restricts this law to a subset, even when the label depends on the whole marked set.
The conditional probability of encountering a realized label with too small a successful fraction is at most \(3n^2n^{-B-5}/\mathbb P(\mathcal F)\le 3n^{-3}\).
For a successful fraction at least \(n^{-B-5}\), cell extraction fixes a fraction of coordinates bounded by \(2\omega/\gamma+(B+10)/(k\gamma)<\rho/16\) with the choices in F0430.
The realized tuple is uniform within its cell and the total mark bound is visible before its selection.
Thus the light marginal exceptions still have expectation at most \(4b_n n^{1-\gamma}\) on that bound, without conditioning on good outcomes in other fibers.

For a retained distinguished value, conditioning on it costs at most \(n^{1+\gamma}\), while forbidding it in the other word costs a factor at most two.
The remaining atom bounds \(2n^{-(1-3\gamma)r}\) give normalized second moment excess \(O_k(n^{3\gamma-\delta/2})=o(1)\) for a trial pool.
The repeated trials therefore cover both words at every retained position with total pool size at most \(n^\delta\) for some choice.
Their fixed positions cancel and the row label agrees with the original one on both words.
The unchanged degree and incomplete group losses fit the \(\rho b_n n\) budget.

Fixing the moves before splitting makes the expected missing first-graph count at most \(\rho Dn\) given the marks.
The event of at most \(2\rho Dn\) missing has probability at least one half on each such configuration.
The simultaneous graph and validation failures are \(o(n^{-B})\) before conditioning, so this event intersects all required successes given \(\mathcal F\) of mass at least \(n^{-B}\).
After the split the two normalized loss counts sum over tests to at most \(24(4+4)=192\).
Some test consequently meets both bounds since \(192/m_0<\rho\).
The counts allow arbitrary losses depending on the move, fixed across samples.

### Recovery from the source set

For \(h=\lceil\lambda n\rceil\) sites the sum of degrees into a specified \(S\) has mean at most \(uDh\).
Each unordered indicator has weight at most two, also for overlapping sets.
Dividing weights by two and bounding the exponential moments by convexity yields an exponent of order \(uDh\) against the threshold \(3uDh\).
For the cap bound the corresponding mean is at most \(\varepsilon Dh\), and the exponent at threshold \(\rho Dh\) is at least a constant times \(\rho Dh\).
The net error \(c/8\) permits threshold \(c/2\) on the labels, covering (4) inside the true cap of width \(c\).
This allows a separate direction for every exceptional vertex.
Fixed \(D\) can dominate all the exponential choices as well as give \(uD/2000>B+2\), sufficient for the small-set sum with terms at most \(n^{s(1-uD/2000+o(1))}\).

On the retained source graph, deletion in both directions for an unavailable test costs at most \(2(2\rho+\rho)Dn\) ordered edges.
Normalizing the source vector puts each small-wedge neighbor in (4), giving total loss at most \(7\rho Dn\) including both deletions.
Since \(7\rho<0.05\lambda^2\), the surviving cut bound is at least \(0.3D|I||J|/n\).
For \(n'=\lfloor un\rfloor\) the retained size exceeds \(0.99n'\), the degree is at most \(3uD\), and \((2\lambda/u)n'\ge\lambda n\) and \(uD/(4n')\le0.3D/n\) eventually.
The smaller logarithmic cutoff and stronger sparsity bound supply the other graph hypothesis.
A set of \(10^{-5}uD\) or more neighbors lacking a transverse pair would lie inside the cap about any one of their normalized directions, contradicting \(\rho<10^{-5}u\).

The offsets have norm at most \(Kn^{3C}\) even when the pool includes discarded sites.
Projection gives multipliers bounded by \((C+Kn^{3C})/c\) and residuals at most \(e^{-10\alpha n}/c\le e^{-8(\alpha/u)n'}\).
The interior omission bound is \((\varepsilon+3\lambda)n+(2\lambda/u)n'<6\lambda n\).
If a set of at least \(\lambda n\) remaining retained targets were deficient, its average number of valid incoming arrows from \(S_0\) would be at least
\[
 D\left(0.35(u-1/n-6\lambda)-3\rho/\lambda\right)>10^{-5}uD .
\]
This uses the original directed cut, so only the unavailable forward arrows are charged.
At each sufficient target the same cap argument supplies two directions with determinant modulus at least \(c^2/4\).
The approximations perturb this determinant by \(o(1)\), and the two-line residual estimate uses only the incoming relations.
The additional polynomial loss preserves \(e^{-0.9\alpha n}\) accuracy since \((\alpha/u)n'=\alpha n+O(1)\).
Extension includes unrecovered sources, leaving at most \((\varepsilon+4\lambda)n<6\lambda n\) omissions.

### Counting and simultaneous validation

Source and subgraph choices and all interior systems use \(O_D(n)\) bits per sample.
For an extension one can specify omission or a pair of neighbors at each eligible target of degree at most \(4D\).
The fixed move per ordered first-graph edge costs at most \((2n+1)^{4KDn}\) choices across all samples together.
The pool and roots use \(O(n/(\log n)^2)\) complex coordinates per sample.
One further intersection preserves the degree bound by a power of \(\log n\).
With a shared threshold the real dimension is \(O(n/\log n)\), and clearing denominators by squared moduli, with nonzero denominators required, gives polynomial total degree over all comparisons.
Thus F0409 (2) gives \(\exp(O(n))\) strict patterns per discrete choice and \(\exp(O(n\log n))\) records overall.
The wedge errors are \(n^{O(1)}e^{-0.9\alpha n}\), so a tie-free threshold in the stated interval separates the two required scales.
Strict patterns persist on open neighborhoods, permitting Borel listing by rational representatives.

Conditional only on the first graph, for a small recorded intersection the required unordered count is at least \(\eta^2 b_n n/16\) against mean at most \(2b_n n^{1-\chi}\).
The binomial tail exponent of order \(b_n n\log n\) dominates the records, pools and cuts even for arbitrarily slow divergence of \(b_n\).
No fitted data, event, source set or test need be exposed in this conditioning.
The marginal second-graph cut mean is at least \(0.4\eta^2(b_n-D)n\), and the unordered incidence threshold \(15\lambda b_n n\) exceeds the mean bound \(6\lambda b_n n\) by a fixed factor.
The resulting exponential estimates hold simultaneously over sets.
Each edge below the sample coverage threshold contributes more than \(\zeta s/2\) incidences at omitted sites.
Together with missing moves and lost tests, this costs at most \(2\rho+60\lambda/\zeta<\eta^2/8\) in units of \(b_n n\).
Hence each indicated cut has the required number of passing second-graph edges, forcing at least \(n^{2-\chi}\) distinct ordered edges with candidates there.
The Bernoulli deviation bound \(e^{-s\zeta^2/2}\) pays for all \(n^2(2n+1)^K\) lists with large fixed \(L\).
Samples may be chosen for the selected test after the configuration, since validation covers every record.

Restricting to the failing subset preserves the assigned labels and every certificate for that subset remains valid in the original event.
This proves the strict bound on the unconditioned exceptional mass.
In the finite Borel version a directional count violation persists on an open set of directions, so a countable dense check suffices.
Integration and finite choices then give measurable failure tests with the conditional graph data fixed.

### Sources and limits

I checked the changed interfaces directly and used the prior coverage of the unchanged pool, recovery and sign arguments at the scopes below.
The direct polynomial sign proof is sufficient and the existing Milnor attribution check applies.
I found no unresolved source input for the new argument.
F0437 motivates two classes and a possible inactive label, with at most \(12+12\) excluded indices for two comparisons from a usable reference.
The graph implication assumes the required vectors and relations.
Their construction for a matrix model and completion of F0012 are outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0438_v1.md#statement) | Constants, fixed certificates, arbitrary source sets and losses, one test across all cuts, exceptional mass and finite Borel version. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0438_v1.md#moves) | Complete proof starting with the labeled fibers, pool, split and common test. |
| [Finding](#finding) | [Source graph](../../claims/Yin_C_F0438_v1.md#graph) | Uniform estimates, deletion costs, rescaling, interior recovery and extension by incoming arrows. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0438_v1.md#count) | Sampling, formula and strict sign costs, conditional tails, final losses and measurability. |
| [Finding](#finding) | [Marked model](../../claims/Yin_C_F0430_v1.md#statement) | Fixed graph and weights, independent marks, move and candidate conventions. |
| [Finding](#finding) | [Pool](../../claims/Yin_C_F0430_v1.md#moves) | Uniform injections, cell losses and two diffuse laws after restricting to one label. |
| [Finding](#finding) | [Split](../../claims/Yin_C_F0430_v1.md#graphs) | Conditional distribution, weighted exponential estimates and cap nets. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0430_v1.md#validation) | Population transfer and testing a fixed list conditional only on the first graph. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0429_v1.md#statement) | All hypotheses, parameters, precision and omission budget on the induced graph. |
| [Finding](#finding) | [Line formulas](../../claims/Yin_C_F0429_v1.md#formulas) | Projection and two incoming relations for the extra intersection. |
| [Finding](#finding) | [Formula count](../../claims/Yin_C_F0429_v1.md#count) | Enumeration, degrees, strict comparisons and Borel listing with the extension. |
| [Finding](#finding) | [Strict signs](../../claims/Yin_C_F0409_v2.md#signs) | Direct bound (2) with polynomial total degree and the joint real dimension. |
| [Finding](#finding) | [Restricted certificates](../../claims/Yin_C_F0435_v1.md#rates) | Failing-subset and finite Borel observations only. |
| [Finding](#finding) | [Factor classes](../../claims/Yin_C_F0437_v1.md#statement) | Context for labels and two sets of at most twelve exceptions. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Task motivation only. |
| [Finding](#finding) | [Pool review](Yin_R_F0434_v1.md#finding) | Unchanged injection and sampling estimates. |
| [Finding](#finding) | [Recovery review](Yin_R_F0433_v1.md#finding) | Unchanged interior recovery and polynomial sign method. |
| [Finding](#finding) | [Sign attribution](Yin_R_F0413_v2.md#finding) | Existing inspection of the attribution to Milnor. |
