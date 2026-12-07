export function getVisibleProducts(items, searchText, sortValue) {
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

function sumNonNegative(values, fieldName) {
  return values.reduce((total, value) => {
    if (typeof value === "string" && value.trim() === "") {
      throw new Error(`${fieldName}: хоосон утга зөвшөөрөхгүй`);
    }
    const quantity = Number(value);
    if (!Number.isFinite(quantity) || quantity < 0) {
      throw new Error(`${fieldName}: 0 буюу түүнээс их тоо оруулна уу`);
    }
    return total + quantity;
  }, 0);
}

export function calculateEndingBalance(openingBalance, incomes, expenses) {
  if (typeof openingBalance === "string" && openingBalance.trim() === "") {
    throw new Error("Эхний үлдэгдэл хоосон байна");
  }
  const opening = Number(openingBalance);
  if (!Number.isFinite(opening) || opening < 0) {
    throw new Error("Эхний үлдэгдэл 0 буюу түүнээс их тоо байх ёстой");
  }

  const totalIncome = sumNonNegative(incomes, "Орлого");
  const totalExpense = sumNonNegative(expenses, "Зарлага");
  const ending = opening + totalIncome - totalExpense;

  if (ending < 0) {
    throw new Error("Үлдэгдэл хүрэлцэхгүй");
  }
  return ending;
}
