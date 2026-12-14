---
author: Yin
---

# Failure of the maximum in the filtration argument for dyadic heights

The main agent and the researcher who developed [C526](../claims/Yin_C_A0526_v1.md#statement) examined this obstruction for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on 14 December 2026 UTC.
The delegate observed the increasing ideals from the individual roots \(2^{1/2^j}\).
The variation below keeps a positive limiting logarithm and exhibits failure of the maximum in [the reduction modulo a submodule](../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule).
It is an exploratory test, without independent proof review.

## A module with no best representative

Use \(H=\mathbb Z[1/2]\) additively, writing \(x^r\) for the corresponding group element.
Let
\[
        S=\mathbb C H,\qquad R=S((u)),\qquad R_+=S[[u]]
\]
with a central variable \(u\) of ordinary integer degree.
These are the coefficient and series rings for the direct product with an infinite cyclic group ordered first by its cyclic coordinate.
For \(j\ge0\), let \(Z_j\) be the \(2^j\) complex roots of \(Y^{2^j}=2\).
They form a binary tree under squaring.
Start with \(E_0=Z_0\) and for \(j\ge1\) take as \(E_j\) the preimages in \(Z_j\) of \(E_{j-1}\), removing exactly one of these preimages at each even \(j\).
There are always enough elements, since
\[
          |E_j|/2^j=1-\sum_{1\le 2i\le j}2^{-2i}\ \longrightarrow\ 2/3.
\]
Put
\[
            f_j=\prod_{z\in E_j}(x^{2^{-j}}-z).
\]
Then \(f_j\) divides \(f_{j-1}\), with strict enlargement of the principal ideal at each even \(j\).
Indeed factor each quadratic in the next variable, and observe that an omitted linear factor is not invertible even in \(S\).
The width of a finite nonzero Laurent sum in the ordered exponents is additive on products, whereas a unit must have width zero.
The same ideal inclusions are strict over \(R\) by comparison of the constant coefficient in a putative divisibility identity.

The union
\[
          P=\bigcup_{j\ge0} f_j R
\]
is a right \(R\)-submodule of \(R\), hence also a right \(R_+\)-submodule.
It is not finitely generated over \(R\) since any finite list belongs to a single stage.
The element \(y=\sum_{i\ge0} f_{2i}u^i\) is outside \(P\), since each fixed stage fails to contain a later coefficient.
Every finite truncation belongs to \(P\).
Consequently the least occupied degree of a representative in \(y+P\) can be raised beyond every integer, but no representative attains a largest such degree.
In particular, even inside the cyclic module \(R/f_0R\) the submodule \(P/f_0R\) need not be finitely generated.

## The logarithmic test

Use the usual order on the powers of \(u\) and the **reversed** real order on \(H\), so the least coefficient of each factor of \(f_j\) is one.
This order does not affect the preceding calculations.
With the ordinary group logarithm and least coefficient from [C517](../claims/Yin_C_A0517_v1.md#statement) one has
\[
                 \ell_H(f_j)-\log|c(f_j)|
                       = |E_j|\,2^{-j}\log 2 .
\]
Indeed \(|z|=2^{2^{-j}}>1\).
To compute the ordinary logarithm use the usual order on \(H\), since it does not depend on the order.
Divide \(x^{2^{-j}}-z\) by \(-z\) to obtain a polynomial and an actual geometric inverse both supported at nonnegative powers with constant one.
The [regularized comparison in C517](../claims/Yin_C_A0517_v1.md#a-bound-from-compatible-supports) on both, followed by multiplicativity, gives logarithm zero for the normalized polynomial.
The logarithm of the original factor is \(\log|z|\), which proves the displayed formula in the reversed order.
The loss in passing to smaller principal defects need not exhaust the first positive defect.

The example rules out using Noetherianity or existence of a greatest representative on arbitrary submodules with the same proof.
It does not refute an additive weight on a different class, and the original group here is abelian.
The positive result of [C518](../claims/Yin_C_A0518_v1.md#statement) already treats this example by two real characters.
