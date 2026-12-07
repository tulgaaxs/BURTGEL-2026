export function searchProducts(products, query) {
  const needle = String(query ?? "").trim().toLocaleLowerCase();
  if (!needle) return [...products];
  return products.filter((product) =>
    [product.sku, product.name].some((value) =>
      String(value ?? "").toLocaleLowerCase().includes(needle)
    )
  );
}

export function sortProducts(products, direction = "name-asc") {
  const multiplier = direction === "name-desc" ? -1 : 1;
  return [...products].sort((a, b) =>
    multiplier * String(a.name).localeCompare(String(b.name), "mn")
  );
}

export function calculateEndingBalance(openingBalance, movements = []) {
  const opening = Number(openingBalance);
  if (!Number.isFinite(opening) || opening < 0) {
    throw new TypeError("Эхний үлдэгдэл 0 буюу түүнээс их тоо байх ёстой");
  }
  return movements.reduce((balance, movement) => {
    const quantity = Number(movement.quantity);
    if (!Number.isFinite(quantity) || quantity < 0) {
      throw new TypeError("Хөдөлгөөний тоо хэмжээ буруу байна");
    }
    if (movement.type === "income") return balance + quantity;
    if (movement.type === "expense") {
      if (quantity > balance) throw new RangeError("Үлдэгдэл хүрэлцэхгүй");
      return balance - quantity;
    }
    throw new TypeError("Хөдөлгөөний төрөл income эсвэл expense байна");
  }, opening);
}
