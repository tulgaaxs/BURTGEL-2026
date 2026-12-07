import { addProduct, getProducts } from "./api.js";
import { searchProducts, sortProducts } from "./products.js";

const form = document.querySelector("#product-form");
const skuInput = document.querySelector("#sku");
const nameInput = document.querySelector("#name");
const formMessage = document.querySelector("#form-message");
const listStatus = document.querySelector("#list-status");
const searchInput = document.querySelector("#search");
const sortSelect = document.querySelector("#sort");
const productsBody = document.querySelector("#products-body");

let products = [];

function renderProducts() {
  const filtered = sortProducts(searchProducts(products, searchInput.value), sortSelect.value);
  productsBody.replaceChildren();

  if (filtered.length === 0) {
    listStatus.textContent = products.length === 0
      ? "Одоогоор бараа бүртгэгдээгүй байна."
      : "Хайлтад тохирох бараа олдсонгүй.";
    return;
  }

  listStatus.textContent = `${filtered.length} бараа`;
  for (const product of filtered) {
    const row = document.createElement("tr");
    for (const value of [product.id, product.sku, product.name]) {
      const cell = document.createElement("td");
      cell.textContent = String(value);
      row.append(cell);
    }
    productsBody.append(row);
  }
}

async function loadProducts() {
  listStatus.textContent = "Ачаалж байна…";
  try {
    products = await getProducts();
    renderProducts();
  } catch (error) {
    listStatus.textContent = error.message;
    listStatus.classList.add("error");
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  formMessage.classList.remove("error");
  const payload = { sku: skuInput.value.trim(), name: nameInput.value.trim() };
  if (!payload.sku || !payload.name) {
    formMessage.textContent = "SKU болон барааны нэрийг бөглөнө үү.";
    formMessage.classList.add("error");
    (!payload.sku ? skuInput : nameInput).focus();
    return;
  }

  const submitButton = form.querySelector("button[type=submit]");
  submitButton.disabled = true;
  formMessage.textContent = "Хадгалж байна…";
  try {
    const created = await addProduct(payload);
    products.push(created);
    form.reset();
    formMessage.textContent = `Амжилттай бүртгэлээ: ${created.sku}`;
    renderProducts();
    skuInput.focus();
  } catch (error) {
    formMessage.textContent = error.message;
    formMessage.classList.add("error");
  } finally {
    submitButton.disabled = false;
  }
});

searchInput.addEventListener("input", renderProducts);
sortSelect.addEventListener("change", renderProducts);
loadProducts();
