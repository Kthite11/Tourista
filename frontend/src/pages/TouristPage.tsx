import { useEffect, useMemo, useState } from "react";

import { fetchPackages } from "../lib/api";

type PackageItem = {
    id: number;
    title: string;
    city: string;
    price: number;
    rating: number;
};

export function TouristPage() {
    const [packages, setPackages] = useState<PackageItem[]>([]);
    const [city, setCity] = useState("Pune");

    useEffect(() => {
        fetchPackages(city)
            .then(setPackages)
            .catch(() => {
                setPackages([
                    { id: 1, title: "Lavasa Weekend", city: "Pune", price: 6999, rating: 4.5 },
                    { id: 2, title: "Sinhagad Sunrise", city: "Pune", price: 1999, rating: 4.2 },
                ]);
            });
    }, [city]);

    const averagePrice = useMemo(() => {
        if (!packages.length) {
            return 0;
        }
        const total = packages.reduce((sum, pkg) => sum + pkg.price, 0);
        return Math.round(total / packages.length);
    }, [packages]);

    return (
        <div className="view-grid">
            <article className="card card-soft">
                <h2>Tourist View</h2>
                <label className="field">
                    City
                    <input value={city} onChange={(e) => setCity(e.target.value)} />
                </label>
                <p className="muted">Avg package price: INR {averagePrice}</p>
            </article>
            <article className="card card-wide">
                <h3>Available Packages</h3>
                <div className="list">
                    {packages.map((pkg) => (
                        <div key={pkg.id} className="list-item">
                            <div>
                                <strong>{pkg.title}</strong>
                                <p className="muted">{pkg.city}</p>
                            </div>
                            <div>
                                <p>INR {pkg.price}</p>
                                <p className="muted">{pkg.rating}/5</p>
                            </div>
                        </div>
                    ))}
                </div>
            </article>
        </div>
    );
}
