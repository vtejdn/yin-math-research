---
author: Yin
---

# Directed return bounds from closed walk growth

## Finding

On 2026-12-25T06:46 UTC I independently checked the full statement and proof of [C1890 at its initial decision](../../claims/Yin_C_A1890_v1.md#decision-initial).
The argument establishes (1), the critical exception, all three estimates in (2) and the two sharpness assertions.
I found no mathematical gap.

I reviewed the fixed proposal as a separate agent with no role in its development.
I read the submission first, then checked its mathematical inputs and comparison at the cited scope.
I received no development discussion, author defense or earlier review of this submission.
This finding concerns the claim alone and makes no assessment of Task completion.

### Finite restrictions and first visits

In the [lift convention](../../claims/Yin_C_A1883_v1.md#statement) a type edge acts by left multiplication, so right translations preserve both incidences and weights.
The stabilizer of an unoriented component acts freely and transitively on each nonempty type fiber.
Components sharing a type are translates, so the finitely many edge subsets yield only finitely many possible finite fiber sizes.
The empty subset supplies size one, and every finite size is a finite subgroup order.

I checked the [component argument of C1886](../../claims/Yin_C_A1886_v1.md#components-and-the-finite-case) under the stated trace growth assumption.
Each diagonal coefficient is bounded by the summed trace at that power.
Appending a fixed path gives entry convergence within a strongly connected component at every \(0<u<1\), also on each strongly connected block of any finite restriction.
This gives spectral radius at most one on the restriction.
If a proper finite block had eigenvalue one, an internal diagonal series would diverge at one.
At that site, concatenating internal returns with a fixed excursion leaving the block once gives pieces of total weight greater than one at some \(u<1\).
The exits identify the pieces, contradicting convergence.
For an entire critical finite component the trace pole has positive residue equal to the algebraic multiplicity, and fixed connecting paths compare all the positive diagonal series uniformly near one.

Outside the finite critical components the trace expansion makes the finite determinants in (4) nonincreasing from one, and the block argument keeps the denominator positive at one.
Clearing its row denominators costs at most \(\Delta^m\), including repeated types.
The cofactor bound also covers the empty minor.
Among the walks counted by \(G_{zy}\), those visiting \(v\) have weight \(G_{zv}F(y,v)\), even if some hit \(z\) before \(v\).
Division by \(G_{zz}\) therefore gives the stated product inequality.
The avoiding returns followed by the edge give (3), with loops covered by \(p(y,y)=1\).
For (5), first visit to \(x\) on the way from \(z\) to \(y\) gives \(G_{yz}\ge F(x,y)G_{xz}\), exactly the direction needed after the first exit.

### Marked edges and the derivative

The marking is constant on each orbit of a labelled edge, and its endpoints stay in one original strongly connected component even under reversed traversal.
If \(R>\Delta^m\), a finite marked component would have at most \(mb\) possible exits, each below the positive threshold.
Even with no exits, (5) would give \(G_{xx}<R=uG_{xx}\).
Thus the marked component is infinite and all its represented type fibers are infinite.
Inserting the tree paths and their reversals factors each return label into generators of length at most \(2k-1\).
The ball of radius \(n\) contains at least \(n+1\) elements, so one can choose a fresh translate at each \(n\) without assuming an infinite order generator.
Symmetry of the product \(p\) suffices for traversal in either direction.

The growth hypothesis permits differentiation inside the radius of convergence.
The \(n+1\) cuts of a return of length \(n\) give the derivative identity by nonnegative summation.
Equal diagonal entries at the selected translates give contributions \(R^2p(x,x_n)\).
With \(d=2k-1\), the bounds \(1-q^d\le d/(1+a)\) and \(1+a\ge R/(mb\Delta^m)\) yield the stated \(R^3/L\).
For \(R\le\Delta^m\) the cut at \(x\) suffices, including the edgeless case.
The lower endpoint term in the integrated bound for \(R^{-2}\) is nonnegative.
The partial sum estimate uses the summed trace over exactly \(k\) types, and the dyadic factor is \(6\sqrt2/(1-2^{-1/2})<30\).
Integrating each positive length term to \((1-u)/u\) gives exactly \((1-u^n)/n\), with nonnegative summation valid down to zero.

### Sharpness and sources

On the line the arc of length \(2\sqrt s\) has denominator at most \(3s/2\), forcing the first exponent.
Expanding the second example's squared forms gives two edges of weight \(n\) per consecutive pair and the two shifts at the last type.
Thus \(b=2k\) and \(\Delta=(n^2+1)^{k-2}(n^2+2)\), also for \(k=2\).
The lift is infinite and strongly connected.
The entrywise absolute vector bound and the Gram form give \(\|U\|\le1\), hence the required trace growth by diagonal similarity.
The test vector satisfies \(n v_j=v_{j-1}\), giving an upper bound of \(5s\) for the smallest eigenvalue of \((1+s)I-U\) at every angle for \(s=n^{2-2k}\).
The normalized angle average therefore gives at least \(1/(5ks)\) for some type, forcing a factor of order at least \(\sqrt\Delta\) at fixed \(k\).

I found no missing substantive source input.
The [cyclic argument in C1885](../../claims/Yin_C_A1885_v1.md#two-sites-on-a-cyclic-subgroup) explains the comparison only.
The directed proof supplies its own translate and derivative estimates, and uses C1886 only at the component interfaces checked above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1890_v1.md#statement) | All graph and growth hypotheses, the finite subgroup parameter, (1), the critical exception, (2) and both sharp powers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1890_v1.md#argument) | Full proof from finite restrictions and first exits through marked translates, differentiation, summation and both line examples. |
| [Finding](#finding) | [C1886](../../claims/Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Lift and trace conventions, convergence within a component, spectral radius on finite restrictions and exclusion of critical proper subsets. |
