---
author: Yin
---

# Repeated phases in widths four and five

On 30 December 2026 UTC I returned to the repeated scalar lamp in C2470 for A0006 v2 on S49, also motivated by the exchange of C692 on S42.
The original torsion-free lower bounds concern positive singular values in the summed trace.
The free comparison of C2471 at a prescribed mass requires that the lamp realize that mass.
If an integral rank hypothesis at an actual test fails over a torsion-free group, C1114 already gives a single integral example of infinite loss.
This permits first asking whether any failure of the rank comparison itself forces such a small noninteger rank at the unresolved widths.

## Two observation dimensions

Take \(I=V\cap ZW,\ J=V^\perp\cap ZW^\perp\) in the random diagonal model of C2470, where \(Z\) is a single independent circle phase at every group site, repeated on \(d\) coordinates.
The dimensions \(i,j\) use the expected diagonal traces.
Assume both are positive and that \(d\le5\).
Their local images are orthogonal, so by interchanging the sides we can assume the singleton dimension of \(I\) is at most two.
The one-dimensional case is known.
Write \(K_x\) for the image of the coordinate space at \(x\) under \(P_I\), now of dimension two.
All finite ranks are deterministic by C1376.
If \(K_x\cap K_y=0\) for all distinct sites, the local observation depends only on the variable at the same site, and homogeneity makes it constant.
The lifting proof with a single site gives the formula.

Otherwise take \(y=gx\) with \(g\ne1\).
Along every orbit of \(g\) the rank of the span of \(l\) consecutive spaces must be exactly \(l+1\).
Indeed the first rank is two and the second at most three, and rank increments decrease by submodularity.
The expected diagonal trace gives the lower bound \(li>0\) growing linearly.
Thus \(i\le1\).
This already leaves just \(i=1\) if the trace in question is an integer.

## A common line on each edge

The consecutive overlaps \(K_x\cap K_{gx}\) are lines.
At each site the two incident lines are distinct.
Coincidence is deterministic by the three-site image ranks with their rational equations, and would give a single random line along the infinite orbit, invariant in law under the shift.
Such a line cannot exist in the regular Hilbert space, since its expected diagonal trace is summable and constant on every infinite orbit.
The two lines span \(K_x\), and every finite consecutive list of edge lines is independent by the rank formula above.

The observation at a site is thus described by the two scalar values of an input on the incoming and outgoing overlapping lines.
Impose just the singleton restrictions and the equality of each edge value at both ends.
This is a covariant closed space containing \(I\) and injecting into one scalar per site by the edge values.
For \(i=1\) it equals \(I\) by trace.
It follows that there are solutions supported exactly on the two ends of any given edge.
It suffices that a single edge have such a solution almost surely.

## Extracting a scalar witness from one pair

Take sites \(1,g\), and put \(t=z_g/z_1\).
The finite-support solution gives a nonzero polynomial vector \((a(t),b(t))\) supported on the pair, in \(V\), with \((a(t),t^{-1}b(t))\) in \(W\).
This is a one-parameter finite matrix kernel even if the original projections have infinite support, by taking the finite restrictions of the ambient solution spaces.
Clear denominators and divide by a common power of \(t-1\) so the vector survives at one.
Let \(D\) be the span of every value of \(a,b\) in the coordinate space.
The translates of the coefficients of the first polynomial vector generate a subspace of \(V\cap\bar D\), those of the second a subspace of \(W\cap\bar D\).
Their sum is \(\bar D\), since for \(t\ne1\) subtraction isolates the two endpoints.
Their intersection contains the nonzero vector at one, whose translates have trace rank one by the Haar law of \(g\) and its two-site support.
Therefore the scalar defect is at least one, proving the formula when \(i=1\).
This argument also works if a one-site solution occurs.
Any remaining failure must have \(0<i<1\) on the side with observation rank two, where the edge constraints need not exhaust the intersection.

## The other widths

At width six a homogeneous obstruction comes from the three-by-three skew pencil of C1376 with three independent phases.
Implement them as conjugates of the same origin lamp by three different powers of a group element.
Each phase has coefficient rank two and so the middle width is six.
The commuting evaluation has rank two whereas the free upper rank is three by substitution of free independent conjugates.
Such a gap need not give a noninteger rank.

## Any width within one of the local rank

The observation argument gives the scalar defect exactly whenever \(i\ge a-1\) for \(a=\dim I_x\), and similarly on the other side.
If a pair of distinct sites has a nonzero overlap of the projected coordinate spaces, use the whole orbit of their difference.
The first dimension increment after \(a\) is at most \(a-1\), so positivity of the diagonal density at least \(a-1\) makes it exactly \(a-1\) at every subsequent step.
Thus \(i=a-1\).
At a site the incident lines are distinct as before.
The remaining local freedom has dimension \(a-2\).
The space satisfying just the singleton restrictions and the equality of each edge functional at the two ends injects into a scalar per edge and \(a-2\) scalars per site.
The injection can use the values of the common line inner products on both ends with their natural lengths, followed by the remaining orthogonal projection at the site, without choosing phases.
In particular its dimension is at most \(a-1\), so equality of spaces follows.
The residual local freedom therefore gives all \(a-2\) independent one-site vectors at each site.
They form a constant subspace because for a single site membership in both \(V\) and \(ZW\) is equivalent to membership in \(V\cap W\).
Remove these fixed directions from \(V,W\).
The orthogonal complement now has singleton rank two, total dimension one on the intersection and the same edge constraints.
Using the pair as before gives one further unit of defect, and restoring the singletons adds \(a-2\).
This explains the precise integer threshold at six.
In the example at six, three distinct translates of the new free letter are free, so the two different length-three group words remaining after elimination differ by a unitary with no eigenvalue one.
