// Run with: node --test tests/js/
// Checks the web app's calculators against the shared test vectors.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");

const calc = require(path.join(__dirname, "..", "..", "web", "calculators.js"));
const vectors = JSON.parse(
  fs.readFileSync(path.join(__dirname, "..", "vectors", "calculators.json"), "utf8")
);

for (const c of vectors.cases) {
  test(`${c.fn} ${JSON.stringify(c.args)}`, () => {
    const fn = calc[c.fn];
    assert.equal(typeof fn, "function", `missing JS function ${c.fn}`);
    const got = fn(c.args);
    assert.ok(Math.abs(got - c.expected) <= c.tol, `${c.fn}: expected ${c.expected}, got ${got}`);
  });
}

for (const c of vectors.errors) {
  test(`${c.fn} rejects ${JSON.stringify(c.args)}`, () => {
    assert.throws(() => calc[c.fn](c.args));
  });
}

test("parseColumn reads common notations", () => {
  assert.deepEqual(calc.parseColumn("250x4.6x5"), { length_mm: 250, diameter_mm: 4.6, particle_um: 5 });
  assert.deepEqual(calc.parseColumn("150 × 3.0 mm, 2.7 µm"), { length_mm: 150, diameter_mm: 3, particle_um: 2.7 });
  assert.throws(() => calc.parseColumn("C18 column"));
});
