import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import vm from "node:vm";

const source = await readFile(new URL("./app.js", import.meta.url), "utf8");
const functionSource = source.slice(
  source.indexOf("function getVisibleProducts"),
  source.indexOf("\nfunction renderProducts")
);
const getVisibleProducts = vm.runInNewContext(
  `${functionSource}\ngetVisibleProducts`
);

const sample = [
  { id: 1, sku: "B02", name: "Будаа" },
  { id: 2, sku: "A01", name: "Гурил" },
  { id: 3, sku: "C03", name: "Сүү" },
];

test("search matches product name and SKU", () => {
  assert.deepEqual(
    JSON.parse(JSON.stringify(getVisibleProducts(sample, "гур", "name-asc"))),
    [sample[1]]
  );
  assert.equal(getVisibleProducts(sample, "C03", "name-asc").length, 1);
});

test("sort ascending and descending without mutating input", () => {
  const original = sample.map((item) => item.name);
  const ascending = getVisibleProducts(sample, "", "name-asc");
  const descending = getVisibleProducts(sample, "", "name-desc");
  assert.equal(ascending[0].name, "Гурил");
  assert.equal(descending[0].name, "Сүү");
  assert.deepEqual(sample.map((item) => item.name), original);
});

test("empty search returns all records; no match returns empty list", () => {
  assert.equal(getVisibleProducts(sample, "", "sku-asc").length, 3);
  assert.equal(getVisibleProducts(sample, "байхгүй", "name-asc").length, 0);
});
