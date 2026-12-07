export async function requestJson(url, options = {}) {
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
