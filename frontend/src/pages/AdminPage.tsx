export function AdminPage() {
    const metrics = [
        { label: "Pending Approvals", value: 6 },
        { label: "Open Complaints", value: 12 },
        { label: "Reviews Flagged", value: 4 },
    ];

    return (
        <div className="view-grid">
            <article className="card panel-admin">
                <h2>Admin Control Room</h2>
                <p>Monitor platform quality, operations, and trust signals.</p>
            </article>
            <article className="card card-wide">
                <h3>Platform Metrics</h3>
                <div className="list">
                    {metrics.map((metric) => (
                        <div key={metric.label} className="list-item">
                            <strong>{metric.label}</strong>
                            <span>{metric.value}</span>
                        </div>
                    ))}
                </div>
            </article>
        </div>
    );
}
