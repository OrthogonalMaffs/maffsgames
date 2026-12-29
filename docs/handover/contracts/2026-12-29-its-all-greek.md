# It's All Greek to Me (spec, Project Claude, 21 Dec 2026; for the lanes, 28 Dec 2026)

Jon's decisions (15 Nov, 21 Dec 2026): an algebra game on formulas that use Greek letters, for Level 3, Level 4 and A-Level; his exception to the priority order, "look at those cool letters" more than a core teaching tool. Tagline, verbatim, under the title and opening the page description: "When normal letters are not cool enough for your equation". No start picture: the alphabet is the hero.

Slug `its-all-greek-to-me`. Dark theme (canon 7.5.1). Keys `level3`, `level4`, `alevel`, one level of content, no picker. One board a stage (`stage-1` to `stage-3`). No clock on screen (hidden count-up, timer-policy.md). Scientific calculator. The four standard events, no new data. Merged unlisted. `LINES` empty: Jon's.

## Start screen
A grid of all 24 letters: capital, small, name, how to say it. It is HTML text, never a picture. Outfit has no Greek, so letters are set in KaTeX's own font. Highlighted letters are buttons that open a panel of that letter's formulas in KaTeX, each with what it describes and a link to its place on /greek-letters/. Not highlighted, by Jon's choice: ι, κ, ξ, ο, υ. Then the three stage buttons.

Α α alpha AL-fuh · Β β beta BEE-tuh · Γ γ gamma GAM-uh · Δ δ delta DEL-tuh · Ε ε epsilon EP-sih-lon · Ζ ζ zeta ZEE-tuh · Η η eta EE-tuh · Θ θ theta THEE-tuh · Ι ι iota eye-OH-tuh · Κ κ kappa KAP-uh · Λ λ lambda LAM-duh · Μ μ mu MYOO · Ν ν nu NYOO · Ξ ξ xi KSYE · Ο ο omicron OH-mih-kron · Π π pi PIE · Ρ ρ rho ROE · Σ σ sigma SIG-muh · Τ τ tau TOR, or TOW to rhyme with cow · Υ υ upsilon UP-sih-lon · Φ φ phi FYE · Χ χ chi KYE · Ψ ψ psi SYE · Ω ω omega OH-meg-uh

## Stages (a stepped worked example, then 10 questions, easiest first)
1. **Substitute.** Formula and values with units; find the quantity. Typed, to 3 s.f. unless the item says otherwise. P = ρgh, ρ = 1025 kg/m³, g = 9.81 m/s², h = 12 m: 121,000 Pa.
2. **Rearrange.** Four options, each wrong one a named slip, marked by dataset.val. a = rω², make ω the subject: √(a/r) is right; a/r (root missed); √(ar) (multiplied); (a/r)² (squared, not rooted).
3. **Solve.** Rearrange, then substitute; typed. N = N₀e^(−λt), N₀ = 800, N = 200, t = 30 s: λ = ln 4 ÷ 30 = 0.0462 per second.

Formulas used in questions, with the rearrangement: s = rθ (θ = s/r) · A = ½r²θ (θ = 2A/r²) · v = fλ (λ = v/f) · ρ = m/V · P = ρgh (ρ = P/(gh)) · R = ρL/A (ρ = RA/L) · σ = F/A · E = σ/ε (ε = σ/E) · C = εA/d (ε = Cd/A) · τ = Fr (F = τ/r) · τ = RC (C = τ/R) · ω = 2πf (f = ω/(2π)) · v = rω (ω = v/r) · a = rω² (ω = √(a/r)) · ω = ω₀ + αt (α = (ω − ω₀)/t) · ΔL = αL₀ΔT (α = ΔL/(L₀ΔT)) · N = N₀e^(−λt) (λ = ln(N₀/N)/t) · V = V₀e^(−t/τ) (τ = t/ln(V₀/V)) · Φ = BA (B = Φ/A) · I_C = βI_B (β = I_C/I_B) · τ = Gγ (γ = τ/G) · F = μR at the point of slipping (μ = F/R) · η = useful output ÷ input.
Stages 1 and 3: at least 48 items each, values from fixed realistic ranges, checked against real materials (copper's resistivity is about 1.7 × 10⁻⁸ Ω m, steel's Young's modulus about 200 GPa). Stage 2: one item a formula, and a second rearrangement where one exists (A = ½r²θ for r), at least 40 in all.
Named slips: the fraction upside down; the root missed; the root of the wrong side; multiplied by 2π instead of divided; the log's sign (a negative λ); degrees put in for radians in s = rθ; a unit not converted (mm, kN, MPa, μF).
τ means three things here (torque, time constant, shear stress): every question says which.

## /greek-letters/ (the glossary page)
Static HTML in the portal's style, a section a letter (`/greek-letters/#lambda`): name, how to say it, what it usually stands for, its formulas, each tagged Course or Beyond. Linked from the game and back. Formulas in KaTeX with a plain-text form in the markup so search engines read them. Its own meta; in the sitemap only when Jon lists the game.
- α: ω = ω₀ + αt; ΔL = αL₀ΔT. β: I_C = βI_B; Beyond: β = P(Type II error). γ: τ = Gγ; Beyond: γ = 1/√(1 − v²/c²), the Lorentz factor. Δ δ: Δ = b² − 4ac; δy ≈ (dy/dx)δx. ε: ε = ΔL/L; E = σ/ε; C = εA/d. ζ: x″ + 2ζωₙx′ + ωₙ²x = 0, the damping ratio; Beyond: ζ(2) = π²/6. η: useful output ÷ input × 100%. θ: s = rθ; A = ½r²θ; sin²θ + cos²θ = 1. λ: v = fλ; N = N₀e^(−λt); P(X = r) = e^(−λ)λʳ/r!; Av = λv. μ: F ≤ μR; X ~ N(μ, σ²). ν, Beyond: E = hν. π: C = 2πr; A = πr²; Beyond: e^(iπ) + 1 = 0. ρ: ρ = m/V; P = ρgh; R = ρL/A. σ Σ: σ = F/A; standard deviation; the sum of r from 1 to n = n(n + 1)/2; Beyond: P = σAT⁴ (a perfect black body). τ: τ = Fr; τ = RC; V = V₀e^(−t/τ). φ Φ: Φ = BA; Φ(z); Beyond: φ = (1 + √5)/2. χ: χ² = Σ(O − E)²/E. ψ, Beyond: iħ ∂ψ/∂t = Ĥψ. ω Ω: ω = 2πf; v = rω; a = rω²; Ω, the ohm.
- Last section, Differential equations (never asked in the game): dN/dt = −λN, decay; dV/dt = −V/(RC), capacitor discharge; d²x/dt² = −ω²x, simple harmonic motion; x″ + 2ζωₙx′ + ωₙ²x = 0, damped oscillation; Beyond: ∂u/∂t = α ∂²u/∂x², heat; ∇²φ = 0, Laplace; ρ(∂u/∂t + (u·∇)u) = −∇p + μ∇²u with ∇·u = 0, Navier–Stokes for an incompressible fluid; iħ ∂ψ/∂t = Ĥψ, Schrödinger.

## Verifier
SymPy recomputes every answer from the formula and values; each Stage 2 answer is the formula solved for that letter, and each slip is not equal to it; every glossary formula on the page matches this list. Plants: a rearrangement with the fraction upside down; an equal slip; a glossary formula changed.
Two PRs, Medium: the game; then the page.
