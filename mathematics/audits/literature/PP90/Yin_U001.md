---
author: Yin
---

# Algebraic elements and finite conjugacy-class sums

<a id="pp90-u001"></a>
## Original and inspected scope

The source is Passi and Passman, *Algebraic elements in group rings*, Proceedings of the American Mathematical Society 108 (1990), no. 4, 871–877, in the [journal edition identified in the source notes](readme.md#yin).
The first-page statement of Theorem 1, printed page 871 / PDF page 1 of the public institutional deposit, was read directly on 2 December 2026.
The proof and subsequent results were not inspected.
This record retains a statement-level comparison and its immediate nilpotent specialization, not a proof review or an adopted new input to C383.

<a id="finite-class-boundary"></a>
## Theorem 1 and the nilpotent specialization

Let G be any group and let \(\xi=\sum_g \xi_g g\in\mathbb C[G]\) satisfy \(f(\xi)=0\) for a nonzero complex polynomial f.
For a conjugacy class C put \(\xi_C=\sum_{g\in C}\xi_g\), and let R be the maximum modulus of the complex roots of f.
Theorem 1 gives the bound
\[
                    \sum_C \frac{|\xi_C|^2}{|C|}\le R^2,
\]
with \(1/|C|=0\) for an infinite conjugacy class.
Only finitely many class sums can be nonzero because \(\xi\) has finite support.
No torsion-freeness or linearity of G is a hypothesis of this statement.

If \(\xi^m=0\), choose \(f(t)=t^m\), so R=0.
All summands are nonnegative, and the weight for each finite conjugacy class is positive.
Consequently \(\xi_C=0\) for every finite conjugacy class C.
The inequality places no restriction on the sum over an infinite conjugacy class, whose weight is zero.
Here finite refers to class cardinality, not to the order of its group elements.

This scope is different from the [Bass linear-group conclusion](../Bas76/Yin_U001.md#scalar-route), which gives vanishing on every conjugacy class when the group has a faithful finite-dimensional linear representation over any field.
The Passi--Passman inequality is retained only to distinguish those scopes; it supplies no premise to that Bass argument or to the actual-group deductions in C383.
