import test from "node:test";
import assert from "node:assert/strict";
import { requestJson } from "./api.js";

test("HTTP 200 returns JSON data", async () => {
  const originalFetch = globalThis.fetch;
  globalThis.fetch = async () => ({
    ok: true, status: 200,
    json: async () => [{ id: 1, sku: "A1", name: "Гурил" }],
  });
  try {
    const data = await requestJson("/products");
    assert.equal(data[0].sku, "A1");
  } finally { globalThis.fetch = originalFetch; }
});

test("HTTP 404 is handled as an HTTP error", async () => {
  const originalFetch = globalThis.fetch;
  globalThis.fetch = async () => ({
    ok: false, status: 404,
    json: async () => ({ detail: "Бараа олдсонгүй" }),
  });
  try {
    await assert.rejects(requestJson("/products/999"), /Бараа олдсонгүй/);
  } finally { globalThis.fetch = originalFetch; }
});

test("network failure is reported separately", async () => {
  const originalFetch = globalThis.fetch;
  globalThis.fetch = async () => { throw new TypeError("Failed to fetch"); };
  try {
    await assert.rejects(requestJson("/products"), /Сервертэй холбогдож чадсангүй/);
  } finally { globalThis.fetch = originalFetch; }
});

test("invalid JSON response is reported as a parse error", async () => {
  const originalFetch = globalThis.fetch;
  globalThis.fetch = async () => ({
    ok: true, status: 200,
    json: async () => { throw new SyntaxError("Unexpected token"); },
  });
  try {
    await assert.rejects(requestJson("/products"), /JSON форматтай биш/);
  } finally { globalThis.fetch = originalFetch; }
});
