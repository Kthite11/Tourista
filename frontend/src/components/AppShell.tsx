import { NavLink, Outlet } from "react-router-dom";

const links = [
    { to: "/tourist", label: "Tourist" },
    { to: "/company", label: "Company" },
    { to: "/admin", label: "Admin" },
];

export function AppShell() {
    return (
        <main className="shell">
            <header className="hero">
                <p className="eyebrow">Tourista Platform</p>
                <h1>Travel Operations Dashboard</h1>
                <p className="lead">Switch between tourist discovery, company operations, and admin monitoring.</p>
                <nav className="tabs" aria-label="Primary Views">
                    {links.map((link) => (
                        <NavLink
                            key={link.to}
                            to={link.to}
                            className={({ isActive }) => (isActive ? "tab tab-active" : "tab")}
                        >
                            {link.label}
                        </NavLink>
                    ))}
                </nav>
            </header>
            <section className="content">
                <Outlet />
            </section>
        </main>
    );
}
