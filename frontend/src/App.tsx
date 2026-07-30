import { Navigate, Route, Routes } from "react-router-dom";

import { AppShell } from "./components/AppShell";
import { AdminPage } from "./pages/AdminPage";
import { CompanyPage } from "./pages/CompanyPage";
import { TouristPage } from "./pages/TouristPage";

export default function App() {
    return (
        <Routes>
            <Route element={<AppShell />}>
                <Route path="/tourist" element={<TouristPage />} />
                <Route path="/company" element={<CompanyPage />} />
                <Route path="/admin" element={<AdminPage />} />
                <Route path="*" element={<Navigate to="/tourist" replace />} />
            </Route>
        </Routes>
    );
}
