import test from "node:test";
import assert from "node:assert/strict";
import { getVisibleProducts, calculateEndingBalance } from "./inventory.js";

const sample = [
  { id: 1, sku: "B02", name: "Будаа" },
  { id: 2, sku: "A01", name: "Гурил" },
  { id: 3, sku: "C03", name: "Сүү" },
  { id: 4, sku: "D04", name: "Давс" },
  { id: 5, sku: "E05", name: "Элсэн чихэр" },
];

test("search matches product name and SKU", () => {
  assert.deepEqual(getVisibleProducts(sample, "гур", "name-asc"), [sample[1]]);
  assert.equal(getVisibleProducts(sample, "C03", "name-asc").length, 1);
});

test("sort returns a new array and keeps source data unchanged", () => {
  const original = sample.map((item) => item.name);
  const ascending = getVisibleProducts(sample, "", "name-asc");
  const descending = getVisibleProducts(sample, "", "name-desc");
  assert.deepEqual(
    ascending.map((item) => item.name),
    [...original].sort((a, b) => a.localeCompare(b, "mn"))
  );
  assert.deepEqual(
    descending.map((item) => item.name),
    [...original].sort((a, b) => b.localeCompare(a, "mn"))
  );
  assert.deepEqual(sample.map((item) => item.name), original);
  assert.notEqual(ascending, sample);
});

test("empty search returns all records and unmatched search returns none", () => {
  assert.equal(getVisibleProducts(sample, "", "sku-asc").length, 5);
  assert.equal(getVisibleProducts(sample, "байхгүй", "name-asc").length, 0);
});

test("ending balance calculates 10 + 5 - 4 = 11", () => {
  assert.equal(calculateEndingBalance(10, [5], [4]), 11);
});

test("empty movements and zero are valid", () => {
  assert.equal(calculateEndingBalance(0, [], []), 0);
  assert.equal(calculateEndingBalance("10", ["5"], ["4"]), 11);
});

test("negative, invalid and insufficient quantities are rejected", () => {
  assert.throws(() => calculateEndingBalance(-1, [], []), /Эхний үлдэгдэл/);
  assert.throws(() => calculateEndingBalance(10, ["abc"], []), /Орлого/);
  assert.throws(() => calculateEndingBalance(10, [], [-1]), /Зарлага/);
  assert.throws(() => calculateEndingBalance(10, [], [11]), /Үлдэгдэл хүрэлцэхгүй/);
});
