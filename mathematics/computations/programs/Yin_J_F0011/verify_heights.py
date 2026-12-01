"""Exact elimination for the Wigner pulse at every nonzero imaginary height."""

from sympy import Poly, Rational, cancel, factor, fraction, resultant, symbols


def verify():
    s, u, y, x = symbols("s u y x")
    common = u * ((1 + s) * u + 1)
    b = 2*s / ((1 + 4*s) * common)
    F = ((1 + s)*u**2 - 1) / common
    g = factor(2 - (F + 3*b/2) / (1 + s))
    c = factor(b * (1 + 4*s) * g / (2*s))
    w = factor(b * (1 + 4*s) * (s*F + (s - Rational(1, 2))*b) / (2*s*(1 + s)))
    ad = factor((s + (s - Rational(1, 2))*b**2 + s*w) / (1 + s))
    ad4 = factor((s - 3*b**2/4 - (2 - g)*(1 + 4*s)*b/2) / (1 + s))
    assert cancel((1 - F)**2 - c + 2*w) == 0

    first = factor(2*b + F)
    second = factor(b**2 + ad + 2*b*F - 2*w)
    third = factor(F*(b**2 + ad) + ad*(1 + 4*s)*b/(2*s)
                   - 2*b*w - 2*s*w**2/((1 + 4*s)*b))
    sign_factor = (4*s + 1)*(2*s - 1)*u**2 + 2*(4*s + 1)*u + 3
    denominator = u*(4*s + 1)**2*((1 + s)*u + 1)**3
    assert cancel(third - first*second - s*sign_factor/denominator) == 0

    # Last diagonal equation of the Dyson system, with s = y(1+y).
    top = factor(ad + ad4 + y/(1 + y) + c - w - b**2 + b**2/(4*s) - 1)
    numerator, divisor = fraction(factor(top.subs(s, y*(1 + y))))
    assert factor(divisor - u**2*(1 + y)*(2*y + 1)**4*((1 + y + y**2)*u + 1)**2) == 0
    assert Poly(numerator, u).degree() == 4
    second_polynomial = sign_factor.subs(s, y*(1 + y))
    eliminated = resultant(numerator, second_polynomial, u)
    polynomial = (256*y**10 + 1536*y**9 + 3008*y**8 + 1248*y**7 - 1564*y**6
                  + 956*y**5 + 2757*y**4 - 2134*y**3 - 4927*y**2 - 1120*y + 1280)
    assert factor(eliminated - y**2*(1 + y)**2*(2*y + 1)**8*polynomial) == 0

    # This substitution covers 0 < y < 3/8, which contains y(1+y) < 1/2.
    transformed = cancel((8*(1 + x))**10 * polynomial.subs(y, 3*x/(8*(1 + x))))
    integer_coefficients = Poly(transformed, x).all_coeffs()
    assert len(integer_coefficients) == 11 and min(integer_coefficients) > 0
    print("Verified the reciprocal cubic identity and the elimination resultant.")
    print("All 11 transformed coefficients are positive; minimum:", min(integer_coefficients))


if __name__ == "__main__":
    verify()
