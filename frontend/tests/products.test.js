import test from "node:test";
import assert from "node:assert/strict";
import { calculateEndingBalance, searchProducts, sortProducts } from "../js/products.js";
import { requestJson } from "../js/api.js";

const sample = [
  { id: 1, sku: "K-1", name: "Keyboard" },
  { id: 2, sku: "M-1", name: "Mouse" },
  { id: 3, sku: "C-1", name: "Cable" }
];

test("search by SKU or product name without mutating source", () => {
  const before = structuredClone(sample);
  assert.equal(searchProducts(sample, "mouse").length, 1);
  assert.equal(searchProducts(sample, "K-1")[0].name, "Keyboard");
  assert.deepEqual(sample, before);
});

test("sort products without mutating source", () => {
  const sorted = sortProducts(sample, "name-asc");
  assert.equal(sorted[0].name, "Cable");
  assert.equal(sample[0].name, "Keyboard");
});

test("calculate income and expense balance", () => {
  assert.equal(calculateEndingBalance(10, [
    { type: "income", quantity: 5 },
    { type: "expense", quantity: 4 }
  ]), 11);
});

test("empty movements and zero are valid", () => {
  assert.equal(calculateEndingBalance(0, []), 0);
});

test("reject invalid numbers and insufficient stock", () => {
  assert.throws(() => calculateEndingBalance(0, [{ type: "income", quantity: "abc" }]), TypeError);
  assert.throws(() => calculateEndingBalance(2, [{ type: "expense", quantity: 3 }]), RangeError);
});

test("HTTP 404 is an HTTP error, not a network error", async () => {
  const fakeFetch = async () => ({ ok: false, status: 404, json: async () => ({ detail: "Not found" }) });
  await assert.rejects(requestJson("/missing", {}, fakeFetch), /HTTP 404/);
});

test("network failure is reported separately", async () => {
  const fakeFetch = async () => { throw new TypeError("offline"); };
  await assert.rejects(requestJson("/offline", {}, fakeFetch), /Сүлжээний алдаа/);
});

test("invalid JSON is reported separately", async () => {
  const fakeFetch = async () => ({ ok: true, status: 200, json: async () => { throw new SyntaxError("bad json"); } });
  await assert.rejects(requestJson("/bad-json", {}, fakeFetch), /JSON parse алдаа/);
});
