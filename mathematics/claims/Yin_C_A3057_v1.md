---
author: Yin
---

# Superlinear inverse growth is enough at the noncentral sites

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC how many blocks of C3056 can be tested at a fixed word length.
A second moment calculation inside a block of fixed size suffices for this purpose.
The resulting exponent keeps the actual number of available images up to fixed factors.

## Statement

### Counting one site at a time

Take the permutation action and row Gram of C3056, with arbitrary lamps of torsion-free center and arbitrary commuting automorphisms by \(J\).
Thus the positions are supported on \(F\), a set of at most \(s\) sites of infinite orbit, and there are at most \(m\) positions.
Write \(M_N\) for the words of length through \(N\) in \(a^{-1},b^{-1}\), including the identity.
Use the same tested sites as C2997, namely the \(v\in F\) with both properties below.

* Some ratio \(g_i g_j^{-1}\) takes a noncentral value there.
* The stabilizer \(\Gamma_v\) has at most \(2s^2\) conjugates.

For \(N\ge1\) set
\[
            g(N)=\min\left(\{2^N\}\cup
                       \{|M_N v|:v\text{ tested}\}\right) .
\]
For \(P\) a positive contraction satisfying C3056 (2) with \(E_K P\ge\kappa I\), there are \(A,C,c>0\) such that
\[
         \tau\mathbf1_{[0,e^{-t}]}(P)
              \le C\exp(-c\, g(\max(1,\lfloor A\log t\rfloor)))
                                          \qquad(t\ge1).              \tag{1}
\]
They can depend only on \(s,m,k,w,b_0,d,\kappa\) of C3056.
No scalar kernel bound is required.

In particular
\[
                       g(N)/N\longrightarrow\infty                   \tag{2}
\]
gives all positive logarithmic moments for the normalized matrix.
For example \(g(N)\ge c_0 N^{1+\delta}\) for all large \(N\), with \(\delta>0\), gives an upper bound \(C'\exp(-c'(\log t)^{1+\delta})\) for \(t\ge1\).
An exponential lower bound on \(g\) gives a stretched exponential upper bound in \(t\).
The conclusions are uniform over families with a common lower bound giving the stated growth.

### Original forms

For the unnormalized \(X=A_*A_*^*\) of C3056, still satisfying the quadratic inequality, (2) gives the common kernel with \(E_K X\), transfer of finiteness of logarithmic moments off zero at every positive order and finite relative loss.
The integral formula of C3056 (4) holds, with uniform loss at common lower growth as above and fixed \(s,m,k,w,b_0,d\).
The exact scaled identity of C2980 v2 with injective \(X\) and \(d>0\) forces \(\eta=d\), excluding square factors and equal initial projections of the polar factors.

## Argument

### Choosing the number of blocks

Use the first restriction \(P'\) of C3056.
It suffices first to bound the tail of \(P'\) with its at most \(m\) positions and width at most \(mw\).
It still satisfies the quadratic inequality and has diagonal sum at least \(\kappa I\).
Take the invariant set \(\Omega_*\) formed by the orbits of all tested sites.
Outside \(\Omega_*\) the entries of all new positions are central.
Indeed they are ratios of the original entries, and any noncentral value with more than \(2s^2\) conjugates of the stabilizer was removed in the first restriction.
Include in \(\Omega_*\) the full orbits even if only some points of such an orbit were tested.
This ensures that translations of the two kinds of coordinates never overlap.

Set \(H=(2s^3)!\) as before.
For any \(x\in\Omega_*\) there is a tested \(v\) with conjugate stabilizer.
The finite permutation action by conjugation on the stabilizers here has at most \(2s^3\) points and image of order at most \(H\).
An inverse word \(f\) of length at most \(H-1\) sends \(\Gamma_x\) to \(\Gamma_v\) by conjugation, since inverse letters generate the finite image as a monoid.
Thus \(\Gamma_{fx}=\Gamma_v\), and equality of images of \(fx\) by any two words is equivalent to equality of their images of \(v\).
Consequently
\[
                        |M_{N+H}x|\ge g(N).
\]

Fix
\[
             L=32m^2,\qquad
             n=\left\lfloor\frac{g(N)}{4H b_0s^2 L}\right\rfloor .
\]
Every tested site has at least \(N+1\) images by the argument of C3056, so we may take \(N\) uniformly large enough to have \(n\ge1\) and \(n\ge g(N)/(8H b_0s^2 L)\).
In the array construction of C3056 use \(F\cap\Omega_*\) in place of \(F_0\) and \(F\setminus\Omega_*\) in place of \(F_1\).
For each stabilizer representative in \(\Omega_*\) start with inverse words of length through \(N+H\).
After correction to the kernel of the permutation action there are at least \(g(N)/H\) choices giving distinct images of that representative.
Thus the first probability bound needed there is \(H/g(N)\le1/(4b_0s^2 n L)\).
The independent suffix for the other sites uses only their infinite orbits, with the same bound \(1/(4b_0s^2 L)\) as before.
Both union bounds and the tuple correction apply.
Hence we have the two direct product requirements of C3055 and the lengths are at most
\[
                2s^3(N+2H)+2\lceil18(4b_0s^2 L)^2\rceil+b_0-1
                           =D_1 N+D_2                               \tag{3}
\]
with \(D_1=2s^3\).
If there are no tested sites the first part of the word is empty and the same bound holds.

### One fixed cut inside each block

Let \(r\le m\) be the actual number of positions \(g'_i\) of \(P'\), and \(x_i=g'_1(g'_i)^{-1}\).
Use \(R=(x_1,\ldots,x_r)\) and \(C_0=R^*R/r\) as in C3055.
It is a projection of normalized trace \(1/r\).
Its entrywise scalar regular trace is \(I_r/r\) by distinctness.
For \(M_j\) of C3055, with \(r\) in place of its \(m\), let \(\sigma\) be the normalized trace on the \(r\) inputs.
The \(L\) independent copies in the unconditional law of \(M_j^*M_j\) give
\[
           \sigma\big((M_j^*M_j-I_r/r)^2\big)
                     =L^{-1}(1/r-1/r^2).
\]
Indeed products of the centered entries in different copies have zero trace.
For \(u=1/\sqrt{2r}\) the spectral mass of \(|M_j|\) through \(u\) is at most \(4r/L\le1/(8m)\) by this second moment.
C3055 (1) with its \(b=1/(2m)\) and at most \(Lm\) frequencies per block gives
\[
      \sigma\mathbf1_{[0,u e^{-T}]}(M_*)
                \le 4\,2^{-n}+C_0' n e^{-c_0'T}
                                    \qquad(n e^{-T/2}\le1/2),        \tag{4}
\]
where \(M_*\) is the square root of the average of the block Grams.
All constants in (4) are uniform at fixed \(m\).

