// The numbers the fractal-landscapes README quotes, and the calibration the test pins.
// Run: node fractal-landscapes/table.mjs          (R = 40000 runs per H; about a minute)
//      node fractal-landscapes/table.mjs quick    (R = 2000; a few seconds; same seeds, fewer runs)
//
// Everything is at the size estimateH is quoted at: n = 11, so 2^11 + 1 = 2049 points, lags 1..N/16.
//  1. Calibration: the mean of estimateH over R free-end landscapes, seeds from one mulberry32(99) stream,
//     H taken in the order 0.25, 0.5, 0.75. tests/fractal-landscapes.mjs pins the R = 40000 means and SEs.
//  2. Noise-free fit: fitH of the generator's exact expected variogram over all pairs (exactVariogram).
//     It is what estimateH would return with no sampling noise, so H_nf - H is the generator's own
//     departure from fBm, and mean - H_nf is the estimator's averaging bias on this generator.
//  3. Exact-fBm control at the same 2049 points (Davies-Harte circulant embedding, seeds from
//     mulberry32(31337)). On exact fBm the noise-free fit is H itself, so its mean bias is the estimator's
//     averaging bias alone, to compare with 2.
//  4. Local H by octave: half the slope of the exact all-pairs variogram between lags l and 2l.
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { mulberry32, generate, fitH, dyadicLags, estimateH, exactVariogram } = require('./model.js');

const quick = process.argv[2] === 'quick';
const R = quick ? 2000 : 40000, n = 11, N = 1 << n, HS = [0.25, 0.5, 0.75];
const lags = dyadicLags(N, N / 16);
const seedStream = (seed, k) => { const rng = mulberry32(seed); return Array.from({ length: k }, () => Math.floor(rng() * 2 ** 32)); };
const meanSE = v => {
  const m = v.reduce((a, b) => a + b, 0) / v.length;
  const s = Math.sqrt(v.reduce((a, x) => a + (x - m) * (x - m), 0) / (v.length - 1));
  return { m, se: s / Math.sqrt(v.length) };
};
const f = (x, d = 4) => (x >= 0 ? '+' : '') + x.toFixed(d);

// In-place radix-2 complex FFT (forward); re and im have power-of-two length.
function fft(re, im) {
  const m = re.length;
  for (let i = 1, j = 0; i < m; i++) {
    let bit = m >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; }
  }
  for (let len = 2; len <= m; len <<= 1) {
    const ang = -2 * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang);
    for (let i = 0; i < m; i += len) {
      let cr = 1, ci = 0;
      for (let k = 0; k < len / 2; k++) {
        const a = i + k, b = a + len / 2;
        const tr = re[b] * cr - im[b] * ci, ti = re[b] * ci + im[b] * cr;
        re[b] = re[a] - tr; im[b] = im[a] - ti; re[a] += tr; im[a] += ti;
        const ncr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = ncr;
      }
    }
  }
}

// Davies-Harte: exact fractional Gaussian noise of length N by embedding its covariance in a circulant
// of size 2N, whose eigenvalues are nonnegative for fGn at every H in (0, 1). Its cumulative sum, from
// y[0] = 0, is exact fBm on N + 1 points.
function daviesHarte(H) {
  const M = 2 * N, g = k => 0.5 * (Math.pow(k + 1, 2 * H) - 2 * Math.pow(k, 2 * H) + Math.pow(Math.abs(k - 1), 2 * H));
  const re = new Float64Array(M), im = new Float64Array(M);
  for (let k = 0; k <= N; k++) re[k] = g(k);
  for (let k = 1; k < N; k++) re[M - k] = g(k);
  fft(re, im);
  const lam = Float64Array.from(re);
  if (lam.some(x => x < -1e-9)) throw new Error('circulant embedding is not nonnegative');
  return rng => {
    const gauss = () => { const u1 = 1 - rng(), u2 = rng(); return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2); };
    const wr = new Float64Array(M), wi = new Float64Array(M);
    wr[0] = Math.sqrt(Math.max(lam[0], 0) / M) * gauss();
    wr[N] = Math.sqrt(Math.max(lam[N], 0) / M) * gauss();
    for (let k = 1; k < N; k++) {
      const s = Math.sqrt(Math.max(lam[k], 0) / (2 * M));
      wr[k] = s * gauss(); wi[k] = s * gauss();
      wr[M - k] = wr[k]; wi[M - k] = -wi[k];
    }
    fft(wr, wi);
    const y = new Array(N + 1); y[0] = 0;
    for (let i = 0; i < N; i++) y[i + 1] = y[i] + wr[i];
    return y;
  };
}

console.log(`fractal-landscapes, n = ${n} (${N + 1} points), lags 1..${N / 16}, R = ${R} runs per H${quick ? ' (quick)' : ''}\n`);

const calSeeds = seedStream(99, 3 * R);
const fbmRng = mulberry32(31337);
let si = 0;
const rows = [];
for (const H of HS) {
  const cal = meanSE(Array.from({ length: R }, () => estimateH(generate(n, H, calSeeds[si++]))));
  const nf = fitH(exactVariogram(n, H, lags));
  const draw = daviesHarte(H);
  const fbm = meanSE(Array.from({ length: R }, () => estimateH(draw(fbmRng)) - H));
  rows.push({ H, cal, nf, fbm });
}

console.log('1-3. Bias of estimateH, split into its two causes');
console.log('   H     mean (SE)          total bias   generator (H_nf - H)   averaging (mean - H_nf)   exact-fBm averaging bias (SE)');
for (const { H, cal, nf, fbm } of rows) {
  console.log(`   ${H.toFixed(2)}  ${cal.m.toFixed(4)} (${cal.se.toFixed(4)})   ${f(cal.m - H)}      ${f(nf - H)} (H_nf ${nf.toFixed(4)})   ${f(cal.m - nf)}                   ${f(fbm.m)} (${fbm.se.toFixed(4)})`);
}
console.log('\n   Pinned in tests/fractal-landscapes.mjs as CALIBRATED (mean, se):');
console.log('   ' + rows.map(({ H, cal }) => `${H}: [${cal.m}, ${cal.se}]`).join(', '));

console.log('\n4. Local H by octave (exact all-pairs variogram, free end): half the slope from lag l to 2l');
const oct = dyadicLags(N, N / 2);
for (const H of HS) {
  const ev = exactVariogram(n, H, oct);
  const loc = ev.slice(1).map((p, i) => 0.5 * Math.log(p.v / ev[i].v) / Math.LN2);
  console.log(`   H = ${H.toFixed(2)}: ` + loc.map((h, i) => `${oct[i]}-${oct[i + 1]}: ${h.toFixed(3)}`).join('  '));
}
