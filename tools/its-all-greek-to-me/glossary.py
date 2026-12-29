#!/usr/bin/env python3
"""Writes greek-letters/index.html (docs/handover/contracts/2026-12-29-its-all-greek.md, PR 2).

    python tools/its-all-greek-to-me/glossary.py

scripts/verify-its-all-greek-to-me.py holds every formula on the page to its own list. The page is static: each
formula's plain text is in the markup, and KaTeX sets it from data-tex when it loads.
"""
import html
import os
import re

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
C, B = 'Course', 'Beyond'

# (anchor, capital, small, how to say it, what it usually stands for, [(tex, plain, what it is, tag)])
LETTERS = [
    ('alpha', 'Α', 'α', 'AL-fuh', 'An angle; angular acceleration; an expansion coefficient.', [
        (r'\omega = \omega_0 + \alpha t', 'ω = ω₀ + αt', 'angular speed with constant angular acceleration', C),
        (r'\Delta L = \alpha L_0 \Delta T', 'ΔL = αL₀ΔT', 'thermal expansion', C)]),
    ('beta', 'Β', 'β', 'BEE-tuh', 'An angle; the current gain of a transistor.', [
        (r'I_C = \beta I_B', 'I_C = βI_B', 'transistor current', C),
        (r'\beta = P(\text{Type II error})', 'β = P(Type II error)', 'the chance of missing a real effect', B)]),
    ('gamma', 'Γ', 'γ', 'GAM-uh', 'An angle; shear strain.', [
        (r'\tau = G\gamma', 'τ = Gγ', 'shear stress and shear strain', C),
        (r'\gamma = \dfrac{1}{\sqrt{1 - v^2/c^2}}', 'γ = 1/√(1 − v²/c²)', 'the Lorentz factor', B)]),
    ('delta', 'Δ', 'δ', 'DEL-tuh', 'Δ: a change, or the discriminant. δ: a small change.', [
        (r'\Delta = b^2 - 4ac', 'Δ = b² − 4ac', 'the discriminant of a quadratic', C),
        (r'\delta y \approx \dfrac{dy}{dx}\,\delta x', 'δy ≈ (dy/dx)δx', 'a small change', C)]),
    ('epsilon', 'Ε', 'ε', 'EP-sih-lon', 'Strain; permittivity; a very small quantity.', [
        (r'\varepsilon = \dfrac{\Delta L}{L}', 'ε = ΔL/L', 'strain', C),
        (r'E = \dfrac{\sigma}{\varepsilon}', 'E = σ/ε', "Young's modulus", C),
        (r'C = \dfrac{\varepsilon A}{d}', 'C = εA/d', 'capacitance', C)]),
    ('zeta', 'Ζ', 'ζ', 'ZEE-tuh', 'The damping ratio; the zeta function.', [
        (r"x'' + 2\zeta\omega_n x' + \omega_n^2 x = 0", 'x″ + 2ζωₙx′ + ωₙ²x = 0', 'damped oscillation: ζ is the damping ratio', C),
        (r'\zeta(2) = \dfrac{\pi^2}{6}', 'ζ(2) = π²/6', 'the sum of 1/n²', B)]),
    ('eta', 'Η', 'η', 'EE-tuh', 'Efficiency; viscosity.', [
        (r'\eta = \dfrac{\text{useful output}}{\text{input}} \times 100\%', 'η = useful output ÷ input × 100%', 'efficiency', C)]),
    ('theta', 'Θ', 'θ', 'THEE-tuh', 'An angle.', [
        (r's = r\theta', 's = rθ', 'arc length, θ in radians', C),
        (r'A = \tfrac{1}{2}r^2\theta', 'A = ½r²θ', 'area of a sector, θ in radians', C),
        (r'\sin^2(\theta) + \cos^2(\theta) = 1', 'sin²(θ) + cos²(θ) = 1', 'a trigonometric identity', C)]),
    ('iota', 'Ι', 'ι', 'eye-OH-tuh', 'Rarely used: it looks too much like an i.', []),
    ('kappa', 'Κ', 'κ', 'KAP-uh', 'Curvature; dielectric constant.', []),
    ('lambda', 'Λ', 'λ', 'LAM-duh', 'Wavelength; a decay constant; a Poisson mean; an eigenvalue.', [
        (r'v = f\lambda', 'v = fλ', 'wave speed', C),
        (r'N = N_0 e^{-\lambda t}', 'N = N₀e^(−λt)', 'radioactive decay', C),
        (r'P(X = r) = \dfrac{e^{-\lambda}\lambda^r}{r!}', 'P(X = r) = e^(−λ)λʳ/r!', 'the Poisson distribution', C),
        (r'Av = \lambda v', 'Av = λv', 'an eigenvalue λ of the matrix A', C)]),
    ('mu', 'Μ', 'μ', 'MYOO', 'A mean; the coefficient of friction; micro, a millionth.', [
        (r'F \le \mu R', 'F ≤ μR', 'friction', C),
        (r'X \sim N(\mu, \sigma^2)', 'X ~ N(μ, σ²)', 'a normal distribution with mean μ', C)]),
    ('nu', 'Ν', 'ν', 'NYOO', "Frequency; Poisson's ratio.", [
        (r'E = h\nu', 'E = hν', 'the energy of a photon', B)]),
    ('xi', 'Ξ', 'ξ', 'KSYE', 'A variable, when the usual letters are taken.', []),
    ('omicron', 'Ο', 'ο', 'OH-mih-kron', 'Rarely used: it looks exactly like an o.', []),
    ('pi', 'Π', 'π', 'PIE', 'π: the circle constant, 3.14159... Π: a product.', [
        (r'C = 2\pi r', 'C = 2πr', 'circumference of a circle', C),
        (r'A = \pi r^2', 'A = πr²', 'area of a circle', C),
        (r'e^{i\pi} + 1 = 0', 'e^(iπ) + 1 = 0', "Euler's identity", B)]),
    ('rho', 'Ρ', 'ρ', 'ROE', 'Density; resistivity; a correlation coefficient.', [
        (r'\rho = \dfrac{m}{V}', 'ρ = m/V', 'density', C),
        (r'P = \rho g h', 'P = ρgh', 'pressure in a liquid', C),
        (r'R = \dfrac{\rho L}{A}', 'R = ρL/A', 'resistance of a wire', C)]),
    ('sigma', 'Σ', 'σ', 'SIG-muh', 'σ: stress, or standard deviation. Σ: a sum.', [
        (r'\sigma = \dfrac{F}{A}', 'σ = F/A', 'stress', C),
        (r'\sigma', 'σ', 'standard deviation', C),
        (r'\sum_{r=1}^{n} r = \dfrac{n(n+1)}{2}', 'Σ r (r = 1 to n) = n(n + 1)/2', 'the sum of the first n whole numbers', C),
        (r'P = \sigma A T^4', 'P = σAT⁴', 'the power of a perfect black body', B)]),
    ('tau', 'Τ', 'τ', 'TOR, or TOW to rhyme with cow', 'A time constant; torque; shear stress.', [
        (r'\tau = Fr', 'τ = Fr', 'torque', C),
        (r'\tau = RC', 'τ = RC', 'the time constant of a capacitor and resistor', C),
        (r'V = V_0 e^{-t/\tau}', 'V = V₀e^(−t/τ)', 'capacitor discharge', C)]),
    ('upsilon', 'Υ', 'υ', 'UP-sih-lon', 'Rarely used: it looks too much like a u or a v.', []),
    ('phi', 'Φ', 'φ', 'FYE', 'An angle or a phase; Φ is magnetic flux.', [
        (r'\Phi = BA', 'Φ = BA', 'magnetic flux', C),
        (r'\Phi(z)', 'Φ(z)', 'the standard normal cumulative distribution', C),
        (r'\varphi = \dfrac{1 + \sqrt{5}}{2}', 'φ = (1 + √5)/2', 'the golden ratio', B)]),
    ('chi', 'Χ', 'χ', 'KYE', 'The chi-squared statistic.', [
        (r'\chi^2 = \sum \dfrac{(O - E)^2}{E}', 'χ² = Σ(O − E)²/E', 'comparing observed and expected frequencies', C)]),
    ('psi', 'Ψ', 'ψ', 'SYE', 'A wave function.', [
        (r'i\hbar\,\dfrac{\partial\psi}{\partial t} = \hat{H}\psi', 'iħ ∂ψ/∂t = Ĥψ', "Schrödinger's equation", B)]),
    ('omega', 'Ω', 'ω', 'OH-meg-uh', 'ω: angular speed or angular frequency. Ω: the ohm.', [
        (r'\omega = 2\pi f', 'ω = 2πf', 'angular frequency', C),
        (r'v = r\omega', 'v = rω', 'speed round a circle', C),
        (r'a = r\omega^2', 'a = rω²', 'acceleration towards the centre', C),
        (r'\Omega', 'Ω', 'the ohm, the unit of resistance', C)]),
]
DIFFERENTIAL = [
    (r'\dfrac{dN}{dt} = -\lambda N', 'dN/dt = −λN', 'decay', C),
    (r'\dfrac{dV}{dt} = -\dfrac{V}{RC}', 'dV/dt = −V/(RC)', 'capacitor discharge', C),
    (r'\dfrac{d^2x}{dt^2} = -\omega^2 x', 'd²x/dt² = −ω²x', 'simple harmonic motion', C),
    (r"x'' + 2\zeta\omega_n x' + \omega_n^2 x = 0", 'x″ + 2ζωₙx′ + ωₙ²x = 0', 'damped oscillation', C),
    (r'\dfrac{\partial u}{\partial t} = \alpha \dfrac{\partial^2 u}{\partial x^2}', '∂u/∂t = α ∂²u/∂x²', 'heat spreading along a bar', B),
    (r'\nabla^2 \varphi = 0', '∇²φ = 0', "Laplace's equation", B),
    (r'\rho\left(\dfrac{\partial \mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}\right) = -\nabla p + \mu\nabla^2\mathbf{u},\quad \nabla\cdot\mathbf{u} = 0',
     'ρ(∂u/∂t + (u·∇)u) = −∇p + μ∇²u, ∇·u = 0', 'Navier–Stokes, for an incompressible fluid', B),
    (r'i\hbar\,\dfrac{\partial\psi}{\partial t} = \hat{H}\psi', 'iħ ∂ψ/∂t = Ĥψ', "Schrödinger's equation", B),
]


