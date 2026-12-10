import { requestJson } from "./api.js";
import { getVisibleProducts } from "./inventory.js";

const API_URL = "http://127.0.0.1:8000";

const form = document.querySelector("#product-form");
const skuInput = document.querySelector("#sku");
const nameInput = document.querySelector("#name");
const formMessage = document.querySelector("#form-message");
const searchInput = document.querySelector("#search");
const sortSelect = document.querySelector("#sort");
const productsBody = document.querySelector("#products-body");
const listStatus = document.querySelector("#list-status");
const refreshButton = document.querySelector("#refresh-button");
const balancesBody = document.querySelector("#balances-body");
const balancesStatus = document.querySelector("#balances-status");
const refreshBalancesButton = document.querySelector("#refresh-balances-button");

let products = [];

function showMessage(element, message, type = "") {
  element.textContent = message;
  element.className = type ? `message ${type}` : "message";
}

function renderProducts() {
  const visible = getVisibleProducts(products, searchInput.value, sortSelect.value);
  productsBody.replaceChildren();

  if (visible.length === 0) {
    showMessage(listStatus, products.length === 0
      ? "Одоогоор бараа бүртгэгдээгүй байна."
      : "Хайлтад тохирох бараа олдсонгүй.");
    return;
  }

  const rows = visible.map((product) => {
    const row = document.createElement("tr");
    for (const value of [product.id, product.sku, product.name]) {
      const cell = document.createElement("td");
      cell.textContent = String(value);
      row.append(cell);
    }
    return row;
  });
  productsBody.append(...rows);
  showMessage(listStatus, `Нийт ${visible.length} бараа.`);
}

async function loadProducts() {
  showMessage(listStatus, "Барааны мэдээлэл ачаалж байна...");
  refreshButton.disabled = true;
  try {
    products = await requestJson(`${API_URL}/products`);
    renderProducts();
  } catch (error) {
    products = [];
    productsBody.replaceChildren();
    showMessage(listStatus, error.message, "error");
  } finally {
    refreshButton.disabled = false;
  }
}

async function loadBalances() {
  showMessage(balancesStatus, "Үлдэгдлийн мэдээлэл ачаалж байна...");
  refreshBalancesButton.disabled = true;
  try {
    const balances = await requestJson(`${API_URL}/balances`);
    balancesBody.replaceChildren();
    if (balances.length === 0) {
      showMessage(balancesStatus, "Одоогоор баталгаажсан үлдэгдэл алга.");
      return;
    }
    const rows = balances.map((balance) => {
      const row = document.createElement("tr");
      for (const value of [
        balance.warehouse_name, balance.product_name, balance.sku, balance.quantity,
      ]) {
        const cell = document.createElement("td");
        cell.textContent = String(value);
        row.append(cell);
      }
      return row;
    });
    balancesBody.append(...rows);
    showMessage(balancesStatus, `Нийт ${balances.length} үлдэгдлийн мөр.`);
  } catch (error) {
    balancesBody.replaceChildren();
    showMessage(balancesStatus, error.message, "error");
  } finally {
    refreshBalancesButton.disabled = false;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const sku = skuInput.value.trim();
  const name = nameInput.value.trim();

  if (!sku || !name) {
    showMessage(formMessage, "SKU болон барааны нэрийг бөглөнө үү.", "error");
    return;
  }

  const submitButton = form.querySelector('button[type="submit"]');
  submitButton.disabled = true;
  showMessage(formMessage, "Бүртгэж байна...");
  try {
    await requestJson(`${API_URL}/products`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ sku, name }),
    });
    form.reset();
    showMessage(formMessage, "Бараа амжилттай бүртгэгдлээ.", "success");
    await loadProducts();
    skuInput.focus();
  } catch (error) {
    showMessage(formMessage, error.message, "error");
  } finally {
    submitButton.disabled = false;
  }
});

searchInput.addEventListener("input", renderProducts);
sortSelect.addEventListener("change", renderProducts);
refreshButton.addEventListener("click", loadProducts);
refreshBalancesButton.addEventListener("click", loadBalances);

loadProducts();
loadBalances();
