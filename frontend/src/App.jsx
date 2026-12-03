import { useState } from "react";
import CategoryTabs from "./components/CategoryTabs";
import FeedMap from "./components/FeedMap";
import { useCategories } from "./hooks/useCategories";
import { useItems } from "./hooks/useItems";

export default function App() {
  const categories = useCategories();
  const [selected, setSelected] = useState(null);
  const category = selected ?? categories[0];
  const { items, loading, error } = useItems(category);

  let status = null;
  if (loading) status = "Loading…";
  else if (error) status = `Failed to load: ${error.message}`;
  else if (category && items.length === 0) status = "No items with a location in this category";

  return (
    <>
      <CategoryTabs categories={categories} selected={category} onSelect={setSelected} />
      <div className="map-wrap">
        <FeedMap items={items} />
        {status && <div className="status">{status}</div>}
      </div>
    </>
  );
}