---
author: Yin
---

# Analytic decomposition with the parameters first

<a id="loi95-u001"></a>
## The set assertion

I checked [Definitions 1.1 and 1.4](../../../literature/pdf/Loi95.pdf#page=2) and the [printed statement of Theorem 1.5](../../../literature/pdf/Loi95.pdf#page=4) in the [journal version](readme.md#yin), including the scan of p. 953.
The sets \(\mathcal D_n\) are projections of zero sets of polynomials in real coordinates and their exponentials, with auxiliary coordinates allowed.
Theorem 1.5 \((\mathrm I_n)\) gives a finite analytic cell decomposition of \(\mathbb R^n\) partitioning a given finite list of such sets.
Here partitioning means that each prescribed set is a union of cells.
In Definition 1.4 the one-dimensional cells are points or open intervals.
At each succeeding coordinate one takes graphs of analytic functions over previous cells or open intervals over them with analytic finite endpoints where present.
The functions extend analytically to open neighborhoods and have graphs in the indicated class.
The projections of a decomposition onto all but the last coordinate give a decomposition again.

For a family of sets put the parameter coordinates first.
After fixing their values, each cell has either empty fiber or a single connected real analytic manifold in the remaining coordinates.
This follows by induction from the graph and open interval descriptions, using the restricted analytic functions.
An open interval over a connected base stays connected, for example by a continuous section and paths in each interval.
In particular the number of such pieces in any one fiber is bounded by the original number of cells.
Each piece is a fiber of a fixed set of the same class, so one may intersect it with another family using fresh parameters and apply the assertion again.
Products, intersections and projections needed here use only auxiliary coordinates and sums of squares for simultaneous equalities.
Strict positivity of \(u\) can be written \(u v^2=1\) with an auxiliary real \(v\).

I accept the set assertion at statement and application depth.
Loi attributes the theorem to van den Dries and Miller and gives among the proofs [his own reference 9](../../../literature/pdf/Loi95.pdf#page=21).
The formulation used here is that of an author of a cited proof.
I did not inspect the underlying proof, the earlier book notes or a proof for expansions by all restricted analytic functions.
No function selection or closure under arbitrary quantifier alternations is needed.

## A missing condition in the function assertion

As printed, part \((\mathrm{II}_n)\) on [p. 953](../../../literature/pdf/Loi95.pdf#page=4) asks only that the domain of the function be in the given class.
This fails for the characteristic function of the rational numbers on \(\mathbb R\), which is discontinuous on every nonempty open interval.
One must at least restrict the functions, as by asking for the graph to be definable.
I do not use part II or infer a defect in the set assertion from this omission.
