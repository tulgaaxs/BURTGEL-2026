const API_BASE = "http://127.0.0.1:8000";

export async function requestJson(url, options = {}, fetchImpl = fetch) {
  let response;
  try {
    response = await fetchImpl(url, options);
  } catch (error) {
    throw new Error("Сүлжээний алдаа: сервертэй холбогдож чадсангүй", { cause: error });
  }

  if (!response.ok) {
    let detail = `HTTP ${response.status}`;
    try {
      const body = await response.json();
      const message = body?.detail?.message || body?.detail;
      if (message) detail += `: ${message}`;
    } catch {
      // Error response JSON биш байж болно.
    }
    throw new Error(detail);
  }

  try {
    return await response.json();
  } catch (error) {
    throw new Error("JSON parse алдаа: серверийн хариу JSON биш байна", { cause: error });
  }
}

export function getProducts(fetchImpl = fetch) {
  return requestJson(`${API_BASE}/products`, {}, fetchImpl);
}

export function addProduct(product, fetchImpl = fetch) {
  return requestJson(`${API_BASE}/products`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(product)
  }, fetchImpl);
}
