# AI Arogya Sahayak (WhatsApp Health Bot)

This is the monorepo for the AI Arogya Sahayak project, a WhatsApp Health Bot designed to provide reliable, easy-to-access information on Central Government Health Schemes and other vital services for senior citizens.

## Project Structure

This monorepo is organized as follows:

-   `apps/`: Contains independent applications.
    -   `admin-dashboard/`: React-based frontend for administrative tasks (managing schemes, hospitals, monitoring).
    -   `whatsapp-bot/`: Python FastAPI backend for handling WhatsApp webhooks, bot logic, AI/RAG, STT/TTS integration.
-   `packages/`: Contains shared code and utilities.
    -   `shared/`: Shared TypeScript and Python models, types, and constants to ensure consistency across frontend and backend.
-   `infrastructure/`: Infrastructure as Code (IaC) definitions, primarily using Terraform for GCP deployments.
-   `.github/workflows/`: GitHub Actions for CI/CD pipelines.
-   `scripts/`: Utility scripts for development and deployment.
-   `docs/`: Project documentation (PRD, Architecture, User Stories, etc.).

## Getting Started

Refer to the `docs/architecture.md` for detailed development workflow and setup instructions.

## Tech Stack Highlights

-   **Backend:** Python 3.10+, FastAPI
-   **Frontend (Admin):** React 18+, TypeScript, Material-UI, Tailwind CSS
-   **Database:** PostgreSQL (Cloud SQL)
-   **Cloud:** Google Cloud Platform (GCP)
-   **CI/CD:** GitHub Actions
-   **Containerization:** Docker, GCP Cloud Run
