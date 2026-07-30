export function CompanyPage() {
    const actions = ["Create Package", "Update Pricing", "Publish Media", "Review Bookings"];

    return (
        <div className="view-grid">
            <article className="card panel-company">
                <h2>Company Dashboard</h2>
                <p>Operate your travel inventory and adjust offers in real time.</p>
            </article>
            <article className="card card-wide">
                <h3>Quick Actions</h3>
                <div className="actions">
                    {actions.map((action) => (
                        <button key={action} type="button" className="pill-button">
                            {action}
                        </button>
                    ))}
                </div>
            </article>
        </div>
    );
}
