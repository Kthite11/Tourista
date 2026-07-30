# Tourista Project Context

## Project Overview
Tourista is a modern tourism platform designed to help users explore, book, and review travel packages. The platform will have three main types of users:
1. **Tourists** – browse packages, filter by location/price/rating, book packages, leave reviews.
2. **Tourism Companies** – manage packages, set pricing, edit/add/delete offerings, view analytics.
3. **Admin** – approve companies, monitor metrics, manage reviews, handle complaints.

The platform will initially launch in **Pune**, with future scalability to other cities.

---

## End Goals
- Create a **highly responsive**, mobile-first platform.
- Offer **Gen Z and Millennial-themed views**:
  - **Gen Z**: bold colors, trendy UI, Instagram-style cards, interactive animations.
  - **Millennial**: clean, minimal, pastel/light colors, elegant layouts, intuitive UX.
- Support **multi-view dashboards**:
  - Tourist, Company, Admin.
- Allow **real-time updates** for companies (pricing/package updates).
- Enable **booking and payment functionality**.
- Ensure **scalable backend** architecture for future AI features (recommendations, analytics, multi-city support).

---

## Functional Requirements
### For Tourists
- Browse packages by city, price, or rating.
- Filter and sort packages dynamically.
- Add packages to favorites.
- Book and pay for packages via integrated payment gateway.
- Leave ratings and reviews.

### For Tourism Companies
- Add, edit, delete, and update packages.
- Upload images and media for packages.
- Set dynamic pricing.
- View analytics of bookings and customer interactions.

### For Admin
- Approve/reject tourism companies.
- Monitor reviews and ratings.
- View metrics and dashboards for bookings, revenue, and engagement.

---

## Technical Requirements
- **Frontend**: React/Next.js, TailwindCSS, Chakra UI, TypeScript.
- **Backend**: FastAPI, PostgreSQL, Redis for caching, JWT authentication.
- **Deployment**: Docker, docker-compose, GitHub Actions CI/CD, scalable cloud deployment.
- **Database**: Relational design to support multi-city, multi-package scalability.
- **Agentic Workflow**: Backend, Frontend, Deployment agents orchestrated via `master_agent.py`.
- **Version Control**: GitHub CLI (`gh`) for agentic PRs, branching, and skills updates.

---

## UI/UX Guidelines
- **Gen Z View**
  - Bold, bright colors.
  - Instagram-style cards with interactive animations.
  - Trendy fonts/icons and hover effects.
  - Responsive and mobile-first.
- **Millennial View**
  - Clean, minimal, pastel/light colors.
  - Elegant layouts with easy navigation.
  - Smooth animations, subtle hover effects.
  - Responsive design for mobile, tablet, desktop.

---

## Agent Instructions
- Always read `system.md`, `skills/*.md`, and `context.md` before generating code.
- Keep code **modular, scalable, and production-ready**.
- Follow best practices for frontend/backend/deployment.
- Ensure **frontend views respect Gen Z / Millennial guidelines**.
- Remember that the platform is **extensible for future AI recommendations, analytics, and multi-city expansion**.
- Update `skills/*.md` and create PRs via **GitHub CLI** if new skills or improvements are added.

---

## Notes for Developers/Agents
- All generated code should be **well-commented**.
- Keep **responsive layouts** a top priority.
- Ensure **cross-browser compatibility**.
- Ensure **API endpoints are secure and well-documented**.
- Maintain **separation of concerns** between frontend, backend, and deployment.