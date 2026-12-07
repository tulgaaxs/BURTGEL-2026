export async function requestJson(url, options = {}) {
  let response;
  try {
    response = await fetch(url, options);
  } catch {
    throw new Error("Сервертэй холбогдож чадсангүй. API ажиллаж байгаа эсэхийг шалгана уу.");
  }

  let body;
  try {
    body = await response.json();
  } catch {
    throw new Error("Серверийн хариу JSON форматтай биш байна.");
  }

  if (!response.ok) {
    throw new Error(body.detail || `HTTP алдаа: ${response.status}`);
  }
  return body;
}
