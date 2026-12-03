import { useEffect, useState } from "react";
import { getItems } from "../api/items";

export function useItems(category) {
    const [items, setItems] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    useEffect(() => {
        if (!category) return;
        let ignore = false;
        setLoading(true);
        setError(null);

        getItems(category)
        .then((data) => !ignore && setItems(data))
        .catch((err) => !ignore && setError(err))
        .finally(() => !ignore && setLoading(false));

        return () => {
            ignore = true;
        };
    }, [category]);

    return { items, loading, error };
}
