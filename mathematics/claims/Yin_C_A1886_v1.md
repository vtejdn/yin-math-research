---
author: Yin
---

# Bounding the logarithmic return series by counting exits from finite walks

For a nonnegative integral directed walk divided by a positive integral diagonal, control of the exponential growth of closed walks suffices to bound the sum of their weights divided by length.
The only obstruction at growth rate one comes from a finite strongly connected component of the lifted graph whose walk matrix has eigenvalue one.
This uses no restriction on the group and no norm bound on powers of the walk.
The proof counts how often a long path leaves translates of the support of a fixed closed walk.

I obtained the bound on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It concerns the return series in [C1883](Yin_C_A1883_v1.md#disjoint-cycles).
The argument uses first visits, but now works with individual entries of the walk series even when it diverges in operator norm.

## Statement

Let \(\Gamma\) be any discrete group and \(I\) a finite set of types.
Use a directed multigraph as in [C1883](Yin_C_A1883_v1.md#statement), with an edge \(e:i\to j\) of label \(g_e\in\Gamma\) and positive integral weight \(w_e\) from column \(i\) to row \(j\) in \(W\).
Let \(D=\operatorname{diag}(d_i)\) with positive integers \(d_i\), and put \(K=D^{-1}W\).
The lifted graph has sites \((i,h)\) and edges to \((j,g_e h)\) of weight \(k_e=w_e/d_j\).
Use the summed group trace \(\mathrm t\).
Assume just
\[
             \limsup_{n\to\infty}\big(\mathrm t(K^n)\big)^{1/n}
                              \le 1 .                              \tag{1}
\]
Call a finite strongly connected component of the lifted graph critical when its internal \(K\)-matrix has eigenvalue one.
Here and below a component is maximal unless a restriction is specified.
If there is no critical finite component, then
\[
           \Phi(I):=\sum_{n\ge1}\frac{\mathrm t(K^n)}n
                            \le\sum_{i\in I}\log d_i .              \tag{2}
\]
If there is such a component, \(\Phi(I)=+\infty\).

The contributions can be separated by orbits of components under right translations.
In particular the bound in (2) holds on the types belonging to orbits of infinite components even when other components are critical.
Within (1) the proof gives the same bound on every principal restriction in the absence of a critical finite component.

## Argument

### Components and the finite case

For \(J\subseteq I\) let \(\Phi(J)\) use the principal matrix \(K[J]\), and use \(\Phi_u\) when the edge weights are multiplied by \(0<u<1\).
Each trace of a power is the sum of weights of closed walks with specified initial type and initial group coordinate one, summed over these types.
Thus (1) holds on restrictions, and the series for \(\Phi_u\) converges.
The empty set has value zero.

Each orbit of strongly connected components of the lifted graph occupies a set of types disjoint from all other orbits.
Indeed two components meeting the same type can be translated to intersect and hence coincide after translation.
Every closed walk stays in a single component.
Hence \(\Phi_u\) is the sum of the series on these disjoint sets of types, and the same holds for \(\Phi\).

Suppose a component \(C\) is finite and has type set \(J\).
Its right stabilizer has finite order \(d\) and acts freely and transitively on the sites of each type in \(C\), by the intersection argument.
Write \(K_C,D_C,W_C\) for the finite matrices there.
The contribution uses \(1/d\) times the ordinary trace of \(K_C^n\) at each power.
For each \(u<1\) positive the diagonal series for \(uK_C\) converges by (1).
Every off-diagonal entry series converges as well, since appending a fixed path of positive weight back to the initial site bounds it by a constant times a diagonal series.
Hence \(uK_C\) has spectral radius less than one by finite dimensionality, and the ordinary trace series gives
\[
           \sum_{i\in J}\log d_i-\Phi_u(J)
                   =d^{-1}\log|\det(D_C-uW_C)|.
\]
At \(u\uparrow1\) the determinant is either a nonzero integer or zero.
This proves both conclusions on finite components.

Moreover a finite strongly connected set with eigenvalue one for its internal matrix cannot be properly contained in any larger strongly connected component.
Indeed its internal walk series has an entry diverging as \(u\uparrow1\) by the eigenvalue, hence a diagonal entry diverging by appending an internal path.
At that site take a fixed excursion leaving the set once and returning once, by strong connectivity of the two sets.
Concatenate any internal return at this site with that excursion.
For some \(u<1\) the sum of the resulting weights exceeds one.
Concatenating \(n\) such pieces gives distinct walks for distinct choices, since the exits locate the fixed excursions and the pieces between them.
Their total weight grows exponentially in \(n\), contradicting finiteness of the entire diagonal series at that \(u\).
Consequently in the absence of a critical finite component no principal restriction has one.

We prove (2) by induction on the number of types, starting with the empty set.
By the preceding reductions it remains to consider a single orbit of infinite components, with (2) known on all proper subsets of \(I\).

### An edge and the translates it leaves

Fix \(u\in(0,1)\) and give a walk the product of its \(u k_e\).
For sites \(x,y\) in the same component, let \(G_{yx}\) be the total weight of walks from \(x\) to \(y\), including empty walks.
These entries are finite by (1) and the fixed return path argument.
For distinct such sites let \(F(x,y)\) be the total weight up to a first visit to \(y\) from \(x\).
Then \(F(x,y)=G_{yx}/G_{yy}\), and \(G_{zx}\ge G_{zy} F(x,y)\) by the same decomposition.
In particular along a closed path of successive distinct neighbors the product of these first-visit weights is at most one, by taking \(z\) to be its starting site.

For an edge from \(x\) to \(y\ne x\), write \(G^{\neg y}_{xx}\) for the return series at \(x\) with \(y\) forbidden.
An arbitrary such walk followed by this edge gives
\[
             \log F(x,y)\ge\log(u k_e)+\log G^{\neg y}_{xx}.          \tag{3}
\]
To express the last term, let \(L\) run over closed walks of positive length based at group coordinate one, with all possible initial types.
Keep their initial positions distinguished.
Write \(S_L\) for the finite set of their visited sites and \(\mu_u(L)\) for their weight divided by their length.
Then
\[
 \log G^{\neg y}_{xx}
   =\sum_L \mu_u(L)
              \#\{h\in\Gamma:x\in S_L h,\ y\notin S_L h\}.          \tag{4}
\]
Indeed in a finite induced graph with \(y\) deleted, the diagonal inverse entry at \(x\) equals the determinant after also deleting \(x\) divided by the determinant before deleting it, for the identity minus the weighted walk.
The logarithmic expansion is therefore the sum over rooted closed walks visiting \(x\) and avoiding \(y\), with weight divided by length.
The expansion converges since every finite induced walk series at this \(u\) is bounded entrywise by the full series for mutually reachable pairs on each strongly connected block, as in the finite calculation above.
Exhaust the connected region of \(x\) by finite sets and use nonnegative convergence on both sides.
Every rooted walk counted on the right is a unique translate of one with initial coordinate one, even when its support set has symmetries.
This proves (4).

### Long paths and the cost of each level

Fix a site in an infinite component.
Go to sites of arbitrarily large directed distance from it by simple directed paths and come back by simple directed paths.
Such sites exist by finite degree, and both paths exist by strong connectivity.
On the concatenated closed path \(P\) let \(m_i\) count departures from type \(i\), and set \(M=\max_i m_i\).
Along a subsequence \(M\to\infty\) and \(m_i/M\to a_i\) simultaneously, with \(\max_i a_i=1\).

For each fixed \(L\) sum the counts in (4) over successive edges of \(P\), with repetitions, calling the result \(b_P(L)\).
For every type \(i\) visited by \(L\),
\[
                         b_P(L)\ge m_i-2|S_L|.                       \tag{5}
\]
To see this, choose one site of type \(i\) in \(S_L\).
On one simple part of \(P\) translate that site to each departure site of type \(i\).
These translations are distinct by simplicity and freeness on sites.
Unless the final site of this part belongs to the translated support, a later step or the departure itself must leave that translate.
At most \(|S_L|\) translations contain that final site.
Do the same on the other simple part, whose edge positions are counted separately.
This proves (5).

Multiplying the first-visit inequalities around \(P\), using (3) and (4), gives
\[
       \sum_L \mu_u(L)b_P(L)
           \le -\sum_{e\in P}\log(u k_e)
           \le \sum_i m_i\log(d_i/u)
\]
since every \(w_e\ge1\) and arrivals have the same counts as departures.
Divide by \(M\), use (5) and Fatou's inequality, and then increase \(u\) to one.
Writing \(\mu_1\) for the weights at one, we have
\[
      \sum_L\mu_1(L)\max_{i\text{ visited by }L} a_i
                        \le\sum_i a_i\log d_i .                     \tag{6}
\]
In particular no uniform bound on the sizes of the supports in (5) is required.

For \(0\le s<1\) put \(I_s=\{i:a_i\le s\}\).
It is a proper subset since some \(a_i=1\).
Integrating the induction bound on \(I_s\) gives
\[
   \sum_L\mu_1(L)\left(1-\max_{i\text{ visited by }L}a_i\right)
                 =\int_0^1\Phi(I_s)\,ds
                 \le\sum_i(1-a_i)\log d_i .
\]
Addition to (6) proves (2).
For the additional assertion on infinite components alone, apply this result to their union of type sets, where the original infinite components remain intact.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:23 |
| status | open |
| reason | The exit count and induction for the lifted graph await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper bound on the logarithmic return series under the closed walk growth condition, with the precise exception among finite components of the lift. |
| argument | [Argument](#argument) | Finite critical blocks, the diagonal inverse in a deleted graph, counting exits along two simple paths and induction by visit frequencies. |

### Decision reviewed-logarithmic-returns

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:26 |
| status | proved |
| reason | I accept the proof after R1849 confirmed the counting with repeated translates, exclusion of finite critical subsets and the induction on the levels of the visit frequencies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper bound on the logarithmic return series under the closed walk growth condition, with the precise exception among finite components of the lift. |
| argument | [Argument](#argument) | Finite critical blocks, the diagonal inverse in a deleted graph, counting exits along two simple paths and induction by visit frequencies. |
| review | [R1849](../audits/reviews/Yin_R_A1849_v1.md#finding) | Independent inspection of the full return bound including all restrictions and the divergence criterion. |