def item(f):
    tex, plain, what, tag = f
    return ('<li><span class="f" data-tex="%s">%s</span><span class="d">%s</span><span class="tag %s">%s</span></li>'
            % (html.escape(tex, quote=True), html.escape(plain), html.escape(what), tag.lower(), tag))


def section(anchor, cap, small, say, uses, formulas):
    body = '<ul class="forms">%s</ul>' % ''.join(item(f) for f in formulas) if formulas else ''
    return ('<section id="%s"><h2><span class="sym" data-tex="%s">%s %s</span> %s</h2>\n<p class="say">Say it: %s.</p>\n<p>%s</p>\n%s</section>'
            % (anchor, html.escape(' '.join([TEX[cap], TEX[small]]), quote=True), cap, small, anchor.capitalize(), html.escape(say), html.escape(uses), body))


TEX = dict(zip('αβγδεζηθικλμνξοπρστυφχψω', [r'\alpha', r'\beta', r'\gamma', r'\delta', r'\varepsilon', r'\zeta', r'\eta', r'\theta', r'\iota',
               r'\kappa', r'\lambda', r'\mu', r'\nu', r'\xi', 'o', r'\pi', r'\rho', r'\sigma', r'\tau', r'\upsilon', r'\phi', r'\chi', r'\psi', r'\omega']))
