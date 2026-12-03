export default function CategoryTabs({ categories, selected, onSelect }) {
    return (
        <nav className="tabs">
            {categories.map((c) => (
                <button 
                key={c}
                className={c === selected ? "active" : ""}
                onClick={() => onSelect(c)}
                >
                {c}

                </button>    
            ))}
        </nav>
    );
}