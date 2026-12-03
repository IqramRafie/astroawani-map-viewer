async function getJson(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`API error ${res.status}`);
  return res.json();
}

export const getCategories = () => getJson("/api/categories");

export const getItems = (category) =>
  getJson(`/api/items?category=${encodeURIComponent(category)}`);