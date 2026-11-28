---
author: Yin
---

# Two opposite anchor paths detect relations beyond a prescribed marked cover

## Statement

Suppose a finite generating list of a torsion-free group \(G\) admits a [complete traceless system of size two](Yin_C_A0243_v2.md#statement).
Use adapted endpoint bases for its [local pencils and anchors](Yin_C_A0254_v1.md#the-original-group-ring-matrices), retaining the original marked variables until evaluation.
Let \(F\) be free on the list positions.
Fix a marked factorization \(F\longrightarrow H\longrightarrow G\) by surjections, with \(H\) torsion-free and satisfying the complex strong Atiyah conjecture.

There are finite paths from anchor one to anchor two on each of the two local graphs whose labels agree in \(G\) and differ in \(H\).
Their concatenation, reversing the second path, gives a relator of \(G\) outside the kernel of \(F\to H\).
The path calculation below gives a signed lower bound and a cutoff determined by the actual witness and finite moments in \(H\).
Thus all relations already imposed in a suitable cover can be removed before looking for the required coincidence.
In particular start with any nontrivial freely reduced relator of \(G\), cyclically reduce it up to conjugation and write it as \(r^l\), where \(l\ge1\) and \(r\) is not a proper power.
Torsion-freeness gives \(r=e\) in \(G\).
The one-vertex presentation with the single cyclically reduced relator \(r\) satisfies the staggered hypotheses of Howie's Theorem 3.1, so \(H=F/\langle\!\langle r\rangle\!\rangle\) is locally indicable and hence torsion-free.
We use this published theorem at its stated hypotheses. [Howie, p. 643](https://ddd.uab.cat/pub/pubmat/pubmat_a2000v44n2/pubmat_a2000v44n2p641.pdf#page=3)
By the [complex theorem for locally indicable groups](../audits/literature/JZLA20/Yin_U001.md#jzla20-u001), the two paths give a further relator outside the normal closure of \(r\).
Without a restriction on the witness data the cutoff here need not be uniform.

## The mixed trace and its reference value

In the two adapted bases write \(A,B\) for the right- and left-relation pencils, \(\alpha_i,\beta_i\) for the coordinate columns and rows at the distinguished vertices.
Write \(\mathbf v,\mathbf w\) for the original row and column of basis vectors, so \(\mathbf v A=0,\ B\mathbf w=0,\ x_i=\mathbf v\alpha_i,\ z_i=\beta_i\mathbf w=y_i^*\).
Use an unnormalized trace on coordinate matrices, composed with the regular group trace.
For each evaluated group put \(P=I-AA^\dagger,\ Q=I-B^\dagger B\).
The [three constant identities](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) imply that \(P\alpha_i\beta_j Q=0\) for \(i\ne j\), and that \(D=P\alpha_1\beta_1 Q=P\alpha_2\beta_2 Q\).
In particular fix one pair of numerical matrices \(U_0,V_0\) satisfying the formal identity
\[
 \alpha_1\beta_1-\alpha_2\beta_2=A U_0+V_0 B .
\]

Over \(G\), \(\mathbf vP=\mathbf v,\ Q\mathbf w=\mathbf w\) in the affiliated algebra.
It follows that \(\tau(\mathbf vD\mathbf w)=\tau(x_1z_1)=1\).
The rectangular matrix \(\mathbf w\mathbf v\) is in tracial \(L^1\) by Hölder's inequality.
Choose a bounded rectangular \(Z\) with \(\|\mathbf w\mathbf v-Z\|_1\le1/2\), by singular-value truncation.
Since \(\|D\|\le1\), cyclicity of the trace and Cauchy--Schwarz give
\[
                   \|D\|_2\ge \gamma=\frac{1}{2\|Z\|_2}>0 .
\]
This uses the actual witness to fix a positive threshold.

Over \(H\) the division closure is a star-closed skew field, so the finite matrix kernel and range projections \(P,Q\) have entries in it.
For example Gaussian elimination gives a basis of the kernel and its Gram inverse gives the orthogonal projection.
The product of the vertical stack of \(P\alpha_i\) and the horizontal concatenation of \(\beta_j Q\) is \(\operatorname{diag}(D,D)\) in this skew field.
Its intervening dimension is one, so its rank is at most one and \(D=0\).
The diagonal equality is what makes the two diagonal blocks vanish together.

## A finite signed return beyond the cover

Take \(L>0\) larger than the squared sums of the numerical coefficient norms of each of \(A,B\), including the constant coefficients.
At every regular evaluation set
\[
 P_m=(I-AA^*/L)^m,\quad Q_m=(I-B^*B/L)^m,\quad
 D_{i,m}=P_m\alpha_i\beta_i Q_m .
\]
Write \(d_{i,m}^H=\|D_{i,m}(H)\|_2\). Both tend to zero by bounded strong convergence to the compressed products over \(H\).
Each squared norm is the identity coefficient of a finite tracial polynomial over \(H\).
Let \(b=\|U_0\|_{\rm HS}+\|V_0\|_{\rm HS}\), using the ordinary numerical Hilbert--Schmidt norms.
Choose any \(m\ge1\) such that
\[
        \frac{L b^2}{2(2m+1)}+d_{1,m}^H d_{2,m}^H<\gamma^2/2 .       \tag{1}
\]
Such an \(m\) exists and its test requires no convergence rate over \(G\).

By functional calculus \(\|P_m A\|,\|B Q_m\|\le\sqrt{L/(2m+1)}\), since \(x(1-x)^{2m}\le1/(2m+1)\) for \(0\le x\le1\).
The formal diagonal difference gives
\(\|D_{1,m}-D_{2,m}\|_2\le\sqrt{L/(2m+1)}\,b\).
In \(G\) one has \(P D_{i,m}Q=D\), hence both norms \(\|D_{i,m}(G)\|_2\) are at least \(\gamma\).
The real polarization identity and (1) now yield
\[
   \operatorname{Re}\bigl(\operatorname{Tr}\tau_G(D_{1,m}^*D_{2,m})
           -\operatorname{Tr}\tau_H(D_{1,m}^*D_{2,m})\bigr)>\gamma^2/2 .
\]
The same difference equals a finite signed word sum.
To see this, expand on \(F\)
\[
       \alpha_1^*P_m^2\alpha_2=\sum_u a_m(u)u,\qquad
       \beta_2 Q_m^2\beta_1^*=\sum_v b_m(v)v .
\]
Their product gives the mixed trace by cyclicity and the unnormalized coordinate trace.
Evaluation on each marked quotient keeps precisely the products \(uv\) equal to its identity.
Subtracting leaves
\[
 \sum_{\substack{uv=e\ {\rm in}\ G\\uv\ne e\ {\rm in}\ H}}
             \operatorname{Re}\big(a_m(u)b_m(v)\big)>\gamma^2/2.     \tag{2}
\]
There is at least one pair with positive real weight.
The first word traverses the row graph of \(A\) from one to two and the second traverses the column graph of \(B\) from two to one.
Both can use stationary steps from the identity term.
Each has length at most \(4m\) on the free marking, so the additional relator has length at most \(8m\).
If a proposed system does not supply the mass in (2) by the cutoff in (1), it is excluded.
Taking a torsion-free one-relator cover imposes no transfer claim about ranks of arbitrary matrices in its quotient.

## Normalization to the half trace

There is a weight normalization using additional walks at the starting vertices.
Let \(P_{ij}=\alpha_i^*P\alpha_j,\ Q_{ij}=\beta_i Q\beta_j^*\).
The [diagonal pairing identity](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) gives \(P_{12}Q_{21}=P_{11}Q_{11}\) in \(G\).
Both positive diagonal factors have support \(p_1\) of trace \(1/2\).
Over \(H\) all \(P\alpha_i\beta_j Q\) vanish, so both products in this equality vanish separately.
For \(\epsilon>0\), multiply by \((P_{11}+\epsilon I)^{-1}\) on the left and \((Q_{11}+\epsilon I)^{-1}\) on the right.
In \(G\) the trace of the result tends to \(1/2\) as \(\epsilon\downarrow0\), since both regularized diagonal factors \(x(x+\epsilon I)^{-1}\) are contractions converging strongly to \(p_1\).
The value in \(H\) stays zero.

Specifically let \(f_{\epsilon,k}(x)=(1+\epsilon)^{-1}\sum_{j=0}^{k-1}((1-x)/(1+\epsilon))^j\).
Use it at the corresponding diagonal entries of \(P_m,Q_m\), multiplying \( (P_m)_{12}(Q_m)_{21}\) on the two outside legs as above.
For fixed \(\epsilon,k\), taking \(m\to\infty\) gives the polynomial calculation at \(P,Q\) by bounded strong convergence.
Taking \(k\to\infty\) then gives the inverse factors uniformly on \([0,1]\).
Thus, for any \(0<\eta<1/2\), some finite \(\epsilon,k,m\) give a real signed relative mass greater than \(1/2-\eta\).
Here the order of choices is \(\epsilon\) first, then \(k\), then \(m\).
The polynomial extra factors add only closed walks on their own sides. Each decorated path has marked length at most \(2mk\).
This normalized bound uses successive limits, whereas (1) gives a reference-moment stopping criterion at the original witness normalization.

## Assessment history

### Decision relative-signed-return-on-two-opposite-paths

| Field | Value |
| --- | --- |
| date | 2026-11-28T13:56 |
| status | proved |
| reason | The two equal diagonal blocks give positive mixed trace in the original group and vanish over the reference skew field. Finite heat filters exhibit the signed difference. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A further relator outside a specified marked cover, including the maximal-root case. |
| argument | [The mixed trace and its reference value](#the-mixed-trace-and-its-reference-value) | Positive witness normalization and vanishing in the reference skew field. |
| argument | [A finite signed return beyond the cover](#a-finite-signed-return-beyond-the-cover) | The finite cutoff and the actual weighted product fibers. |
| argument | [Normalization to the half trace](#normalization-to-the-half-trace) | Successively regularized path weights with limiting excess one half. |
| dependency | [The original group-ring matrices](Yin_C_A0254_v1.md#the-original-group-ring-matrices) | Evaluation on the actual basis vectors. |
| dependency | [Lifting the three witnessed tensors](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) | Constant identities valid on each marked evaluation. |
| dependency | [The diagonal difference pairs opposite paths](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) | The corner identity and its positive diagonal supports. |
| dependency | [jzla20-u001](../audits/literature/JZLA20/Yin_U001.md#jzla20-u001) | Complex integrality of locally indicable groups. |
| review | [Relative signed return on two opposite paths](../audits/reviews/Yin_R_A0246_v1.md#relative-signed-return-on-two-opposite-paths) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-relative-signed-return-on-two-opposite-paths)
