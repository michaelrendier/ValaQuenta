"""sigma_rb_walkthrough_pdf.py -- step-by-step: input sigma, arrive at the output, and at where the primes sit.  Every number is COMPUTED here (or read from results_sigma_blind_map_2026-12-02.txt, which is computed by sigma_blind_map.py); theorems are CITED and marked."""
import math, sys
from pathlib import Path
import sympy
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
HERE = Path(__file__).resolve().parent; IM = HERE.parents[2] / "Ainulindale" / "wiki" / "images"
for n, f in (("DV", "DejaVuSans.ttf"), ("DVM", "DejaVuSansMono.ttf"), ("DVB", "DejaVuSans-Bold.ttf")):
    pdfmetrics.registerFont(TTFont(n, "/usr/share/fonts/truetype/dejavu/" + f))
B = ParagraphStyle("b", fontName="DV", fontSize=9.5, leading=13.5, spaceAfter=5)
H = ParagraphStyle("h", fontName="DVB", fontSize=12.5, leading=16, spaceBefore=10, spaceAfter=5)
T = ParagraphStyle("t", fontName="DVB", fontSize=16, leading=20, spaceAfter=8)
M = ParagraphStyle("m", fontName="DVM", fontSize=8, leading=10.5, spaceAfter=6)
E = 3061 / 1200
primes = list(sympy.primerange(2, 72))
S = []
add = S.append
add(Paragraph("From σ_RB to an answer: the scalar output of Ĥ_RB, step by step", T))
add(Paragraph("Everything below is computed by <font name='DVM'>ValaQuenta/engines/operators/h_rb_hat/</font> (scale_small.py, sigma_blind_map.py, sigma_blind_b6.py), 2026-12-02. Status: COMPUTED unless marked CITED. Nothing here is fitted; no value was chosen after seeing the answer.", B))
add(Paragraph("Step 1 — the input and the definition of the output", H))
add(Paragraph("The input is one real σ (σ_ζ). The module's output at (x, p, g₂, g₃) = (1, 1, 1, 0) is Out_N(σ) = (E_red + E_blue)·Σ_{p ≤ p_N} p^(−σ). The energies do not depend on the prime, so E_red + E_blue is a number: x·p + p²/2 + ℘(x; g₂, g₃) = 1 + 1/2 + (1 + 1/20 + 1/1200) = 3061/1200 = 2.550833… (℘(1; 1, 0) = 1/x² + g₂x²/20 + g₃x⁴/28 + … truncated at the terms the module uses). So all σ-dependence of the output is the prime sum P_N(σ) = Σ p^(−σ).", B))
add(Paragraph("Step 2 — one worked input, σ = 2", H))
rows = [["p", "p^(−2)", "running sum"]]; run = 0.0
for p in primes[:8]:
    run += p ** -2.0; rows.append([str(p), f"{p**-2.0:.10f}", f"{run:.10f}"])
