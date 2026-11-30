# The Oblique Gear Across Scale (Black Hole / Galaxy)

**Module:** `ValaQuenta.engines.operators.oblique_gear`
**Import:** `from ValaQuenta.engines.operators.oblique_gear.tools import ObliqueGearModule`
**Theory page:** [oblique_gear.md](../oblique_gear.md)

---

`oblique_gear` · v0.2 · confidence floor **OPEN**

Tests FourthAgePapers/ChiralityBlackHole's second claim: is the black-hole-scale crank angle theta_crank = arctan(d*) (arithmetic on the typed d*; the Witches Hat half-angle reading is the author's claim) the same fact as the galaxy-scale Stokes-drift rotation curve's tangent angle at its transition radius r=r_t? Computed: 13.820 deg against 17.657 deg, a DATA POINT 3.836 deg apart (142 times the angle that the rounding of d* gives). Computed 2026-11-29: the sensitivity of both angles to d*, the gauge-check form of the comparison (a measured angle against a design angle inside a tolerance, with a Wankel gear ratio and a helix angle from lead as the real-world example), and a re-measurement of the SPARC baryonic fraction (N = 97, mean 0.249, p = 0.794) whose mean follows the assumed stellar M/L and equals 0.246 at M/L = 0.4905 (ACA-009).

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`crank_angle_deg`** — Black-hole side: theta_crank = arctan(d*)  [arithmetic on the typed d*]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('crank_angle_deg', {})['result']
13.820339527010455
```

**`stokes_dimensionless`** — Galaxy side: y(x) = (2/pi)*atan(x), x = r/r_t
  params: `x`  ·  confidence: `ESTABLISHED`  ·  signature: `(x)`
```python
>>> module.run('stokes_dimensionless', {...})['result']      # needs its arguments: ObliqueGearModule.formulary.<locals>.<lambda>() missing 1 required positional argument: 'x'
```

**`stokes_tangent_angle_deg`** — Tangent angle of the galaxy curve at any x = r/r_t
  params: `x`  ·  confidence: `ESTABLISHED`  ·  signature: `(x)`
```python
>>> module.run('stokes_tangent_angle_deg', {...})['result']      # needs its arguments: ObliqueGearModule.formulary.<locals>.<lambda>() missing 1 required positional argument: 'x'
```

**`crank_vs_galaxy_tangent_check`** — THE CHECK: does the galaxy tangent angle at r=r_t equal theta_crank?
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('crank_vs_galaxy_tangent_check', {})['result']
{'theta_crank_deg': 13.820339527010455, 'theta_galaxy_at_rt_deg': 17.65678715141286, 'difference_deg': 3.836447624402405, 'matches': False, 'verdict': 'DATA POINT: the tw ...
```

**`find_matching_radius`** — Where WOULD the tangent angle equal theta_crank?
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('find_matching_radius', {})['result']
{'x_solution': 1.260113190759764, 'r_over_r_t': 1.260113190759764, 'nearest_candidate': 'cbrt(2)', 'nearest_value': 1.2599210498948732, 'gap': 0.00019214086489083293, 'si ...
```

**`full_report`** — Everything this module knows, in one call
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('full_report', {})['result']
{'black_hole_side': {'source': 'h_rb_hat/maths.py::oblique_crank()', 'theta_crank_deg': 13.820339527010455, 'd_star': 0.246, 'status': 'COMPUTED: arctan of the typed d* ( ...
```

**`crank_angle_sensitivity`** — theta_crank against the typed d*  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('crank_angle_sensitivity', {})['result']
{'theta_working_deg': 13.820339527010455, 'theta_taut_deg': 13.836935309842431, 'difference_deg': 0.016595782831975825, 'dtheta_ddstar_deg': 54.026322576068935, 'input_un ...
```

**`tangent_angle_check`** — Tangent of (2/π) atan x at x = 1, three routes  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('tangent_angle_check', {})['result']
{'slope_closed_form': 0.3183098861837907, 'slope_sympy': 0.3183098861837907, 'slope_central_difference': 0.31830988617143063, 'angle_deg': 17.65678715141286, 'angle_from_ ...
```

**`matching_radius_sensitivity`** — Matching radius and its sensitivity to d*  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('matching_radius_sensitivity', {})['result']
{'x_working': 1.260113190759764, 'x_taut': 1.258831826777183, 'dx_ddstar': -4.174172142357713, 'x_uncertainty': 0.0020870860711788564, 'nearest_constant': 'cbrt(2)', 'nea ...
```

**`engine_gauge_check`** — The comparison as a gauge check  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('engine_gauge_check', {})['result']
{'deviation_deg': 3.836447624402405, 'tolerance_deg': 0.02701316128803447, 'ratio': 142.0214236866, 'accept': False}
```

**`wankel_gear_kinematics`** — Wankel gear: rotor turns per shaft turn  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('wankel_gear_kinematics', {})['result']
{'eccentricity': 1.0, 'rotor_turns_per_shaft_turn': 0.3333333333333333, 'shaft_turns_per_rotor_turn': 3.0, 'contact_speed_at_ratio': 1.5700924586837752e-10, 'contact_spee ...
```

**`sparc_baryonic_fraction`** — SPARC baryonic fraction at the flat regime  [computed from data]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('sparc_baryonic_fraction', {})['result']
{'N': 97, 'mean': 0.249004606289776, 'sd': 0.11317142601924587, 'sd_population': 0.1125865568532155, 'median': 0.2236053857520304, 'ci95': [0.22619551414105393, 0.2718136 ...
```

**`sparc_ml_sweep`** — The fraction against the assumed stellar M/L  [computed from data]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('sparc_ml_sweep', {})['result']
{'rows': [{'ml': 0.2, 'N': 97, 'mean': 0.15395050605942887}, {'ml': 0.3, 'N': 97, 'mean': 0.18564634336419333}, {'ml': 0.4, 'N': 97, 'mean': 0.21732965931608653}, {'ml':  ...
```

**`wankel_swept_area`** — Wankel chamber: swept area against 3·sqrt(3)·R·E, three chambers sum to a constant  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('wankel_swept_area', {})['result']
{'area_min': 0.30714244221791265, 'area_max': 1.0494452203544786, 'swept': 0.742302778136566, 'closed_form': 0.7423074889580903, 'relative_difference': 6.3461861753867746 ...
```

### Shell commands

`crank` · `stokes` · `tangent` · `check` · `probe` · `report`


---

*Theory page: [`oblique_gear.md`](../oblique_gear.md).*