TEX.update(zip('ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ', ['A', 'B', r'\Gamma', r'\Delta', 'E', 'Z', 'H', r'\Theta', 'I', 'K', r'\Lambda', 'M', 'N', r'\Xi', 'O',
               r'\Pi', 'P', r'\Sigma', 'T', r'\Upsilon', r'\Phi', 'X', r'\Psi', r'\Omega']))
TITLE = 'Greek Letters in Maths and Engineering | MaffsGames'
DESC = 'The 24 Greek letters: how to say each one, what it usually stands for in maths and engineering, and the formulas that use it.'


def page():
    about = open(os.path.join(ROOT, 'about', 'index.html'), encoding='utf-8').read()
    nav = re.search(r'<nav class="page-bar".*?</nav>', about, re.S).group(0)
    footer = re.search(r'<footer class="site-footer">.*?</footer>', about, re.S).group(0)
    jump = ' '.join('<a href="#%s" title="%s">%s</a>' % (l[0], l[0], l[2]) for l in LETTERS)
    diff = '<section id="differential-equations"><h2>Differential equations</h2>\n<ul class="forms">%s</ul></section>' % ''.join(item(f) for f in DIFFERENTIAL)
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="%(desc)s">
<link rel="canonical" href="https://maffsgames.co.uk/greek-letters/">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="https://maffsgames.co.uk/schools/assets/og-image.png">
<meta property="og:url" content="https://maffsgames.co.uk/greek-letters/">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="../schools/assets/favicon.svg">
<title>%(title)s</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/schools/assets/site.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script src="../schools/assets/analytics.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{padding-bottom:44px;font-size:16px;line-height:1.55;font-family:var(--font-text);background:var(--paper);color:var(--ink);min-height:100vh;display:flex;flex-direction:column}
.container{max-width:640px;width:100%%;margin:0 auto;padding:1.5rem 1rem}
h1{font-size:1.7rem;margin-bottom:.4rem}
.jump{display:flex;flex-wrap:wrap;gap:.35rem;margin:1rem 0}
.jump a{min-width:2.6rem;min-height:2.6rem;display:flex;align-items:center;justify-content:center;border:1px solid var(--line-strong);border-radius:8px;background:var(--white);color:var(--ink);text-decoration:none;font-size:1.2rem}
section{background:var(--white);border:1px solid var(--line);border-radius:12px;padding:1rem;margin:.8rem 0;scroll-margin-top:.5rem}
h2{font-size:1.2rem}
h2 .sym{margin-right:.3rem}
.say{color:var(--muted);font-size:.9rem}
.forms{list-style:none;margin-top:.5rem}
.forms li{display:flex;flex-wrap:wrap;gap:.3rem .8rem;align-items:center;border-top:1px solid var(--line);padding:.45rem 0}
.forms .f{max-width:100%%;overflow-x:auto;overflow-y:hidden}
.forms .d{color:var(--muted);font-size:.88rem;flex:1 1 10rem}
.tag{font-size:.72rem;font-weight:700;border:1px solid var(--line-strong);border-radius:6px;padding:0 .4rem}
.tag.beyond{background:var(--cream)}
.back-game{display:inline-block;margin-top:.6rem;color:var(--ink);font-weight:600}
</style>
<link rel="stylesheet" href="/schools/assets/site-footer.css">
<link rel="stylesheet" href="/schools/assets/page-bar.css">
<script src="/schools/assets/site-nav.js"></script>
</head>
<body>

%(nav)s

<div class="container">
<h1>Greek letters in maths and engineering</h1>
<p>How to say each of the 24 letters, what it usually stands for, and the formulas that use it. <b>Course</b> means you may meet it at A-Level or in an engineering course; <b>Beyond</b> means past them.</p>
<a class="back-game" href="/games/its-all-greek-to-me/">Play It's All Greek to Me &rarr;</a>
<nav class="jump" aria-label="Jump to a letter">%(jump)s</nav>
%(sections)s
%(diff)s
</div>

%(footer)s
<script>
document.addEventListener('DOMContentLoaded', function () {
  if (!window.katex) return;
  Array.prototype.forEach.call(document.querySelectorAll('[data-tex]'), function (el) {
    try { katex.render(el.getAttribute('data-tex'), el, { throwOnError: true }); } catch (e) { /* the plain text stays */ }
  });
});
</script>
</body>
</html>
""" % {'desc': DESC, 'title': TITLE, 'nav': nav, 'footer': footer, 'jump': jump, 'diff': diff,
       'sections': '\n'.join(section(*l) for l in LETTERS)}


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'greek-letters'), exist_ok=True)
    with open(os.path.join(ROOT, 'greek-letters', 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page())
    print('wrote greek-letters/index.html')