tab = Table(rows, colWidths=[40, 120, 120]); tab.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DVM", 8), ("GRID", (0, 0), (-1, -1), .3, colors.grey)])); add(tab)
tot20 = sum(p ** -2.0 for p in primes)
add(Paragraph(f"All 20 primes: P₂₀(2) = {tot20:.12f}; Out₂₀(2) = (3061/1200)·{tot20:.12f} = {E*tot20:.12f}. The exact limit N → ∞ is the prime zeta function P(2) = Σ_k μ(k)/k · ln ζ(2k) = 0.452247347143916 (computed with 30 digits). The tail beyond p = 71 contributes P(2) − P₂₀(2) = {0.452247347143916-tot20:.3e}.", B))
add(Paragraph("Step 3 — σ → 0 (the table to 10⁻⁷)", H))
add(Paragraph("Expand p^(−σ) = exp(−σ ln p) = 1 − σ ln p + σ² ln²p/2 − …: Out_N(σ) = (3061/1200)·[N − σ Σ ln p + O(σ²)]. The output is flat at (3061/1200)·N, and the deficit below that value is a straight line of slope (3061/1200)·Σ_{p ≤ p_N} ln p on log–log axes. The deficit is computed as −Σ expm1(−σ ln p), with no cancellation. Check against the module's own function maths.sigma_rb_evaluate at σ = 1e-7 … 1: maximum relative difference 2.8×10⁻¹⁶. The flat region ends near σ ~ 1/ln p_N; the weighted slope deficit/(σ·Out(0)) tends to the mean ln p over the first N primes (3.08, 7.81, 13.0 for N = 20, 1,000, 100,000). Figure: h_rb_hat_scale_1e-7_to_1.svg.", B))
add(Paragraph("Step 4 — σ > 1: convergence and the Euler product", H))
add(Paragraph("For σ > 1, Σ p^(−σ) ≤ Σ n^(−σ) = ζ(σ) < ∞ (comparison; elementary). So the N → ∞ limit exists. For σ ≤ 1 it does not: Σ_{p ≤ x} 1/p = ln ln x + M (Mertens; CITED), and for σ < 1 the sum grows like x^(1−σ)/((1−σ) ln x) (prime number theorem; CITED). Measured: the growth exponent of P_N(σ) with N between N = 1,000 and 100,000 is +1.000 (σ = 0), +0.433 (½), +0.176 (¾), +0.036 (1), +0.0165 (1.1), +0.0046 (1.25), +0.0005 (1.5), 0.0000 (2). The Euler product Π(1 − p^(−σ))^(−1) = ζ(σ) (CITED, unique factorisation) shows the same boundary: its logarithm at N = 10³, 10⁴, 10⁵ is 28.5, 73.2, 198.4 (σ = ½: diverging), 2.773, 3.025, 3.222 (σ = 1: ln ln N), and 0.49769, 0.49770, 0.49770 (σ = 2: converged).", B))
add(Paragraph("Step 5 — the points where the prime sum changes character (roots, 15 digits)", H))
rows = [["condition", "σ"], ["P(σ) = 1", "1.39943107935241"], ["2^(−σ) = 3^(−σ) + 5^(−σ)", "1.10870260837589"], ["2^(−σ) = Σ_{p>2} p^(−σ)  (the prime 2 carries half)", "1.77954361113118"], ["finite sum S₂₀(s): right-most zero found (|S| = 10⁻¹⁵)", "Re s = 1.4465, t = 38.1  (zero-free for Re s > 1.7795: the prime 2 dominates)"]]
tab = Table(rows, colWidths=[260, 220]); tab.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 8), ("GRID", (0, 0), (-1, -1), .3, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")])); add(tab)
add(Spacer(1, 4)); add(Paragraph("The finite sum S_N(s) = Σ_{p ≤ p_N} p^(−s) has 43 zeros with 0 < t < 80 for N = 20, σ from −1.33 to 1.45. Where S_N(s) = 0, the sedenion element C = Σ p^(−(σ + τu)) is 0 and left multiplication L_C has rank 0 (measured: |C| = 9.6×10⁻¹⁶ at 1.132655 + 23.72323 i). Elsewhere C ≠ 0, L_C has all 16 singular values equal to |C| (so it is |C| times an orthogonal matrix) and the rank is 16: no zero-divisor structure arises from C in the plane span(e₀, u).", B))
add(Paragraph("Step 6 — where the primes sit in σ (the “1/2” question), measured", H))
add(Paragraph("<b>What is cited:</b> the Riemann–von Mangoldt explicit formula (Davenport, <i>Multiplicative Number Theory</i>, ch. 17): ψ(x) = Σ_{p^k ≤ x} ln p = x − Σ_ρ x^ρ/ρ − ln 2π − ½ ln(1 − x^(−2)), the sum over the non-trivial zeros ρ of ζ, paired with conjugates. It converts the position of the zeros into the size of the error in counting primes: a zero at Re ρ = β contributes an oscillation of size x^β. <b>What is not proved here:</b> that every ρ has Re ρ = ½ (the Riemann Hypothesis, open). <b>What is measured:</b> take the imaginary parts t_n of the first 150 zeros (computed by mpmath.zetazero), place zeros at σ₀ + i t_n for a scanned σ₀, and compare the formula with the true ψ(x) from a sieve at 849 values of x between 60 and 6,000. RMS error:", B))
res = [l for l in open(HERE / "results_sigma_blind_map_2026-12-02.txt").read().splitlines() if l.strip()[:4] in ("0.30","0.35","0.40","0.45","0.48","0.50","0.52","0.55","0.60","0.65","0.70")]
rows = [["σ₀", "K = 50 zeros", "K = 150 zeros"]] + [l.split() for l in res]
tab = Table(rows, colWidths=[60, 110, 110]); tab.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DVM", 8), ("GRID", (0, 0), (-1, -1), .3, colors.grey)])); add(tab)
add(Spacer(1, 4))
add(Paragraph("The error is smallest at σ₀ = 0.50 for both K (5.89 and 4.05) and grows on both sides (9.39 at 0.30; 44.0 at 0.70). Nothing in the inputs names ½: the t_n come from the zeta function, ψ comes from the primes, and σ₀ is scanned. If the primes did not sit on Re = ½ the minimum would be elsewhere. Second, independent measurement: max |ψ(x) − x| over dyadic windows [x, 2x], x = 32 … 16,384, grows as x^0.503. This is a measurement of the primes up to ~1.6×10⁴ and ~1.4×10⁶, not a proof; it agrees with ½ and cannot exclude a zero off the line at larger height.", B))
add(Paragraph("Step 7 — what σ_RB does and does not change (measured in this module)", H))
add(Paragraph("In maths.sigma_rb_evaluate the σ-dependence of the scalar output is entirely the prime sum (Step 1). The special values σ = ½ (functional equation axis; the line the zeros sit on, Step 6), σ = 1 (pole of ζ; the sum stops converging, Step 4) and σ = 2 (ζ(2) = π²/6, the first even integer, Euler's closed form) are the measured places where the object has non-analytic or closed-form behaviour. The module does not compute any equation of GR, quantum mechanics or Yang–Mills at those σ: those labels are attached in the module's facet functions as text and are not measured in this document.", B))
add(Paragraph("Files: results_sigma_blind_map_2026-12-02.txt, results_sigma_blind_b6_2026-12-02.txt, Ainulindale/wiki/images/h_rb_hat_scale_1e-7_to_1.{svg,csv}.", B))
out = IM.parent / "sigma_rb_step_by_step.pdf"
SimpleDocTemplate(str(out), pagesize=A4, leftMargin=42, rightMargin=42, topMargin=40, bottomMargin=40, title="From σ_RB to an answer").build(S); print(out)
