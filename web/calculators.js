/*
 * hplc-troubleshooter calculators (browser + Node).
 * Mirrors hplc_troubleshooter/calculators.py; both are tested against
 * tests/vectors/calculators.json so they cannot drift apart.
 * Equations: harmonized USP <621> / Ph. Eur. 2.2.46.
 */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  } else {
    root.HPLCCalc = api;
  }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function positive(values) {
    for (const [name, value] of Object.entries(values)) {
      if (typeof value !== "number" || !Number.isFinite(value) || value <= 0) {
        throw new Error(name + " must be a positive number");
      }
    }
  }

  function plate_number({ retention_time, width_half_height }) {
    positive({ retention_time, width_half_height });
    return 5.54 * Math.pow(retention_time / width_half_height, 2);
  }

  function plate_number_tangent({ retention_time, base_width }) {
    positive({ retention_time, base_width });
    return 16 * Math.pow(retention_time / base_width, 2);
  }

  function symmetry_factor({ width_5_percent, front_half_width }) {
    positive({ width_5_percent, front_half_width });
    if (front_half_width >= width_5_percent) {
      throw new Error("d must be smaller than the total width at 5% height");
    }
    return width_5_percent / (2 * front_half_width);
  }

  function resolution({ tr1, tr2, wh1, wh2 }) {
    positive({ tr1, tr2, wh1, wh2 });
    if (tr2 <= tr1) throw new Error("tR2 must be greater than tR1");
    return (1.18 * (tr2 - tr1)) / (wh1 + wh2);
  }

  function resolution_tangent({ tr1, tr2, w1, w2 }) {
    positive({ tr1, tr2, w1, w2 });
    if (tr2 <= tr1) throw new Error("tR2 must be greater than tR1");
    return (2 * (tr2 - tr1)) / (w1 + w2);
  }

  function retention_factor({ retention_time, dead_time }) {
    positive({ retention_time, dead_time });
    if (retention_time < dead_time) throw new Error("tR cannot be shorter than t0");
    return (retention_time - dead_time) / dead_time;
  }

  function separation_factor({ tr1, tr2, dead_time }) {
    const k1 = retention_factor({ retention_time: tr1, dead_time });
    const k2 = retention_factor({ retention_time: tr2, dead_time });
    if (k1 <= 0) throw new Error("peak 1 must be retained (tR1 > t0)");
    if (k2 < k1) throw new Error("tR2 must be greater than or equal to tR1");
    return k2 / k1;
  }

  function signal_to_noise({ peak_height, noise_range }) {
    positive({ peak_height, noise_range });
    return (2 * peak_height) / noise_range;
  }

  function peak_to_valley({ peak_height, valley_height }) {
    positive({ peak_height, valley_height });
    return peak_height / valley_height;
  }

  function rsd_percent({ values }) {
    const data = values.map(Number);
    if (data.length < 2) throw new Error("at least two values are needed");
    if (!data.every(Number.isFinite)) throw new Error("values must be numbers");
    const mean = data.reduce((a, b) => a + b, 0) / data.length;
    if (mean === 0) throw new Error("the mean is zero");
    const variance = data.reduce((a, b) => a + (b - mean) * (b - mean), 0) / (data.length - 1);
    return (100 * Math.sqrt(variance)) / Math.abs(mean);
  }

  // Two-sided 90% Student t values keyed by degrees of freedom (n - 1), for n = 3 to 6.
  const T90 = { 2: 2.92, 3: 2.3534, 4: 2.1318, 5: 2.015 };
  const RSD_K = 0.349; // K = (0.6 / √2) × (t90%,5 / √6)

  function max_permitted_rsd({ b, n }) {
    positive({ b });
    if (![3, 4, 5, 6].includes(n)) throw new Error("n must be 3, 4, 5 or 6");
    return (RSD_K * b * Math.sqrt(n)) / T90[n - 1];
  }

  // ------------------------------------------------------------- columns
  function parseColumn(text) {
    const m = String(text).match(/^\s*([\d.]+)\s*[x×*]\s*([\d.]+)\s*(?:mm)?\s*[x×*,]?\s*([\d.]+)\s*(?:µm|um)?\s*$/i);
    if (!m) throw new Error("cannot read column '" + text + "' (use 250x4.6x5)");
    const col = { length_mm: +m[1], diameter_mm: +m[2], particle_um: +m[3] };
    positive(col);
    return col;
  }

  function asColumn(value) {
    return typeof value === "string" ? parseColumn(value) : value;
  }

  const lOverDp = (c) => (c.length_mm * 1000) / c.particle_um;

  function lp_change_percent({ original, new: next }) {
    const a = asColumn(original);
    const b = asColumn(next);
    return (lOverDp(b) / lOverDp(a) - 1) * 100;
  }

  function adjusted_flow_rate({ flow, original, new: next }) {
    positive({ flow });
    const a = asColumn(original);
    const b = asColumn(next);
    return (flow * (b.diameter_mm * b.diameter_mm * a.particle_um)) / (a.diameter_mm * a.diameter_mm * b.particle_um);
  }

  function volumeRatio(a, b) {
    return (b.length_mm * b.diameter_mm * b.diameter_mm) / (a.length_mm * a.diameter_mm * a.diameter_mm);
  }

  function adjusted_injection_volume({ volume, original, new: next }) {
    positive({ volume });
    return volume * volumeRatio(asColumn(original), asColumn(next));
  }

  function adjusted_gradient_time({ time, flow1, flow2, original, new: next }) {
    if (time === 0) return 0;
    positive({ time, flow1, flow2 });
    return time * (flow1 / flow2) * volumeRatio(asColumn(original), asColumn(next));
  }

  function column_void_volume({ length_mm, diameter_mm, total_porosity = 0.65 }) {
    positive({ length_mm, diameter_mm, total_porosity });
    if (total_porosity >= 1) throw new Error("porosity must be below 1");
    return (total_porosity * Math.PI * Math.pow(diameter_mm / 2, 2) * length_mm) / 1000;
  }

  return {
    plate_number,
    plate_number_tangent,
    symmetry_factor,
    resolution,
    resolution_tangent,
    retention_factor,
    separation_factor,
    signal_to_noise,
    peak_to_valley,
    rsd_percent,
    max_permitted_rsd,
    parseColumn,
    lp_change_percent,
    adjusted_flow_rate,
    adjusted_injection_volume,
    adjusted_gradient_time,
    column_void_volume,
    LP_LIMITS: { lower: -25, upper: 50 },
  };
});
