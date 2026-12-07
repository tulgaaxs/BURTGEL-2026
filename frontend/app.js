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

let products = [];

function showMessage(element, message, type = "") {
  element.textContent = message;
  element.className = type ? `message ${type}` : "message";
}

async function requestJson(url, options = {}) {
  let response;
  try {
    response = await fetch(url, options);
  } catch {
    throw new Error("Сервертэй холбогдож чадсангүй. API ажиллаж байгаа эсэхийг шалгана уу.");
  }

  const body = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(body.detail || `HTTP алдаа: ${response.status}`);
  }
  return body;
}

function getVisibleProducts(items, searchText, sortValue) {
  const term = searchText.trim().toLocaleLowerCase();
  const filtered = items.filter((item) =>
    item.name.toLocaleLowerCase().includes(term) ||
    item.sku.toLocaleLowerCase().includes(term)
  );

  const [field, direction] = sortValue.split("-");
  return [...filtered].sort((a, b) => {
    const comparison = String(a[field]).localeCompare(String(b[field]), "mn");
    return direction === "desc" ? -comparison : comparison;
  });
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
  try {
    products = await requestJson(`${API_URL}/products`);
    renderProducts();
  } catch (error) {
    products = [];
    productsBody.replaceChildren();
    showMessage(listStatus, error.message, "error");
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

loadProducts();
