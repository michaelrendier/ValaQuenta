// Baked by build_data.py from ValaQuenta/engines/physics/relativity (version 0.2). Do not edit.
window.RELDATA = {
 "spaces": {
  "minkowski": {
   "legal": [
    "add_vectors_at_different_events",
    "doppler_shift",
    "four_momentum_invariant_mass",
    "global_boost",
    "global_energy_momentum_conservation",
    "global_rotation",
    "global_simultaneity_within_a_frame",
    "interval_classification",
    "proper_time_along_worldline",
    "translation",
    "velocity_addition"
   ],
   "illegal": [
    "curvature",
    "gravitational_potential",
    "gravitational_redshift_between_static_observers",
    "superluminal_signal",
    "tidal_tensor"
   ],
   "points": "events (ct, x, y, z)",
   "invariant": "s^2 = -(c dt)^2 + dx^2 + dy^2 + dz^2",
   "status": "ESTABLISHED"
  },
  "curved": {
   "legal": [
    "coordinate_transformation",
    "covariant_conservation",
    "curvature_tensor",
    "geodesic",
    "gravitational_redshift_between_static_observers",
    "horizon_radius",
    "interval_classification",
    "local_lorentz_frame",
    "parallel_transport",
    "proper_time_along_worldline",
    "tidal_tensor"
   ],
   "illegal": [
    "add_vectors_at_different_events",
    "global_boost",
    "global_energy_momentum_conservation",
    "global_inertial_frame",
    "global_lorentz_invariance",
    "global_simultaneity",
    "global_velocity_addition_of_distant_objects",
    "translation"
   ],
   "points": "events on a Lorentzian manifold with metric g(x)",
   "invariant": "scalars: R, Kretschmann K = R_{abcd}R^{abcd}, proper time",
   "status": "ESTABLISHED"
  },
  "tangent": {
   "legal": [
    "add_vectors_at_different_events",
    "doppler_shift",
    "four_momentum_invariant_mass",
    "global_boost",
    "interval_classification",
    "local_lorentz_frame",
    "velocity_addition"
   ],
   "illegal": [
    "curvature_removal",
    "global_inertial_frame",
    "measure_beyond_second_order_in_distance",
    "tidal_tensor_removal"
   ],
   "points": "vectors at one event p",
   "invariant": "eta at p; the curvature tensor R(p) is the first thing that cannot be removed",
   "status": "ESTABLISHED"
  },
  "metric": {
   "legal": [
    "constraint_from_lapse",
    "covariant_conservation",
    "diffeo_gauge_orbit",
    "linearise_about_background",
    "minisuperspace_reduction",
    "vary_action"
   ],
   "illegal": [
    "evolve_in_absolute_time",
    "fixed_background_assumption",
    "global_energy_momentum_conservation",
    "unique_coordinate_description"
   ],
   "points": "a whole geometry g_{mu nu}(x) on a fixed manifold",
   "invariant": "the Einstein-Hilbert action S[g] on a gauge orbit",
   "status": "ESTABLISHED"
  }
 },
 "crossing": {
  "add_vectors_at_different_events": {
   "legal_in": [
    "minkowski",
    "tangent"
   ],
   "illegal_in": [
    "curved"
   ],
   "crossing": true
  },
  "constraint_from_lapse": {
   "legal_in": [
    "metric"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "coordinate_transformation": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "covariant_conservation": {
   "legal_in": [
    "curved",
    "metric"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "curvature": {
   "legal_in": [],
   "illegal_in": [
    "minkowski"
   ],
   "crossing": false
  },
  "curvature_removal": {
   "legal_in": [],
   "illegal_in": [
    "tangent"
   ],
   "crossing": false
  },
  "curvature_tensor": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "diffeo_gauge_orbit": {
   "legal_in": [
    "metric"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "doppler_shift": {
   "legal_in": [
    "minkowski",
    "tangent"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "evolve_in_absolute_time": {
   "legal_in": [],
   "illegal_in": [
    "metric"
   ],
   "crossing": false
  },
  "fixed_background_assumption": {
   "legal_in": [],
   "illegal_in": [
    "metric"
   ],
   "crossing": false
  },
  "four_momentum_invariant_mass": {
   "legal_in": [
    "minkowski",
    "tangent"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "geodesic": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "global_boost": {
   "legal_in": [
    "minkowski",
    "tangent"
   ],
   "illegal_in": [
    "curved"
   ],
   "crossing": true
  },
  "global_energy_momentum_conservation": {
   "legal_in": [
    "minkowski"
   ],
   "illegal_in": [
    "curved",
    "metric"
   ],
   "crossing": true
  },
  "global_inertial_frame": {
   "legal_in": [],
   "illegal_in": [
    "curved",
    "tangent"
   ],
   "crossing": false
  },
  "global_lorentz_invariance": {
   "legal_in": [],
   "illegal_in": [
    "curved"
   ],
   "crossing": false
  },
  "global_rotation": {
   "legal_in": [
    "minkowski"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "global_simultaneity": {
   "legal_in": [],
   "illegal_in": [
    "curved"
   ],
   "crossing": false
  },
  "global_simultaneity_within_a_frame": {
   "legal_in": [
    "minkowski"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "global_velocity_addition_of_distant_objects": {
   "legal_in": [],
   "illegal_in": [
    "curved"
   ],
   "crossing": false
  },
  "gravitational_potential": {
   "legal_in": [],
   "illegal_in": [
    "minkowski"
   ],
   "crossing": false
  },
  "gravitational_redshift_between_static_observers": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [
    "minkowski"
   ],
   "crossing": true
  },
  "horizon_radius": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "interval_classification": {
   "legal_in": [
    "minkowski",
    "curved",
    "tangent"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "linearise_about_background": {
   "legal_in": [
    "metric"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "local_lorentz_frame": {
   "legal_in": [
    "curved",
    "tangent"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "measure_beyond_second_order_in_distance": {
   "legal_in": [],
   "illegal_in": [
    "tangent"
   ],
   "crossing": false
  },
  "minisuperspace_reduction": {
   "legal_in": [
    "metric"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "parallel_transport": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "proper_time_along_worldline": {
   "legal_in": [
    "minkowski",
    "curved"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "superluminal_signal": {
   "legal_in": [],
   "illegal_in": [
    "minkowski"
   ],
   "crossing": false
  },
  "tidal_tensor": {
   "legal_in": [
    "curved"
   ],
   "illegal_in": [
    "minkowski"
   ],
   "crossing": true
  },
  "tidal_tensor_removal": {
   "legal_in": [],
   "illegal_in": [
    "tangent"
   ],
   "crossing": false
  },
  "translation": {
   "legal_in": [
    "minkowski"
   ],
   "illegal_in": [
    "curved"
   ],
   "crossing": true
  },
  "unique_coordinate_description": {
   "legal_in": [],
   "illegal_in": [
    "metric"
   ],
   "crossing": false
  },
  "vary_action": {
   "legal_in": [
    "metric"
   ],
   "illegal_in": [],
   "crossing": false
  },
  "velocity_addition": {
   "legal_in": [
    "minkowski",
    "tangent"
   ],
   "illegal_in": [],
   "crossing": false
  }
 },
 "boosts": [
  [
   0.5,
   0.5,
   0.9897433186107873,
   8.21321070173806,
   0.8
  ],
  [
   0.8,
   0.3,
   0.98828240468002,
   8.77974425760566,
   0.8870967741935485
  ],
  [
   0.9,
   0.9,
   0.7325880577379296,
   42.896198868349074,
   0.994475138121547
  ],
  [
   0.3,
   0.6,
   0.9947751736352979,
   5.859530720316322,
   0.7627118644067796
  ]
 ],
 "orbit": [
  [
   100.0,
   0.2,
   0.20412106298885035
  ],
  [
   200.0,
   0.5,
   0.09809796432022466
  ],
  [
   60.0,
   0.1,
   0.36049120688358727
  ]
 ],
 "light": [
  [
   50.0,
   0.08508345038321874
  ],
  [
   200.0,
   0.0202999662395289
  ],
  [
   1000.0,
   0.004011823809912496
  ]
 ],
 "pulsar": {
  "Pb_s": 27906.9795859104,
  "m1": 1.4398,
  "m2": 1.3886,
  "e0": 0.6171334,
  "curve": [
   [
    0.0,
    -2.0263186856591754e-13
   ],
   [
    0.2,
    -2.623378452290219e-13
   ],
   [
    0.4,
    -5.58234460738609e-13
   ],
   [
    0.6171334,
    -2.402560235513774e-12
   ],
   [
    0.8,
    -2.2472186155353747e-11
   ]
  ],
  "reference": {
   "source": "Weisberg, Nice and Taylor 2010 (arXiv:1011.0718); Weisberg and Huang 2016 (arXiv:1606.02744)",
   "WNT2010": {
    "e": 0.6171334,
    "Pb_days": 0.322997448911,
    "m1": 1.4398,
    "m2": 1.3886,
    "Pbdot_GR": -2.402531e-12,
    "Pbdot_GR_error": 1.4e-17
   },
   "WH2016": {
    "e": 0.617134,
    "Pb_days": 0.322997448918,
    "m1": 1.438,
    "m2": 1.39,
    "Pbdot_GR": -2.40263e-12,
    "Pbdot_obs": -2.423e-12,
    "Pbdot_intr": -2.398e-12,
    "Pbdot_intr_error": 4e-15,
    "ratio_obs_over_GR": 0.9983,
    "ratio_error": 0.0016
   }
  }
 },
 "const": {
  "G": 6.6743e-11,
  "C": 299792458.0,
  "GM_SUN": 1.32712440018e+20,
  "ARCSEC": 206264.80624709636
 },
 "mercury_arcsec_per_century": 42.98072463114436,
 "solar_limb_arcsec": 1.7511903257975012
};
