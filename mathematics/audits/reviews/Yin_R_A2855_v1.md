---
author: Yin
---

# Independent review of short vectors and triangles at identity coefficient three

## Finding

At 2027-01-01T03:43 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2866 v1](../../claims/Yin_C_A2866_v1.md#statement).
The agent had no role in proof development and received the fixed mathematics and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), followed by the comparison passages identified below.
No prior findings, development discussion or author defenses were consulted.
All three assertions hold with their stated hypotheses.
In particular the triangle test does not require injectivity.

### Short vectors

For \(X=T^*T\), the polar factor \(U\) belongs to the group von Neumann algebra.
Injectivity gives \(U^*U=I\), and faithfulness and finiteness of the trace then give \(UU^*=I\).
On the dense range of \(X^{1/2}\) it intertwines real conjugation and all right translations.
Thus \(U^*\delta_e\) has orthonormal translates and its pairings with \(v_g\) are the integral coordinates \((T\delta_g)(e)\).

Conversely, translates of a nonzero vector by distinct elements cannot attain equality in Cauchy–Schwarz.
Otherwise a nontrivial translation would preserve a real line, contradicting decay of the matrix coefficient along its distinct powers.
For a unit vector with integral correlations this gives orthogonality.
The map \(g\mapsto hg^{-1}\) is bijective, so the projection onto the closed span of the orbit preserves the norm of every \(\delta_h\).
This proves completeness even for an uncountable group.
The coordinate map taking \(u\cdot g\) to \(\delta_g\) intertwines right translation, so the image of \(v_e\) supplies the left convolution columns for all \(v_h\).
Integral coordinates of squared norm three give exactly three signs, and the Gram operator is \(X\).

For squared norm two, an orthogonal orbit instead gives integral coordinates for \(\sqrt2 v_e\), hence a finite integral factor of \(2X\).
Its augmentation would square to \(2\bmod 4\) because nonidentity terms occur in inverse pairs.
Otherwise decay and integrality leave finitely many nonzero correlations, of modulus one away from the identity.
Along the chosen last power \(t\), higher powers and their inverses give zero, so the signed Gram matrix agrees with that of the bilateral consecutive differences.
Their dense span yields an isometry onto the closed span of the \(w_j\).
The sums corresponding to \(e_0-e_{N+1}\) converge weakly to the image of \(e_0\).
Translating the sums preserves all integral pairings with \(v_h\) and \(w\cdot g\) by simultaneous right translation.
Taking one weak limit with a fixed test vector and then the other establishes the unit vector criterion without interchanging two limits.
For a finite integral column the same pairing conditions follow by bilinearity, and injectivity excludes zero energy for a nonzero column.
The four-site configuration would give energy \(12-2\cdot5=2\), as claimed.

### Compressions and the norm threshold

With the inner product linear in the second variable, sites \(sp^i,p^j\) contribute \(x_{sp^{i-j}}z^{i-j}/N\), and \(sp^i,sp^j\) give the label \(sp^{i-j}s^{-1}\).
The cosets are disjoint, and the multiplicity at difference \(k\) is \((N-|k|)_+\).
Finite support gives the indicated limit and positivity gives (1).
At \(z=-\epsilon_p\) the example gives \(B_{s,p}=2\epsilon_s\) and \(A_p=1\), requiring a nonidentity label in \(sHs^{-1}\).

For the triangle the cross coefficient in the square at \(a^{-1}b\) is \(\epsilon_a\epsilon_b\).
The opposite sign gives \(6-T^*T\).
Restriction to \(K\) preserves the norm by decomposition into right cosets.
In the rank-two abelian case the generators are a basis and the character boxes give norm three.
In the cyclic case equal gaps would repeat an inverse pair.
Hence \(n/\gcd(m,n)\ge3\), and the closest rotated point to \(1\) has argument of modulus at most \(\pi/3\).
The finite interval vectors give squared norms tending to \(|2+\delta z^m|^2\ge7\) there.

For the third nonabelian choice left multiplication by \(\alpha a^{-1}\) gives \((p,q)=(c,a^{-1})\) with \(p^{-1}q=b^{-1}\).
For every choice put \(r=p^{-1}q\).
Noncommutativity excludes \(q,r\) from \(H\).
The labels \(q^{-1},r^{-1}=q^{-1}p\) lie in \(q^{-1}H\), while \(q,r\) enter precisely when \(q^2\in H\) and \(qr=pr^2\in H\), respectively.
For the other diagonal the membership test conjugates by \(q\), giving \(qpq^{-1},q,qp^{-1}\).
Thus without a collision the matrix for \(6-T^*T\) at \(z=\gamma\) has diagonal \(1,3\) and off-diagonal \(-\delta(1+\gamma z)=-2\delta\).
Testing its unit eigenvector on each finite pair bounds the infimum of the full quadratic form over unit vectors from above by \(2-\sqrt5\).
This yields \(\|T\|^2\ge4+\sqrt5>6\) without presuming positivity of that matrix.

### Collisions and scope

Either square in \(H\) commutes with its base and with \(p\), which generate \(K\).
If no square is central, the two conjugation relations give \(bab^{-1}a^{-1}=a^{k-1}=b^{1-l}\).
Conjugating this central element by \(b\) yields \(a^{(k-1)^2}=e\), forcing commutativity.
Once a central square is chosen as \(p^2\), the first collision would force \(p^{2k}=p^2\), hence again commutativity.
The remaining collision therefore gives a second central square.

For \(d=uv\), the identity \(vu=u^2v^2d^{-1}\) makes \(d\) and \(vu\) commute.
If \(d^m\) were central for some \(m>0\), conjugating by \(u\) would give \(d^m=(vu)^m\), hence \((d(vu)^{-1})^m=e\), contradicting noncommutativity by torsion-freeness.
Thus modulo \(C\) the image of \(d\) has infinite order, and inversion by \(u\) separates the two normal forms.
They give arbitrary signs on \(u,v\), hence the required signs on \(a,b\).
The two forms have disjoint lifts indexed uniquely by the central coordinate.
Left multiplication by \(u\) introduces only \(e,u^2\), while \(vd^j=ud^{j+1}u^{-2}\) and \(vud^j=d^{j-1}u^2v^2\).
Fixed shifts lose a fraction \(O(1/N)\) of the boxes, also for fixed words by the triangle inequality for symmetric differences.
The character vectors therefore give norm three.

The spectral substitution \(t\mapsto t^2\) preserves the omitted-zero convention and doubles the logarithm even at negative infinity.
The cyclic example has symbol \(4(\cos\theta+1/4)^2+3/4\) and augmentation seven, excluding an integral square.
These conclusions leave both general lower-bound questions open.

The [C2550 statement](../../claims/Yin_C_A2550_v1.md#statement) and [C2651 statement](../../claims/Yin_C_A2651_v1.md#statement) match the two comparisons.
The [cyclic argument in C2550](../../claims/Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic) supplies the attributed difference construction, justified afresh here.
I found no missing substantive source input.
This finding covers C2866 alone and does not certify those earlier proofs or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2866_v1.md#statement) | All three assertions, including the distinction between injectivity and positive semidefiniteness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2866_v1.md#argument) | Entire proof, including both directions of the short-vector criterion, all coset and collision cases, the norm bound, examples and logarithmic scope. |
