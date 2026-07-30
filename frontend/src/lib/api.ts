const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

type ApiPackage = {
    id: number;
    title: string;
    city: string;
    price: number;
    rating: number;
};

export async function fetchPackages(city?: string): Promise<ApiPackage[]> {
    const query = city ? `?city=${encodeURIComponent(city)}` : "";
    const response = await fetch(`${API_BASE_URL}/packages${query}`);
    if (!response.ok) {
        throw new Error("Failed to load packages");
    }
    return (await response.json()) as ApiPackage[];
}
