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

## Architecture Diagram

```plantuml
@startuml
!theme plain
skinparam monochrome true

actor User
queue "WhatsApp API" as WhatsApp

rectangle "AI Arogya Sahayak" {
  component "Admin Dashboard\n(React, GCS)" as Frontend
  component "WhatsApp Bot Backend\n(FastAPI, Cloud Run)" as Backend
  database "GCP Cloud SQL\n(PostgreSQL)" as Database
  collections "GCP Cloud Storage\n(Knowledge Base)" as KnowledgeBase
  cloud "GCP Artifact Registry" as ArtifactRegistry

  User -- Frontend : Manages
  User -- WhatsApp : Messages
  WhatsApp <-> Backend : Webhooks / Messages
  Backend -- Database : Reads/Writes
  Backend -- KnowledgeBase : Reads
  Backend -- ArtifactRegistry : Pulls Image (via Cloud Run)

  Frontend --> KnowledgeBase : Serves Static Files
}

@enduml
```

To render this diagram:
1.  Install PlantUML (e.g., `brew install plantuml` or download from [plantuml.com](https://plantuml.com/)).
2.  Save the above PlantUML code to a file (e.g., `docs/architecture.puml`).
3.  Run `plantuml docs/architecture.puml` to generate `docs/architecture.png`.

## Getting Started

Refer to the `docs/architecture.md` for detailed development workflow and setup instructions.

## Deployment

This project includes a GitHub Actions pipeline (`.github/workflows/deploy.yml`) that automatically builds and deploys the application to Google Cloud Platform (GCP).

### Prerequisites

1.  **GCP Project**: You must have an active GCP project.
2.  **Service Account**: Create a Service Account with the following roles:
    *   `Artifact Registry Administrator`
    *   `Storage Admin`
    *   `Cloud Run Admin`
    *   `Service Account User`
    *   `Editor` (for Terraform to manage other resources)
3.  **APIs Enabled**: Ensure the following APIs are enabled in your GCP project:
    *   Artifact Registry API
    *   Cloud Run API
    *   Cloud Build API (optional, if using Cloud Build)
    *   Cloud Storage API

### GitHub Secrets

Configure the following secrets in your GitHub repository settings (`Settings` > `Secrets and variables` > `Actions`):

*   `GCP_PROJECT_ID`: Your Google Cloud Project ID.
*   `GCP_SA_KEY`: The JSON key of the Service Account created above.

### Pipeline Workflow

On a push to `main`:
1.  **Setup Infrastructure**: Runs `terraform apply` to provision the Artifact Registry and Storage Bucket.
2.  **Deploy Backend**: Builds the Docker image for the `whatsapp-bot` and deploys it to Cloud Run.
3.  **Deploy Frontend**: Builds the `admin-dashboard` React app and syncs the static files to the GCS Bucket.

## Tech Stack Highlights

-   **Backend:** Python 3.10+, FastAPI
-   **Frontend (Admin):** React 18+, TypeScript, Material-UI, Tailwind CSS
-   **Database:** PostgreSQL (Cloud SQL)
-   **Cloud:** Google Cloud Platform (GCP)
-   **CI/CD:** GitHub Actions
-   **Containerization:** Docker, GCP Cloud Run