### Word length and the original cutoff

For large \(t\), take
\[
          N=\lfloor A_0\log t\rfloor,\quad
          A_0=\frac1{4D_1\log2},\qquad T=t^{1/2}.
\]
Thus \(n\le2^N\le t^{1/4}\) and \(2^{-D_1 N-D_2}t\ge2^{-D_2}t^{3/4}\).
For large \(t\) the condition of (4) is met and
\[
          r^{-1}\exp(2d-2^{-D_1 N-D_2}t)<\kappa u^2 e^{-2T}.
\]
Therefore the last projection comparison in C3055 applies to \(P'\) at \(e^{-t}\), giving a bound by the right side of (4) times at most \(m^2w/k\).
Because \(n\ge g(N)/(8H b_0s^2 L)\) and \(g(N)\le t^{1/4}\), this is at most \(C_1\exp(-c_1 g(N))\) for uniform positive constants.

The first restriction keeps the kernel and transfers this cut back to \(P\) using \(2^{-l'}t-2d\) in place of \(t\), with \(l'\le144s^4\).
The bound for \(P'\) excludes a kernel.
For large \(t\), the logarithm of the changed parameter is at least \(\tfrac12\log t\).
Thus monotonicity of \(g\) gives (1) with \(A=A_0/2\), enlarging the constant on the initial bounded interval.
The latter enlargement is uniform since \(g(N)\le2^N\).

Under (2) the right side of (1) is eventually smaller than \(t^{-p}\) for each fixed \(p>0\).
Integrating against \(q t^{q-1}\) with \(p>q\) proves the moment assertion.
The two more specific rates follow by substitution into (1).
The return to the original forms is exactly the last normalization and loss argument of C3056 with these moment estimates.
It only fills a kernel at an existing position, leaves the tested sites unchanged and gives a common lower bound for the normalized diagonal.

The improvement over C2997 uses its distribution at the tested sites but counts the independent blocks by (4) before changing the spectral parameter.
For example, the numerical lower estimate \(g(N)\ge N\log(N+1)\) for all large \(N\) would already suffice for (2).
This is a sufficient estimate and makes no assertion about which growth rates are realized.

## Current assessment

[Selected decision](#decision-reviewed-superlinear)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative tail at the actual inverse image count of the tested sites, all positive orders for superlinear growth, and finite loss relative to the original finite-orbit restriction. |
| argument | [Argument](#argument) | Use a finite correction for conjugate stabilizers, choose the block count at the given length, estimate the unconditioned Gram at one fixed threshold by a second moment and then apply conditional projections. |
| dependency | [C3056](Yin_C_A3056_v1.md#decision-reviewed-scalar-test) | First restriction, word construction with two support requirements, and return from the normalized form. |
| dependency | [C3055](Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) | Conditional projection estimate (1) and the last projection comparison at the specified length. |
| support | [C2997](Yin_C_A2997_v1.md#decision-reviewed-site-growth) | Which sites are tested and the earlier polynomial and exponential growth criteria. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact identity and loss convention, retained on returning from the normalization. |

### Decision reviewed-superlinear

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:57 |
| status | proved |
| reason | A fixed number of copies in each block suffices at the second moment threshold. R3052 checks the growth dependence and the uniform transfer. The closing comment now refers expressly to a sufficient numerical estimate, since the finite set of stabilizers restricts the possible actual growth rates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantitative tail at the actual inverse image count of the tested sites, all positive orders for superlinear growth, and finite loss relative to the original finite-orbit restriction. |
| argument | [Argument](#argument) | Use a finite correction for conjugate stabilizers, choose the block count at the given length, estimate the unconditioned Gram at one fixed threshold by a second moment and then apply conditional projections. |
| dependency | [C3056](Yin_C_A3056_v1.md#decision-reviewed-scalar-test) | First restriction, word construction with two support requirements, and return from the normalized form. |
| dependency | [C3055](Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) | Conditional projection estimate (1) and the last projection comparison at the specified length. |
| support | [C2997](Yin_C_A2997_v1.md#decision-reviewed-site-growth) | Which sites are tested and the earlier polynomial and exponential growth criteria. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact identity and loss convention, retained on returning from the normalization. |
| review | [R3052](../audits/reviews/Yin_R_A3052_v1.md#finding) | Independent review of both assertions, the exact count in the tail bound and the qualification on interpreting superlinear growth. |
