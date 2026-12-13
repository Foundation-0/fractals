// Checks for fractal-landscapes/model.js (PR #42, 1D midpoint-displacement landscapes).
// Run: node tests/fractal-landscapes.mjs   (also run by tests/run.mjs)
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { mulberry32, generate, variogram, fitH, dyadicLags, estimateH, exactAlignedVariance, exactVariogram } = require('../fractal-landscapes/model.js');

let fails = 0;
function check(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}\n      ${detail}`);
  if (!ok) fails++;
}
const mean = v => v.reduce((a, b) => a + b, 0) / v.length;
const sd = v => { const m = mean(v); return Math.sqrt(v.reduce((s, x) => s + (x - m) * (x - m), 0) / (v.length - 1)); };
const seedStream = (seed, R) => { const rng = mulberry32(seed); return Array.from({ length: R }, () => Math.floor(rng() * 2 ** 32)); };

// --- validation and exact repeatability ---
{
  const bad = [[1, 0.5], [25, 0.5], [2.5, 0.5], ['8', 0.5], [2, 0], [2, 1], [2, NaN], [2, Infinity]];
  const threw = bad.every(([n, H]) => { try { generate(n, H); return false; } catch (e) { return e instanceof RangeError; } });
  const throws = f => { try { f(); return false; } catch (e) { return e instanceof RangeError; } };
  const estThrew = throws(() => estimateH([0, 0, 0, 0, 0])) && throws(() => estimateH(new Array(65).fill(0)));
  const fitThrew = throws(() => fitH([{ lag: 1, v: 1 }])) && throws(() => fitH([{ lag: 1, v: 0 }, { lag: 2, v: 1 }]));
  const otherThrew = [() => generate(4, 0.5, 1.5), () => generate(4, 0.5, 1, { pinned: 'yes' }), () => generate(4, 0.5, 1, null),
    () => exactAlignedVariance(4, 0.5, 3), () => exactAlignedVariance(13, 0.5, 1), () => exactVariogram(4, 0.5, [1, 6]),
    () => variogram([0, 1, 2], [3])].every(throws);
  const a = generate(8, 0.5, 42), b = generate(8, 0.5, 42);
  const same = a.length === 257 && a.every((v, i) => v === b[i]) && a[0] === 0;
  const vg = variogram(generate(4, 0.5, 1), [1, 2]);
  check('validation + exact repeatability', threw && estThrew && fitThrew && otherThrew && same && vg.length === 2 && vg.every(p => p.v > 0),
    `RangeError on bad (n,H): ${threw}; estimateH/fitH throw on too few lags/points or zero variance: ${estThrew && fitThrew}; ` +
    `RangeError on bad seed/opts/lag/size: ${otherThrew}; ` +
    `same seed gives identical y (len ${a.length}, y[0]=${a[0]}): ${same}; variogram ok: ${vg.length === 2 && vg.every(p => p.v > 0)}`);
}

// --- fitH regression on an exact power law, lags 1..64 dyadic ---
for (const H of [0.25, 0.5, 0.75]) {
  const pts = dyadicLags(64, 64).map(lag => ({ lag, v: 3.7 * Math.pow(lag, 2 * H) }));
  const est = fitH(pts);
  check(`fitH regression on v = 3.7 lag^(2H), H=${H}`, Math.abs(est - H) < 1e-12,
    `fitH over ${pts.length} points = ${est}, |err| = ${Math.abs(est - H).toExponential(2)}`);
}

// --- variogram() and estimateH() on fixed profiles, deterministic ---
// These exercise model.js itself, so a variogram that sums instead of averaging, or an estimateH that fits
// a different lag range, fails them whatever the seeds.
{
  // y = 0, 1, 3, 6, 10. Lag 1 increments 1, 2, 3, 4: mean square 30/4. Lag 2: 3, 5, 7: 83/3. Lag 4: 10: 100.
  const vg = variogram([0, 1, 3, 6, 10], [1, 2, 4]);
  const want = [30 / 4, 83 / 3, 100];
  const ok = vg.every((p, i) => Math.abs(p.v - want[i]) < 1e-12);
  check('variogram on 0, 1, 3, 6, 10 is the hand-computed mean square', ok,
    `got ${vg.map(p => p.v.toFixed(6)).join(', ')}; want 7.5, 27.666667, 100 (a sum would give 30, 83, 100)`);
  // estimateH against an independent re-implementation: its own loops, lags 1, 2, ..., N/16 written out.
  let worst = 0;
  for (const [n, H, seed] of [[8, 0.3, 11], [11, 0.75, 12]]) {
    const y = generate(n, H, seed), N = y.length - 1, xs = [], ys = [];
    for (let lag = 1; lag <= N / 16; lag *= 2) {
      let s = 0; for (let i = 0; i + lag <= N; i++) s += (y[i + lag] - y[i]) ** 2;
      xs.push(Math.log(lag)); ys.push(Math.log(s / (N + 1 - lag)));
    }
    const mx = xs.reduce((a, b) => a + b) / xs.length, my = ys.reduce((a, b) => a + b) / ys.length;
    let num = 0, den = 0; xs.forEach((x, i) => { num += (x - mx) * (ys[i] - my); den += (x - mx) ** 2; });
    worst = Math.max(worst, Math.abs(estimateH(y) - num / den / 2));
  }
  check('estimateH equals an independent fit over lags 1..N/16 (n=8 and n=11)', worst < 1e-12,
    `max |difference| ${worst.toExponential(2)}`);
}

// --- exact moments, deterministic ---
{
  const n = 8, N = 1 << n;
  for (const H of [0.25, 0.5, 0.75]) {
    let maxRel = 0;
    for (const l of dyadicLags(N, N / 2)) {
      const closed = (4 / 3) / (Math.pow(2, 2 - 2 * H) - 1) * (Math.pow(l / N, 2 * H) - Math.pow(l / N, 2));
      maxRel = Math.max(maxRel, Math.abs(exactAlignedVariance(n, H, l, { pinned: true }) - closed) / Math.abs(closed));
    }
    check(`exactAlignedVariance (pinned, n=8, H=${H}) vs closed form, lags 1..N/2`, maxRel < 1e-9,
      `max relative error over dyadic lags 1..${N / 2}: ${maxRel.toExponential(2)}`);
  }
  // With a free end the aligned variances are an exact power law, c * lag^2H, at every H, which also checks
  // the free end's amplitude (shared by generate and exactAlignedVariance, so the statistical check can't).
  for (const H of [0.25, 0.5, 0.75]) {
    const vs = dyadicLags(N, N).map(l => exactAlignedVariance(n, H, l) / Math.pow(l, 2 * H));
    const spread = Math.max(...vs) / Math.min(...vs) - 1;
    check(`free end H=${H}: exact aligned variance / lag^2H is constant over lags 1..N`, spread < 1e-9,
      `relative spread ${spread.toExponential(2)}`);
  }
}

// --- noise-free fit at the quoted size, deterministic (the numbers the README's bias split rests on) ---
{
  const n = 11, lags = dyadicLags(1 << n, (1 << n) / 16);
  const README_NF = { 0.25: 0.2946, 0.5: 0.5000, 0.75: 0.7397 };
  const got = [0.25, 0.5, 0.75].map(H => [H, fitH(exactVariogram(n, H, lags))]);
  check('noise-free fit of the exact all-pairs variogram (n=11, lags 1..128) matches the README', got.every(([H, v]) => Math.abs(v - README_NF[H]) < 5e-5),
    got.map(([H, v]) => `H=${H}: ${v.toFixed(6)} (README ${README_NF[H].toFixed(4)})`).join(' | '));
}

// --- generator vs exact moments, statistical (free end, n=8, R=400, one mulberry32(20261126) stream) ---
{
  const n = 8, N = 1 << n, R = 400, lags = [1, 4, 16];
  const seeds = seedStream(20261126, 3 * R);
  let si = 0, allOk = true; const lines = [];
  for (const H of [0.25, 0.5, 0.75]) {
    const means = lags.map(() => []);
    for (let r = 0; r < R; r++) {
      const y = generate(n, H, seeds[si++]);
      for (let k = 0; k < lags.length; k++) {
        const lag = lags[k]; let s = 0, cnt = 0;
        for (let i = 0; i + lag <= N; i += lag) { const d = y[i + lag] - y[i]; s += d * d; cnt++; }
        means[k].push(s / cnt); // mean over aligned pairs
      }
    }
    for (let k = 0; k < lags.length; k++) {
      const m = mean(means[k]), se = sd(means[k]) / Math.sqrt(R);
      const exact = exactAlignedVariance(n, H, lags[k]);
      const z = (m - exact) / se;
      lines.push(`H=${H} lag ${lags[k]}: mean ${m.toFixed(6)} vs exact ${exact.toFixed(6)}, SE ${se.toFixed(6)}, z ${z.toFixed(2)}`);
      if (!(Math.abs(m - exact) < 4 * se)) allOk = false;
    }
  }
  check('generator matches exact aligned variances (free end, n=8, R=400)', allOk, lines.join(' | '));
}

// --- estimator calibration (free end, n=11, R=200 per H, seeds from one mulberry32(7) stream) ---
// CALIBRATED: [mean, SE] of estimateH over 40000 runs per H, printed by `node fractal-landscapes/table.mjs`
// (n=11, free end, seeds from one mulberry32(99) stream, H taken in the order 0.25, 0.5, 0.75). The check
// below uses a separate seed stream, so it detects a change in the code's output, and its tolerance
// includes the calibration's own sampling error.
const CALIBRATED = {
  0.25: [0.29320910560557584, 0.00008788984396394941],
  0.5: [0.4979727366984141, 0.00010576924900380185],
  0.75: [0.7349044299416, 0.00015123754899955597],
};
{
  const R = 200, n = 11;
  const seeds = seedStream(7, 3 * R);
  let si = 0;
  for (const H of [0.25, 0.5, 0.75]) {
    const ests = Array.from({ length: R }, () => estimateH(generate(n, H, seeds[si++])));
    const m = mean(ests), se = sd(ests) / Math.sqrt(R), bias = m - H;
    const [cal, seCal] = CALIBRATED[H], tol = 4 * Math.hypot(se, seCal), diff = Math.abs(m - cal), ok = diff < tol;
    check(`calibration n=11 free end H=${H} (R=200)`, ok,
      `mean ${m.toFixed(4)}, SE ${se.toFixed(4)}, bias ${bias.toFixed(4)}; CALIBRATED ${cal.toFixed(4)} (SE ${seCal.toFixed(4)}), ` +
      `|diff| ${diff.toFixed(4)} ${ok ? '<' : '>='} 4 sqrt(SE^2 + SE_cal^2) = ${tol.toFixed(4)}`);
    console.log(`      2 - H_est (assumes D = 2 - H; not a measurement of D): ${(2 - m).toFixed(4)}`);
  }
}

// --- exact fBm control: Cholesky factorisation of the fBm covariance on t = 1..N (N=256), y[0]=0 ---
// A smoke test at 257 points. The control at the quoted size (2049 points, Davies-Harte) is in
// fractal-landscapes/table.mjs, which is where the README's numbers come from.
{
  const N = 256, R = 200;
  const rng = mulberry32(31337);
  for (const H of [0.25, 0.5, 0.75]) {
    const C = Array.from({ length: N }, (_, i) => Array.from({ length: N }, (_, j) => {
      const s = i + 1, t = j + 1;
      return 0.5 * (Math.pow(s, 2 * H) + Math.pow(t, 2 * H) - Math.pow(Math.abs(s - t), 2 * H));
    }));
    const L = Array.from({ length: N }, () => new Float64Array(N)); // Cholesky: C = L L^T
    for (let i = 0; i < N; i++) for (let j = 0; j <= i; j++) {
      let s = C[i][j];
      for (let k = 0; k < j; k++) s -= L[i][k] * L[j][k];
      L[i][j] = j === i ? Math.sqrt(s) : s / L[j][j];
    }
    const biases = [];
    for (let r = 0; r < R; r++) {
      const z = new Float64Array(N); // gaussian draws from mulberry32 via Box-Muller
      for (let i = 0; i < N; i += 2) {
        const u1 = 1 - rng(), u2 = rng(), rad = Math.sqrt(-2 * Math.log(u1));
        z[i] = rad * Math.cos(2 * Math.PI * u2);
        if (i + 1 < N) z[i + 1] = rad * Math.sin(2 * Math.PI * u2);
      }
      const y = new Array(N + 1); y[0] = 0;
      for (let i = 0; i < N; i++) { let s = 0; for (let k = 0; k <= i; k++) s += L[i][k] * z[k]; y[i + 1] = s; }
      biases.push(estimateH(y) - H);
    }
    const mb = mean(biases), se = sd(biases) / Math.sqrt(R);
    check(`exact fBm control H=${H} (Cholesky, N=256, R=200)`, Number.isFinite(mb) && Math.abs(mb) < 0.05,
      `estimator mean bias on exact fBm: ${mb.toFixed(4)} (SE ${se.toFixed(4)})`);
  }
}

// --- pinned bridge, informational ---
{
  const R = 200, n = 11, H = 0.75;
  const ests = seedStream(555, R).map(s => estimateH(generate(n, H, s, { pinned: true })));
  const m = mean(ests);
  console.log(`INFO  pinned bridge n=11 H=0.75 (R=200): mean estimate ${m.toFixed(4)} (bias ${(m - H).toFixed(4)}, informational)`);
}

if (fails) { console.log(`\n${fails} check(s) failed`); process.exit(1); }
else console.log('\nall checks pass');
