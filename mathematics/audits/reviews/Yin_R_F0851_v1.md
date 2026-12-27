---
author: Yin
---

# Four moments for small variance losses in scalar quadratics

## Finding

At 2026-12-27T23:19 UTC an isolated agent outside proof development independently reviewed the entire [candidate of 2026-12-27T23:17](../../claims/Yin_C_F0847_v1.md#decision-four-moments-candidate) for Yin.
The agent checked the statement and both arguments against the fixed inputs below without consulting development discussions, author defenses or other reviews.

**Verdict.** The proof establishes the local bound for all the stated polynomials, its sharpness for the class and the claimed conditional search result.
There is no outstanding gap in these conclusions.
The global converse for three squares of each sign and the broader Task remain open here.

### Second moment and its zero set

Write \(d_j\) for the row averages of the missing tables and \(m\) for the full mean.
In the tested second moment about \(m\), pairing within each quadratic word contributes \(E(\sum_j\beta_jd_j)^2\), since the conditional mean at the root differs from \(m\) by \(-\sum_j\beta_jd_j\).
Nesting the pairs contributes \(\sum_{j,k}|B_{jk}|^2 E[(1-d_j)(1-d_k)]\) by symmetry at the middle site and \(B_{jk}B_{kj}=|B_{jk}|^2\).
Cross terms between linear and quadratic words vanish by odd length even for shared letters.
Consequently the full minus tested difference has the negative sign on the root square in (3).
The star substitutions for \(E d_j\) and \(E(d_jd_k)\), including \(j=k\), give precisely \(\theta_j\) and \(t\theta_j\theta_k/2\) after normalization.

At \(t=0\) every positive share meets an active coefficient and gives strict positivity.
At \(t>0\) a mixed coefficient meeting any \(s_j=t\theta_j>0\) contributes strictly since \(2(s_j+s_k)-s_js_k>0\).
The same strictness holds for a nonzero linear coefficient there.
Hence a zero direction can have positive \(s_j\) only on isolated nonzero squares once the diagonal contribution is known to be nonnegative.
Indeed, writing \(A_\pm=\sum_{\pm\beta_j>0}|\beta_j|s_j\), we have
\[
  (A_+-A_-)^2\le\max(A_+^2,A_-^2)
  \le3\sum_j\beta_j^2s_j\le\sum_j\beta_j^2(4s_j-s_j^2).
\]
Simultaneous equality requires one sign, \(s_j=1\) on the support, and exactly three equal coefficients by equality in Cauchy–Schwarz.
Thus \(t=3\) and the equal shares give the first coordinate \(\beta\).
Linearity forces every positive-weight constituent of a convex combination with zero second difference about \(m\) to be one of these triples.

### Fourth coordinate

The Jacobian of (4) from moments to cumulants is unit lower triangular, with second row \((-2m,1,0,0)\).
The paired expansion bounds each moment change by \(O(\delta)\) uniformly over site counts, so the normalized nonlinear error tends to zero.
This justifies applying a single linear transformation to the limiting hull and to each initial segment of the coordinates.

For the exceptional block of fraction \(q\), every missing degree on the triple is one outside and \(1-q\) inside.
For \(h\ge2\) their product has average \((1-q)+q(1-q)^h\), whose ratio to \(3(1-q^2)\) tends to \(1/6\), exactly the required star weight for every \(h\).
The first degree instead has ratio \(1/3\).
Disjoint missing edges have joint weight \(O(\delta^2)\).

In \(T^iY^j\) the disjoint colors allow only separate pairings and the full \(Y\) tables give a root-independent factor.
Symmetry permits rerooting a paired tree around the cyclic word.
In \(TYTY\), pairings internal to each \(Y\) leave a common \(T^2\) average.
For any pairing joining the \(Y\) groups, noncrossing forces the two \(T\) groups to pair internally at distinct tree vertices separated by at least one full edge.
Their site labels are independent even though the labels can coincide.
The remaining pairing sum is \(\varphi(Y^2)-\varphi(Y)^2\).
This verifies the alternating identity also after scalar shifts by expansion.
For centered factors the only surviving mixed terms at order four are the four rotations of adjacent pairs, totaling four times the product of the variances.
Subtracting twice the squared total variance cancels them exactly.
Orders two and three add by the same consecutive-power factorization and centering.

For \(T\) alone the full series \(G\) satisfies \(zG=1+3G/(1-G)\), which gives \(3,12,57,300\) after its leading coefficient.
The \(k+1\) independent vertices in the tested tree multiply the \(k\)-th moment by \(q^{k+1}\).
Thus the full minus tested differences divided by \(1-q\) tend to \(6,36,228,1500\).
Substitution in (4) gives \(6,0,12\) in the first three cumulants and \(1500-216-648-648=-12\) in the fourth.
The full \(Y\) contribution cancels.
Multiplying by the respective powers of \(\beta\) and dividing by \(3(1+q)\) in the limit gives \((\beta,0,2\beta^3,-2\beta^4)\).
The fourth entry is strictly negative for either sign, excluding zero from the compact hull.
Taking half its positive distance from zero in raw coordinates as the constant and making the uniform approximation error smaller proves (1), including the trivial zero deficit case.

### Sharpness and scope of the search

The equal mixture in (2) cancels through order three, and realization allows the site counts to vary.
As a direct check, on \(n\ge2\) sites exclude one site from the block of the positive triple and a different site from the block of the negative triple.
With \(u=1/n\) the two missing degrees are \(u+(1-u)\mathbf1_{\{i=a\}}\) and \(u+(1-u)\mathbf1_{\{i=b\}}\) for \(a\ne b\).
Swapping the sites and triples negates the output and preserves the averages, so both odd errors vanish.
The total deficit is \(\delta=6(2u-u^2)\), and the second error is
\[
  6\big[2(2u-u^2)-u-(1-u)u^2\big]-18u(1-u)^2
    =18u^2-12u^3=o(\delta).
\]
This rules out a uniform three-moment local lower bound for the class.

The array implication uses the fixed compact-limit reduction for independent centered strict upper entries of variance \(1/n\) in matrix units, with the diagonal condition (D-trunc) of the linked model.
If every global order fails, testing successively longer prefixes gives a sequence with positive deficits and each fixed error \(o(\delta)\).
By (1) these deficits must eventually stay above the local threshold.
The deficits are bounded by the fixed number of active letters, so the errors tend to zero and a subsequence has positive limiting loss on some letter.
The changing-table realization then contradicts a universal mean weak converse.
Conversely a global bound forces vanishing deficits in the reduction to paired tables.
The finite search applies because exclusion at order four persists at higher orders by projection, and a global bound supplies slack for the finite sampling tests.
Termination on affirmative algebraic inputs leaves negative cases undecided.

**Sources.** The fixed inputs below cover the tree model, array reduction and search at the stated scopes.
I checked the interfaces and the finite calculations used here, taking the established array reduction as an input.
The cumulant identities are explicit polynomial definitions through order four and their required additivity is proved directly.
I found no missing substantive source for the candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_F0847_v1.md#statement) | Entire scalar class, local linear bound, sharpness and global equivalence with affirmative search. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0847_v1.md#directions) | Shared letters, all star parameters, equality and convex combinations. |
| [Finding](#finding) | [Fourth coefficient](../../claims/Yin_C_F0847_v1.md#fourth) | All four coordinates, additivity, block realization, strict sign, separation and sharpness. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-active-letter necessity for the specified scalar mean weak question only. |
| [Finding](#finding) | [Infinitesimal test](../../claims/Yin_C_F0846_v1.md#statement) | Uniform finite models, deficit, limiting hull and converse hypotheses. |
| [Finding](#finding) | [Finite search](../../claims/Yin_C_F0846_v1.md#certificate) | Global equivalence and termination for affirmative algebraic inputs. |
| [Finding](#finding) | [Star polynomials](../../claims/Yin_C_F0846_v1.md#stars) | Signed expansion, incident edge weights and compactness. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_F0845_v1.md#reduction) | Root and nested pairings, including extension to shared letters. |
| [Finding](#finding) | [Bounded signs](../../claims/Yin_C_F0824_v1.md#argument) | Paired word trace and cyclic invariance. |
| [Finding](#finding) | [Series](../../claims/Yin_C_F0840_v1.md#formal) | Full series for three unit coefficients through order four. |
| [Finding](#finding) | [Uniform approximation](../../claims/Yin_C_F0846_v1.md#upper) | Site-independent error tending to zero with the deficit. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0846_v1.md#realization) | Realizability of the two opposite triples in equal proportions. |
| [Finding](#finding) | [Tree convention](../../claims/Yin_C_F0840_v1.md#uniform) | Independent site labels and symmetric weights. |
| [Finding](#finding) | [Array reduction](../../claims/Yin_C_F0843_v1.md#statement) | Accepted compact-limit implication and tail bound for active letters. |
| [Finding](#finding) | [Changing tables](../../claims/Yin_C_F0843_v1.md#realization) | Positive limiting deficit with all limiting target moments. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0843_v1.md#finite) | Uniform approximation of finite lists of tree averages. |
