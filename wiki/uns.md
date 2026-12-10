# Engine: Universal Native Space: the arena

<!-- engine-facts:begin -->
**Version:** 0.1 · **Confidence floor:** ESTABLISHED · **Equations:** 6 · **Paper:** [section 24 of the engineering paper (engine 22)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [1 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/uns/index.html) · **Toolbox:** [every equation with its parameters](toolbox/53_uns.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/foundations/uns/` (`maths.py`, `tools.py`)
**Class:** `UnsModule`
**Purpose:** defines the arena as a coordinate system (a depth and two angles, and the n-dimensional form), converts between native and Cartesian coordinates exactly, and places flat curves on the equatorial plane. It does not classify equations, lift flat curves into a third axis, or say what an equation means. The narrative is [Ainulindale wiki 154](https://github.com/michaelrendier/Ainulindale/blob/main/wiki/154_the_uns_arena.md).

## API reference (`engines/foundations/uns/maths.py`)

Plain functions and one dataclass (`Arena`: the base and the unit), numpy only, no I/O, no GUI imports. Angles are in radians: `theta` from the +z axis in `[0, pi]`, `phi` in `(-pi, pi]`.

| signature | what it computes | parameters | returns |
|---|---|---|---|
| `base_invariance(bases: 'Sequence[float]' = (10.0, 2.718281828459045, 2.0, 3.141592653589793, 1.618033988749895), n: 'int' = 600) -> 'Dict[str, object]'` | Change the base (and the unit) and see what moves. | `bases` bases to compare against base 10; `n` samples per curve | dict with the largest differences found and the crossing counts |
| `crossing_native(window=(-3.0, 6.0, -3.0, 11.0), arena: 'Arena' = Arena(base=10.0, unit=1.0)) -> 'List[Dict[str, object]]'` | The crossings of :func:`crossings`, each with its native coordinates in the arena. | `window` plotting window; `arena` base and unit | list of dicts with ``a``, ``b``, ``x``, ``y``, ``u``, ``theta``, ``phi``, ``rho`` |
| `crossings(window=(-3.0, 6.0, -3.0, 11.0), n: 'int' = 2400) -> 'List[Dict[str, object]]'` | Every crossing and tangent touch of two curves of :data:`FUNCTIONS` inside the window, polished by bisection on ``f_a - f_b``. | `window` ``(xmin, xmax, ymin, ymax)``; `n` number of intervals in x | list of dicts ``a``, ``b``, ``x``, ``y``, ``residual`` sorted by x |
| `curve_segments(f: 'Callable[[float], float]', n: 'int' = 2400, window=(-3.0, 6.0, -3.0, 11.0), jump: 'float' = 40.0) -> 'List[np.ndarray]'` | Sample ``y = f(x)`` over the window and cut the curve where it is undefined, leaves the window's height range, or jumps (a pole). | `f` function of one real variable (``nan`` where undefined); `n` number of intervals in x; `window` ``(xmin, xmax, ymin, ymax)``; points with y outside ``[ymin, ymax]`` are dropped; `jump` a step in y larger than this starts a new segment | list of arrays of shape (m, 2) holding ``(x, y)`` |
| `depth(rho, arena: 'Arena' = Arena(base=10.0, unit=1.0))` | The depth ``u = log_base(rho / unit)`` of a radial magnitude; ``-inf`` at the centre. | `rho` radial magnitude, ``>= 0`` (scalar or array); `arena` base and unit | ``u``, same shape as ``rho`` |
| `from_complex(z, arena: 'Arena' = Arena(base=10.0, unit=1.0)) -> 'Dict[str, np.ndarray]'` | A flat point ``z = x + i y``: the equatorial plane of the arena (``theta = pi/2``, ``phi = arg z``, ``u`` from ``\|z\|``). | `z` complex number or array; `arena` base and unit | dict with arrays ``u``, ``theta``, ``phi``, ``rho`` and ``xyz`` |
| `from_hyperspherical(rho, angles) -> 'np.ndarray'` | The inverse of :func:`to_hyperspherical`. | `rho` distances, shape (...); `angles` angles, shape (..., n-1) | Cartesian points, shape (..., n) |
| `from_native(u, theta, phi, arena: 'Arena' = Arena(base=10.0, unit=1.0)) -> 'np.ndarray'` | Native coordinates to Cartesian points. | `u` depth (``-inf`` gives the centre); `theta` polar angle; `phi` azimuth; `arena` base and unit | array of shape (..., 3) |
| `hyperspherical_roundtrip(max_n: 'int' = 8, n_points: 'int' = 500, seed: 'int' = 2) -> 'Dict[int, float]'` | The largest round-trip error of the n-dimensional construction for n = 2 .. max_n. | `max_n` largest dimension; `n_points` random points per dimension; `seed` random seed | dict mapping n to the largest relative error |
| `magnitude(u, arena: 'Arena' = Arena(base=10.0, unit=1.0))` | The radial magnitude ``rho = unit * base**u`` of a depth; ``0`` at ``u = -inf``. | `u` depth (scalar or array); `arena` base and unit | ``rho``, same shape as ``u`` |
| `place_flat_curves(arena: 'Arena' = Arena(base=10.0, unit=1.0), n: 'int' = 2400, window=(-3.0, 6.0, -3.0, 11.0)) -> 'Dict[str, List[Dict[str, np.ndarray]]]'` | Place every curve of :data:`FUNCTIONS` in the arena as a flat curve: ``z = x + i f(x)`` on the equatorial plane. | `arena` base and unit; `n` samples per curve; `window` plotting window | dict name -> list of segments, each a dict of ``x``, ``y``, ``u``, ``theta``, ``phi`` (azimuth made continuous), ``rho`` |
| `roundtrip_error(n_points: 'int' = 2000, seed: 'int' = 1, arena: 'Arena' = Arena(base=10.0, unit=1.0)) -> 'Dict[str, float]'` | Cartesian to native and back, and native to Cartesian and back, on random points plus the awkward ones (centre, both poles, the axes). | `n_points` number of random points; `seed` random seed; `arena` base and unit | dict of the largest errors found |
| `shells(arena: 'Arena' = Arena(base=10.0, unit=1.0), u_min: 'int' = -3, u_max: 'int' = 1) -> 'List[Dict[str, float]]'` | The radial shells at integer depths: one sphere per ``u`` from ``u_min`` to ``u_max``. | `arena` base and unit; `u_min` smallest integer depth; `u_max` largest integer depth | list of dicts ``u`` and ``rho`` |
| `to_complex(u, phi, arena: 'Arena' = Arena(base=10.0, unit=1.0)) -> 'np.ndarray'` | The inverse of :func:`from_complex`: the point of the equatorial plane at depth ``u`` and azimuth ``phi``. | `u` depth; `phi` azimuth; `arena` base and unit | complex array |
| `to_hyperspherical(x) -> 'Dict[str, np.ndarray]'` | Cartesian points in n dimensions to a distance and n-1 angles. | `x` array of shape (..., n), n >= 2 | dict with ``rho`` of shape (...) and ``angles`` of shape (..., n-1) |
| `to_native(xyz, arena: 'Arena' = Arena(base=10.0, unit=1.0)) -> 'Dict[str, np.ndarray]'` | Cartesian points to native coordinates. | `xyz` array of shape (..., 3); `arena` base and unit | dict with arrays ``u``, ``theta``, ``phi`` and ``rho`` |
| `unwrap_azimuth(phi) -> 'np.ndarray'` | Make an azimuth sequence continuous along a curve (remove the jumps of 2 pi), so a line is not drawn across the branch cut. | `phi` azimuths in order along the curve | the continuous azimuth (it may leave ``(-pi, pi]``) |

`tools.py::UnsModule` registers 6 equations (`roundtrip_error`, `hyperspherical_roundtrip`, `flat_curves`, `crossings`, `base_invariance`, `shells`; `formulary()`, `run(name, params)`, `viewer_data`, `shell_commands`).

## Computed, 2026-12-10 `:CALCULATED`

| quantity | value | where |
|---|---|---|
| Cartesian to native and back, 2007 points including the centre, both poles and the axes | largest relative error 2.8e-15; depth 8.9e-16; azimuth 1.1e-16; polar angle 3.6e-13 (arccos near a pole) | `roundtrip_error` |
| the n-dimensional form, n = 2 .. 8 | largest relative error 3.4e-15; equals the polar and azimuth pair at n = 3 (test) | `hyperspherical_roundtrip` |
| the ten curves as flat curves | 20606 sample points, all with theta = pi/2 | `place_flat_curves` |
| crossings and tangent touches inside the window (-3, 6) x (-3, 11) | 51, each polished to a residual below 1e-6 (tangent touches below 1e-12) | `crossings` |
| e^x meets 1/x | x = 0.567143, y = 1.763223, depth u = 0.26769 (x = W(1) by an independent computation) | same |
| ln x meets 1/x | x = 1.763223, y = 0.567143 (x = 1/W(1)) | same |
| sin x meets cos x | x = -2.356194 = pi/4 | same |
| base 10, e, 2, pi, phi and unit 1, pi | largest angle difference 0.0, 0.0; placement 0.0; depth scaling error 1.8e-15 | `base_invariance` |

## Labels and assigned inputs

The base (10 in the record's UNS: decades) and the unit are conventions of the radial coordinate, not constants of the maths; `base_invariance` shows that the angles and the placement do not depend on them. The placement of a real graph on the equatorial plane (z = x + i f(x)) is the rule of this engine for flat curves; it is a choice of where to put a flat curve in the arena, not a result. The plotting window (-3, 6) x (-3, 11) is the author's graph.

## Not implemented

- Classification of equations (flat or not, how many axes, which terms demand them): the next layer; this engine only provides the arena.
- Any lift of a flat curve into a third axis, any complex or hypercomplex curve (the zeta pathway is in `zeta_uns_path`).
- Strata and the four values of d*: not in this engine and not assumed by it.
- Axes beyond three in the viewer (the n-dimensional coordinates exist in `maths.py`).

## See also

`engines/riemann_and_primes/zeta_uns_path` (the chart of the zeta pathway), `engines/foundations/circle_atlas`, the gallery `gallery/uns/` (rotate the arena in a browser), [Ainulindale wiki 133](https://github.com/michaelrendier/Ainulindale/blob/main/wiki/133_canonical_maths.md) §1.
