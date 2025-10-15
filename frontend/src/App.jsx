import { useState } from "react";

export default function App() {
    const [url, setUrl] = useState("");
    const [query, setQuery] = useState("");
    const [results, setResults] = useState([]);
    const [loading, setLoading] = useState(false);

    const handleSearch = async (e) => {
        e.preventDefault();
        setLoading(true);
        setResults([]);
        const res = await fetch("http://127.0.0.1:8000/search", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ url, query }),
        });
        const data = await res.json();
        setResults(data.results || []);
        setLoading(false);
    };

    return (
        <div className="p-6 max-w-3xl mx-auto">
            <h1 className="text-4xl font-extrabold mb-6 text-center text-purple-600">🔍 HTML Chunk Search</h1>
            <form onSubmit={handleSearch} className="flex flex-col gap-3">
                <input
                    type="text"
                    value={url}
                    onChange={(e) => setUrl(e.target.value)}
                    placeholder="Enter website URL"
                    className="border p-2 rounded"
                    required
                />
                <input
                    type="text"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="Enter search query"
                    className="border p-2 rounded"
                    required
                />
                <button
                    type="submit"
                    className="bg-blue-500 hover:bg-blue-600 text-white p-2 rounded"
                >
                    {loading ? "Searching..." : "Search"}
                </button>
            </form>

            <div className="mt-6">
                {results.map((r, i) => (
                    <div key={i} className="border rounded p-3 mb-3 shadow-sm bg-gray-50">
                        <div dangerouslySetInnerHTML={{ __html: r.html }} />
                        <p className="text-sm text-gray-500">Relevance: {r.score.toFixed(3)}</p>
                    </div>
                ))}
            </div>
        </div>
    );
}
