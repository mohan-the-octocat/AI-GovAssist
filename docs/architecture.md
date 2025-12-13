# AI Arogya Sahayak (WhatsApp Health Bot) Fullstack Architecture Document

## Introduction
This document outlines the complete fullstack architecture for AI Arogya Sahayak, including backend systems, frontend implementation, and their integration. It serves as the single source of truth for AI-driven development, ensuring consistency across the entire technology stack.

This unified approach combines what would traditionally be separate backend and frontend architecture documents, streamlining the development process for modern fullstack applications where these concerns are increasingly intertwined.

### Starter Template or Existing Project
N/A - Greenfield project. This project will be built from scratch, leveraging modern cloud-native practices and a Python-first backend with a React-based admin UI.

### Change Log
| Date | Version | Description | Author |
| :--- | :------ | :---------- | :----- |
| 2025-12-11 | 1.0 | Initial Architecture Document Draft | Winston (Architect) |

## High Level Architecture

### Technical Summary
The AI Arogya Sahayak will utilize a microservices-oriented architecture deployed on Google Cloud Platform (GCP). The core conversational bot logic, including AI/RAG processing, Speech-to-Text (STT), and Text-to-Speech (TTS), will be implemented using Python (FastAPI). The "frontend" user interface is the WhatsApp messaging platform, with interactions managed via the Meta WhatsApp Business API. A separate, lightweight React application will provide an administrative dashboard for content management and monitoring. The system emphasizes event-driven patterns for asynchronous message processing and robust data pipelines for scheme information.

### Platform and Infrastructure Choice
**Platform:** Google Cloud Platform (GCP)
**Key Services:**
-   **Cloud Run:** For containerized microservices (FastAPI backend components).
-   **Cloud Functions/Pub/Sub:** For asynchronous event processing (e.g., handling WhatsApp webhooks, STT/TTS callbacks).
-   **Vertex AI / Google Cloud Speech-to-Text / Text-to-Speech:** Leveraging GCP's native AI/ML capabilities for core bot functionalities.
-   **Cloud SQL (PostgreSQL):** For structured scheme data, user profiles, and audit logs.
-   **Cloud Storage:** For storing audio files, knowledge base documents for RAG.
-   **API Gateway:** For managing external API access (WhatsApp Webhooks).
**Deployment Host and Regions:** Global region for primary services, with potential for localized deployments for data residency if required in future.

### Repository Structure
**Structure:** Monorepo
**Monorepo Tool:** Not explicitly required for initial setup, but `npm workspaces` for shared frontend/backend config or `Poetry` for Python package management will be considered.
**Package Organization:**
-   `apps/whatsapp-bot/`: Core Python backend for WhatsApp integration, AI, RAG, STT/TTS.
-   `apps/admin-dashboard/`: React application for admin functionalities.
-   `packages/shared/`: Shared TypeScript/Python types, constants, utilities.
-   `infrastructure/`: IaC (Terraform/Pulumi) definitions for GCP resources.

### High Level Architecture Diagram
```mermaid
graph TD
    User(WhatsApp User) --&gt; WhatsAppAPI[Meta WhatsApp Business API]
    WhatsAppAPI -- Webhook --&gt; API_Gateway(GCP API Gateway)
    API_Gateway --&gt; PubSub_In(GCP Pub/Sub - Incoming Messages)
    PubSub_In --&gt; Bot_Service(Cloud Run: Python Bot Service)
    Bot_Service --&gt; STT[Google Cloud Speech-to-Text]
    STT --&gt; Bot_Service
    Bot_Service --&gt; RAG_Service(Cloud Run: RAG & Knowledge Base)
    RAG_Service --&gt; CloudSQL[Cloud SQL: PostgreSQL]
    RAG_Service --&gt; CloudStorage(Cloud Storage: Knowledge Base Docs)
    Bot_Service --&gt; TTS[Google Cloud Text-to-Speech]
    TTS --&gt; Bot_Service
    Bot_Service -- Response --&gt; PubSub_Out(GCP Pub/Sub - Outgoing Messages)
    PubSub_Out --&gt; WhatsAppAPI

    Admin(Admin User) --&gt; Admin_FE(Cloud Run/Storage: React Admin Dashboard)
    Admin_FE --&gt; Admin_API(Cloud Run: Admin API)
    Admin_API --&gt; CloudSQL
```

### Architectural Patterns
-   **Microservices (Modular Monolith for MVP):** Allows for independent development, deployment, and scaling of bot logic, RAG, and admin functions. _Rationale:_ Provides flexibility for future growth while keeping initial complexity manageable.
-   **Event-Driven Architecture:** Utilizes GCP Pub/Sub for asynchronous message processing, decoupling WhatsApp interactions from core bot logic. _Rationale:_ Essential for handling incoming WhatsApp webhooks efficiently, ensuring quick acknowledgements, and managing variable processing times for AI/STT/TTS components.
-   **Retrieval Augmented Generation (RAG):** Integrates a knowledge base (documents in Cloud Storage, metadata in Cloud SQL) with LLMs to provide accurate, up-to-date scheme information. _Rationale:_ Mitigates AI hallucination risk and ensures factual correctness, critical for government scheme information.
-   **API Gateway:** Provides a single, secure entry point for external interactions (e.g., WhatsApp Webhooks), handles authentication, and rate limiting. _Rationale:_ Enhances security, simplifies API management, and acts as a buffer for backend services.
-   **Component-Based UI (for Admin Dashboard):** Standard pattern for modern web applications using React. _Rationale:_ Promotes reusability, maintainability, and scalability of the administrative interface.

## Tech Stack

### Technology Stack Table
| Category             | Technology               | Version   | Purpose                                      | Rationale                                                                                |
| :------------------- | :----------------------- | :-------- | :------------------------------------------- | :--------------------------------------------------------------------------------------- |
| Backend Language     | Python                   | 3.10+     | Core bot logic, AI/RAG, STT/TTS integration    | Rich ecosystem for AI/ML, data processing, and FastAPI provides high performance.        |
| Backend Framework    | FastAPI                  | Latest    | REST API for bot logic, webhooks             | High performance, async support, auto-generated OpenAPI docs, great for microservices.   |
| Frontend Language    | TypeScript               | 4.x+      | Admin Dashboard development, shared types    | Type safety, improved maintainability for frontend and shared contracts.                 |
| Frontend Framework   | React                    | 18.x+     | Admin Dashboard UI                           | Popular, component-based, strong community support.                                      |
| UI Component Library | Material-UI (MUI)        | 5.x+      | Admin Dashboard UI components                | Comprehensive, customizable, follows Material Design, good for enterprise apps.          |
| State Management     | React Query / Zustand    | Latest    | Admin Dashboard data fetching & state mgmt   | React Query for server state, Zustand for client state; lightweight and performant.      |
| API Style            | REST                     | OpenAPI 3.0 | Communication between components, external APIs | Standard, widely understood, auto-generation of client/server code.                      |
| Database             | PostgreSQL               | 14.x+     | Scheme data, user profiles, audit logs       | Relational, robust, ACID compliance, good for structured data.                           |
| Cache                | Redis (Cloud Memorystore) | 6.x+      | Session caching, rate limiting               | In-memory data store for speed, vital for high-throughput messaging.                     |
| File Storage         | GCP Cloud Storage        | -         | Knowledge base documents, audio files        | Scalable, cost-effective object storage, integrated with GCP.                            |
| Authentication       | OAuth 2.0 / JWT          | -         | Admin Dashboard authentication, API security | Industry standard, flexible, secure for stateless APIs.                                  |
| Frontend Testing     | Jest / React Testing Library | Latest    | Unit and integration testing for Admin UI    | Comprehensive testing framework, focuses on user-centric testing.                        |
| Backend Testing      | Pytest                   | Latest    | Unit and integration testing for bot logic   | Widely adopted, powerful, and flexible testing framework for Python.                     |
| E2E Testing          | Playwright               | Latest    | Full system end-to-end testing               | Supports multiple browsers, strong for complex user flows (even simulated WhatsApp).     |
| Build Tool           | npm / Yarn (Monorepo)    | Latest    | Package management, script execution         | Standard for JavaScript/TypeScript projects, compatible with monorepos.                  |
| Bundler              | Webpack / Vite           | Latest    | Frontend asset bundling (Admin Dashboard)    | Vite for faster dev experience, Webpack for robust production builds.                    |
| IaC Tool             | Terraform                | Latest    | Infrastructure as Code                       | Cloud-agnostic, declarative, widely supported for managing GCP resources.                |
| CI/CD                | GitHub Actions           | -         | Automated build, test, deploy workflows      | Integrated with GitHub, flexible, supports complex pipelines.                            |
| Monitoring           | GCP Cloud Monitoring/Logging | -         | System health, logs, alerts                  | Native GCP services for integrated monitoring and observability.                         |
| Logging              | GCP Cloud Logging        | -         | Application and system logs                  | Centralized log management, integrated with Cloud Monitoring.                            |
| CSS Framework        | Tailwind CSS             | 3.x+      | Utility-first CSS for Admin UI               | Rapid UI development, highly customizable, optimizes CSS bundle size.                    |

## Data Models

### Scheme
**Purpose:** To store comprehensive and accurate information about various government schemes (health, financial, mobility, etc.) that the bot provides information on. This model will be the primary source for the RAG system.

**Key Attributes:**
- `id`: UUID (Primary Key) - Unique identifier for the scheme.
- `name`: String - Official name of the scheme (e.g., "Ayushman Bharat - PM-JAY").
- `short_name`: String (Optional) - Common or abbreviated name.
- `category`: Enum (Health, Financial, Pension, Insurance, Mobility) - Classification of the scheme.
- `description`: Text - A detailed, but simplified, description of the scheme's purpose and benefits.
- `eligibility_criteria`: Text - Key eligibility rules presented in a simplified format.
- `documents_required`: Text (Optional) - List of documents needed for the scheme.
- `official_link`: URL - Link to the official government website for the scheme.
- `helpline_number`: String (Optional) - Specific helpline for the scheme.
- `last_updated`: Timestamp - Date when the scheme information was last verified/updated.
- `status`: Enum (Active, Inactive, PhasedOut) - Current status of the scheme.

**TypeScript Interface**
```typescript
interface Scheme {
  id: string; // UUID
  name: string;
  shortName?: string;
  category: 'Health' | 'Financial' | 'Pension' | 'Insurance' | 'Mobility';
  description: string;
  eligibilityCriteria: string;
  documentsRequired?: string;
  officialLink: string;
  helplineNumber?: string;
  lastUpdated: string; // ISO 8601 timestamp
  status: 'Active' | 'Inactive' | 'PhasedOut';
}
```

**Relationships**
- None directly with other core models, but implicitly linked to `Conversation` via RAG queries.

### Hospital
**Purpose:** To store information about empaneled hospitals, primarily for the "Hospital Finder" functionality.

**Key Attributes:**
- `id`: UUID (Primary Key) - Unique identifier for the hospital.
- `name`: String - Official name of the hospital.
- `address`: Text - Full postal address of the hospital.
- `city`: String - City where the hospital is located.
- `state`: String - State where the hospital is located.
- `pincode`: String - Pincode of the hospital's location.
- `contact_number`: String - Primary phone number for inquiries.
- `website`: URL (Optional) - Hospital's official website.
- `is_empaneled`: Boolean - Indicates if the hospital is currently empaneled under relevant schemes.
- `empaneled_schemes`: Array of Strings (Optional) - List of scheme IDs the hospital is empaneled for (e.g., PM-JAY, CGHS).
- `last_updated`: Timestamp - Date when the hospital information was last verified/updated.

**TypeScript Interface**
```typescript
interface Hospital {
  id: string; // UUID
  name: string;
  address: string;
  city: string;
  state: string;
  pincode: string;
  contactNumber: string;
  website?: string;
  isEmpaneled: boolean;
  empaneledSchemes?: string[]; // Array of Scheme IDs
  lastUpdated: string; // ISO 8601 timestamp
}
```

**Relationships**
- Implicitly linked to `Scheme` via `empaneled_schemes`.

### User
**Purpose:** To represent individuals interacting with the bot, whether they are senior citizens or caregivers. This model will store basic profile information and preferences.

**Key Attributes:**
- `id`: UUID (Primary Key) - Unique identifier for the user.
- `whatsapp_id`: String (Unique) - WhatsApp user ID.
- `phone_number`: String (Unique) - User's phone number.
- `role`: Enum (Senior, Caregiver) - Role of the user.
- `preferred_language`: String (Default: 'en') - User's preferred language for bot interactions.
- `audio_output_enabled`: Boolean (Default: false) - Flag for audio-only output mode.
- `last_interaction_at`: Timestamp - Timestamp of the last bot interaction.
- `created_at`: Timestamp - Timestamp when the user profile was created.

**TypeScript Interface**
```typescript
interface User {
  id: string; // UUID
  whatsappId: string;
  phoneNumber: string;
  role: 'Senior' | 'Caregiver';
  preferredLanguage: string;
  audioOutputEnabled: boolean;
  lastInteractionAt: string; // ISO 8601 timestamp
  createdAt: string; // ISO 8601 timestamp
}
```

**Relationships**
- None explicitly defined within this core model for MVP. Interactions will be linked implicitly by `whatsapp_id`.

### Conversation
**Purpose:** To log individual user interactions or sessions for analytics, debugging, and potentially for resuming conversations.

**Key Attributes:**
- `id`: UUID (Primary Key) - Unique identifier for the conversation/interaction.
- `user_id`: UUID (Foreign Key) - Links to the `User` who initiated the interaction.
- `timestamp`: Timestamp - Time of the interaction.
- `user_input_type`: Enum (Text, Voice) - Whether the input was text or voice.
- `user_input_content`: Text - The raw input from the user (text or transcribed voice).
- `bot_response_type`: Enum (Text, Audio) - Whether the response was text or audio.
- `bot_response_content`: Text - The content of the bot's response.
- `scheme_queried_id`: UUID (Foreign Key, Optional) - If a scheme was queried, link to it.
- `hospital_queried_id`: UUID (Foreign Key, Optional) - If a hospital was queried, link to it.
- `feedback_score`: Integer (Optional, 1-5) - User's feedback on the interaction.

**TypeScript Interface**
```typescript
interface Conversation {
  id: string; // UUID
  userId: string; // Foreign Key to User
  timestamp: string; // ISO 8601 timestamp
  userInpuType: 'Text' | 'Voice';
  userInputContent: string;
  botResponseType: 'Text' | 'Audio';
  botResponseContent: string;
  schemeQueriedId?: string; // Foreign Key to Scheme
  hospitalQueriedId?: string; // Foreign Key to Hospital
  feedbackScore?: number; // 1-5
}
```

**Relationships**
- `user_id` to `User.id`
- `scheme_queried_id` to `Scheme.id`
- `hospital_queried_id` to `Hospital.id`

## API Specification

### REST API Specification
```yaml
openapi: 3.0.0
info:
  title: AI Arogya Sahayak Backend API
  version: 1.0.0
  description: API for AI Arogya Sahayak bot backend, including WhatsApp webhooks, scheme data, and admin functions.
servers:
  - url: https://api.arogya-sahayak.cloudrun.app/v1
    description: Production API server
```

## Components

### WhatsApp Webhook Handler
**Responsibility:** Receive and acknowledge incoming WhatsApp messages (webhooks), validate them, and publish them to an incoming message queue.

**Key Interfaces:**
- `POST /webhook`: Receives WhatsApp webhook events.

**Dependencies:** GCP Pub/Sub (Incoming Messages).

**Technology Stack:** Python (FastAPI), Cloud Run.

### Bot Core Service
**Responsibility:** Process incoming messages, orchestrate AI/RAG/STT/TTS, manage conversational state, and generate bot responses.

**Key Interfaces:**
- Consumes messages from Incoming Messages Pub/Sub.
- Publishes responses to Outgoing Messages Pub/Sub.

**Dependencies:** GCP Pub/Sub, RAG Service, STT/TTS services, Cloud SQL.

**Technology Stack:** Python (FastAPI), Cloud Run.

### RAG Service
**Responsibility:** Retrieve relevant information from the knowledge base (Cloud SQL, Cloud Storage) based on user queries and augment LLM prompts.

**Key Interfaces:**
- `POST /query`: Accepts natural language query, returns relevant scheme info.

**Dependencies:** Cloud SQL, Cloud Storage.

**Technology Stack:** Python (FastAPI), Cloud Run, LLM libraries (e.g., Langchain).

### STT/TTS Gateway
**Responsibility:** Provide a unified interface for Speech-to-Text and Text-to-Speech services, abstracting GCP-specific implementations.

**Key Interfaces:**
- `POST /stt`: Converts audio to text.
- `POST /tts`: Converts text to audio.

**Dependencies:** Google Cloud Speech-to-Text, Google Cloud Text-to-Speech.

**Technology Stack:** Python (FastAPI), Cloud Run.

### Admin Dashboard Frontend
**Responsibility:** Provide a web interface for administrators to manage scheme data, hospitals, and monitor bot activity.

**Key Interfaces:**
- `GET /`: Admin UI.
- `GET /schemes`, `POST /schemes`, etc. (via Admin API).

**Dependencies:** Admin API.

**Technology Stack:** TypeScript (React), deployed on Cloud Run or Cloud Storage (static).

### Admin API
**Responsibility:** Provide a secure API for the Admin Dashboard to perform CRUD operations on scheme data, hospitals, and users.

**Key Interfaces:**
- `GET /admin/schemes`, `POST /admin/schemes`, etc.

**Dependencies:** Cloud SQL.

**Technology Stack:** Python (FastAPI), Cloud Run.

## External APIs

### Meta WhatsApp Business API
- **Purpose:** To send and receive messages with WhatsApp users.
- **Documentation:** https://developers.facebook.com/docs/whatsapp/api/
- **Base URL(s):** https://graph.facebook.com/v18.0/ (or similar version)
- **Authentication:** Access Tokens (Permanent/Temporary).
- **Rate Limits:** Standard WhatsApp rate limits apply (e.g., 50 messages/second for outbound, contact-based limits).

**Key Endpoints Used:**
- `POST /{{Phone-Number-ID}}/messages` - Send messages (text, audio, quick replies, templates).
- `POST /{{Phone-Number-ID}}/media` - Upload media.

**Integration Notes:** Requires robust webhook handling for incoming messages and careful management of message templates for structured communication.

## Core Workflows

```mermaid
sequenceDiagram
    participant User
    participant WhatsAppAPI as Meta WhatsApp Business API
    participant API_Gateway as GCP API Gateway
    participant PubSub_In as Pub/Sub (Incoming)
    participant BotCore as Bot Core Service
    participant RAG as RAG Service
    participant STT as Google STT
    participant TTS as Google TTS
    participant CloudSQL as Cloud SQL (DB)
    participant CloudStorage as Cloud Storage (KB)
    participant PubSub_Out as Pub/Sub (Outgoing)

    activate User
    User->>WhatsAppAPI: "Hi" (Text/Voice)
    activate WhatsAppAPI
    WhatsAppAPI->>API_Gateway: Webhook Event
    activate API_Gateway
    API_Gateway->>PubSub_In: Publish message event
    deactivate API_Gateway

    activate BotCore
    PubSub_In->>BotCore: Consume message event
    alt If Voice Input
        BotCore->>STT: Send audio for transcription
        activate STT
        STT-->>BotCore: Transcribed text
        deactivate STT
    end
    BotCore->>CloudSQL: Retrieve user context/preferences
    BotCore->>RAG: Query for scheme information (if applicable)
    activate RAG
    RAG->>CloudSQL: Fetch scheme metadata
    RAG->>CloudStorage: Retrieve relevant documents
    RAG-->>BotCore: Augmented LLM prompt/info
    deactivate RAG

    BotCore->>CloudSQL: Log interaction
    BotCore->>CloudSQL: Retrieve bot response/templates

    alt If Audio Output Enabled
        BotCore->>TTS: Send response text for synthesis
        activate TTS
        TTS-->>BotCore: Synthesized audio (MP3)
        deactivate TTS
        BotCore->>PubSub_Out: Publish audio message event
    else If Text Output
        BotCore->>PubSub_Out: Publish text message event
    end
    deactivate BotCore

    activate WhatsAppAPI
    PubSub_Out->>WhatsAppAPI: Consume message event & Send WhatsApp Message
    WhatsAppAPI-->>User: Bot Response (Text/Audio)
    deactivate WhatsAppAPI
    deactivate User
```

## Database Schema

### Schema Design (PostgreSQL)
```sql
-- Users Table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    whatsapp_id VARCHAR(255) UNIQUE NOT NULL,
    phone_number VARCHAR(20) UNIQUE NOT NULL,
    role VARCHAR(50) NOT NULL, -- 'Senior', 'Caregiver'
    preferred_language VARCHAR(10) DEFAULT 'en',
    audio_output_enabled BOOLEAN DEFAULT FALSE,
    last_interaction_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Schemes Table
CREATE TABLE schemes (
    id UUID PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    short_name VARCHAR(100),
    category VARCHAR(50) NOT NULL, -- 'Health', 'Financial', 'Pension', 'Insurance', 'Mobility'
    description TEXT NOT NULL,
    eligibility_criteria TEXT NOT NULL,
    documents_required TEXT,
    official_link TEXT,
    helpline_number VARCHAR(20),
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) DEFAULT 'Active' -- 'Active', 'Inactive', 'PhasedOut'
);

-- Hospitals Table
CREATE TABLE hospitals (
    id UUID PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    address TEXT NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    pincode VARCHAR(10) NOT NULL,
    contact_number VARCHAR(20) NOT NULL,
    website TEXT,
    is_empaneled BOOLEAN DEFAULT TRUE,
    empaneled_schemes TEXT[], -- Array of scheme IDs (UUIDs)
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Conversations Table
CREATE TABLE conversations (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(id),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    user_input_type VARCHAR(50) NOT NULL, -- 'Text', 'Voice'
    user_input_content TEXT NOT NULL,
    bot_response_type VARCHAR(50) NOT NULL, -- 'Text', 'Audio'
    bot_response_content TEXT NOT NULL,
    scheme_queried_id UUID REFERENCES schemes(id),
    hospital_queried_id UUID REFERENCES hospitals(id),
    feedback_score INTEGER CHECK (feedback_score >= 1 AND feedback_score <= 5)
);

-- Indexes for performance
CREATE INDEX idx_users_whatsapp_id ON users(whatsapp_id);
CREATE INDEX idx_users_phone_number ON users(phone_number);
CREATE INDEX idx_hospitals_pincode ON hospitals(pincode);
CREATE INDEX idx_hospitals_city ON hospitals(city);
CREATE INDEX idx_conversations_user_id ON conversations(user_id);
CREATE INDEX idx_conversations_timestamp ON conversations(timestamp DESC);
```

## Frontend Architecture

### Component Architecture

#### Component Organization
```
apps/admin-dashboard/
├── src/
│   ├── api/          # API client services (React Query)
│   ├── components/   # Reusable UI components (MUI, Tailwind)
│   ├── features/     # Feature-specific modules (e.g., Scheme Management, Hospital Management)
│   │   ├── schemes/
│   │   ├── hospitals/
│   │   └── dashboard/
│   ├── hooks/        # Custom React hooks (e.g., useAuth, useForm)
│   ├── layouts/      # Page layouts (e.g., DashboardLayout)
│   ├── pages/        # Route-connected components
│   ├── store/        # Zustand global state (e.g., auth status, user preferences)
│   ├── types/        # Shared TypeScript interfaces (from packages/shared)
│   ├── utils/        # Frontend utility functions
│   └── App.tsx
```

#### Component Template
```typescript
// src/components/ExampleComponent.tsx
import React from 'react';
import { Box, Typography } from '@mui/material';

interface ExampleComponentProps {
  title: string;
  description: string;
}

const ExampleComponent: React.FC<ExampleComponentProps> = ({ title, description }) => {
  return (
    <Box sx={{ p: 2, border: '1px solid grey' }}>
      <Typography variant="h6">{title}</Typography>
      <Typography variant="body2">{description}</Typography>
    </Box>
  );
};

export default ExampleComponent;
```

### State Management Architecture

#### State Structure
```typescript
interface RootState {
  auth: {
    isAuthenticated: boolean;
    user: User | null; // From packages/shared
    token: string | null;
  };
  ui: {
    isLoading: boolean;
    notifications: Notification[];
  };
  // Feature-specific states managed by React Query
}
```

#### State Management Patterns
-   **React Query for Server State:** Manages data fetching, caching, and synchronization with the backend API. Reduces boilerplate and improves performance.
-   **Zustand for Client State:** Lightweight global state manager for UI-specific state (e.g., authentication status, theme preferences) that doesn't need persistence or complex logic.
-   **Component Local State:** For simple UI states (e.g., form input values, modal visibility).

### Routing Architecture

#### Route Organization
```
src/
├── pages/
│   ├── auth/
│   │   └── login.tsx
│   ├── dashboard/
│   │   └── index.tsx
│   ├── schemes/
│   │   ├── index.tsx
│   │   ├── [id].tsx # Dynamic route for scheme details
│   │   └── create.tsx
│   ├── hospitals/
│   │   └── index.tsx
│   └── 404.tsx
├── routes/
│   └── index.tsx # Centralized route definitions
```

#### Protected Route Pattern
```typescript
// src/routes/ProtectedRoute.tsx
import React from 'react';
import { Navigate, Outlet } from 'react-router-dom';
import { useAuthStore } from '../store/auth';

const ProtectedRoute: React.FC = () => {
  const { isAuthenticated } = useAuthStore();
  return isAuthenticated ? <Outlet /> : <Navigate to="/auth/login" replace />;
};

export default ProtectedRoute;
```

### Frontend Services Layer

#### API Client Setup
```typescript
// src/api/client.ts
import axios from 'axios';

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('authToken'); // Example: get token from local storage
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default apiClient;
```

#### Service Example
```typescript
// src/api/schemeService.ts
import apiClient from './client';
import { Scheme } from '../types'; // From packages/shared

export const schemeService = {
  getAllSchemes: async (): Promise<Scheme[]> => {
    const response = await apiClient.get('/admin/schemes');
    return response.data;
  },
  getSchemeById: async (id: string): Promise<Scheme> => {
    const response = await apiClient.get(`/admin/schemes/${id}`);
    return response.data;
  },
  createScheme: async (scheme: Omit<Scheme, 'id'>): Promise<Scheme> => {
    const response = await apiClient.post('/admin/schemes', scheme);
    return response.data;
  },
  updateScheme: async (id: string, scheme: Partial<Scheme>): Promise<Scheme> => {
    const response = await apiClient.put(`/admin/schemes/${id}`, scheme);
    return response.data;
  },
  deleteScheme: async (id: string): Promise<void> => {
    await apiClient.delete(`/admin/schemes/${id}`);
  },
};
```

## Backend Architecture

### Service Architecture

#### Serverless Architecture
The backend will primarily leverage **GCP Cloud Run** for serverless container deployment. Each component identified (WhatsApp Webhook Handler, Bot Core Service, RAG Service, STT/TTS Gateway, Admin API) will be deployed as an independent Cloud Run service.

#### Function Organization
```
apps/whatsapp-bot/
├── src/
│   ├── api/            # FastAPI routes for webhooks and admin
│   ├── core/           # Core bot logic, conversation management
│   ├── services/       # Integrations (WhatsApp, STT, TTS, RAG)
│   ├── models/         # Pydantic models for data validation (from packages/shared)
│   ├── database/       # SQLAlchemy ORM models, database session management
│   ├── schemas/        # FastAPI response schemas
│   ├── config/         # Environment configuration
│   ├── tests/
│   └── main.py         # FastAPI application entry point
```

#### Function Template (Cloud Run Service)
```python
# apps/whatsapp-bot/src/main.py (example for a FastAPI service)
from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(title="AI Arogya Sahayak Bot Core")

# Example for shared types (if using Pydantic for API consistency)
# from packages.shared.models import IncomingWhatsAppMessage

@app.post("/whatsapp/webhook")
async def handle_whatsapp_webhook(request: Request):
    # Validate request signature
    # Extract message from webhook payload
    # Publish to Pub/Sub (Incoming Messages)
    return {"status": "received", "message": "Webhook processed"}

@app.post("/process-message")
async def process_message(payload: Dict[str, Any]):
    # Consume from Pub/Sub, process message
    # Orchestrate RAG, STT/TTS
    # Generate response
    return {"status": "processed", "response": "Bot response generated"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
```

### Database Architecture

#### Schema Design
(Refer to the PostgreSQL DDL provided in the "Database Schema" section above)

#### Data Access Layer
```python
# apps/whatsapp-bot/src/database/repository.py
from sqlalchemy.orm import Session
from .models import Scheme, Hospital, User, Conversation

class SchemeRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_scheme_by_id(self, scheme_id: str) -> Scheme:
        return self.db.query(Scheme).filter(Scheme.id == scheme_id).first()

    def create_scheme(self, scheme_data: dict) -> Scheme:
        db_scheme = Scheme(**scheme_data)
        self.db.add(db_scheme)
        self.db.commit()
        self.db.refresh(db_scheme)
        return db_scheme

# Similar repositories for Hospital, User, Conversation
```

### Authentication and Authorization

#### Auth Flow
```mermaid
sequenceDiagram
    participant AdminUser
    participant AdminFE as Admin Dashboard Frontend
    participant AdminAPI as Admin API Service
    participant AuthProvider as Google Identity Platform
    participant CloudSQL as Cloud SQL (DB)

    AdminUser->>AdminFE: Access Admin Dashboard
    AdminFE->>AuthProvider: Initiate Google Sign-in
    AuthProvider->>AdminUser: Prompt for Google Credentials
    AdminUser->>AuthProvider: Provide Credentials
    AuthProvider-->>AdminFE: Return ID Token (JWT)
    AdminFE->>AdminAPI: Authenticate (send JWT in Authorization header)
    activate AdminAPI
    AdminAPI->>AuthProvider: Validate JWT
    AuthProvider-->>AdminAPI: Token Valid
    AdminAPI->>CloudSQL: Check user roles/permissions
    CloudSQL-->>AdminAPI: User Authorized
    AdminAPI-->>AdminFE: Access Granted / User Profile
    deactivate AdminAPI
    AdminFE->>AdminUser: Dashboard Access
```

#### Middleware/Guards
```python
# apps/whatsapp-bot/src/api/dependencies.py (for FastAPI)
from fastapi import Header, HTTPException, Depends
from jose import jwt, JWTError

ALGORITHM = "HS256"
SECRET_KEY = "your-secret-key" # Must be loaded from env var

async def get_current_user(x_token: str = Header(...)):
    try:
        payload = jwt.decode(x_token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        # In a real app, fetch user from DB to verify existence and roles
        return {"user_id": user_id}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

# Usage: @app.get("/admin/schemes", dependencies=[Depends(get_current_user)])
```

## Unified Project Structure

```plaintext
arogya-sahayak/
├── .github/                    # CI/CD workflows (GitHub Actions)
│   └── workflows/
│       ├── ci.yaml             # Continuous Integration (tests, lint)
│       └── deploy.yaml         # Continuous Deployment (GCP Cloud Run)
├── apps/                       # Application packages (independent deployable units)
│   ├── admin-dashboard/        # Frontend Admin application (React, TypeScript)
│   │   ├── public/             # Static assets
│   │   ├── src/
│   │   │   ├── api/            # API client services
│   │   │   ├── components/     # UI components
│   │   │   ├── features/       # Feature-specific modules
│   │   │   ├── hooks/          # Custom React hooks
│   │   │   ├── layouts/        # Page layouts
│   │   │   ├── pages/          # Route-connected components
│   │   │   ├── store/          # Zustand global state
│   │   │   └── utils/          # Frontend utilities
│   │   ├── tests/              # Frontend tests (Jest, React Testing Library)
│   │   ├── package.json
│   │   └── tsconfig.json
│   └── whatsapp-bot/           # Backend application (Python, FastAPI)
│       ├── src/
│       │   ├── api/            # FastAPI routes (webhooks, admin)
│   │   │   ├── core/           # Core bot logic, conversation management
│   │   │   ├── services/       # Integrations (WhatsApp, STT, TTS, RAG)
│   │   │   ├── models/         # Pydantic models
│   │   │   ├── database/       # SQLAlchemy ORM models, session
│   │   │   ├── schemas/        # FastAPI response schemas
│   │   │   ├── config/         # Environment configuration
│   │   │   └── main.py         # FastAPI application entry point
│       ├── tests/              # Backend tests (Pytest)
│       ├── poetry.lock         # Python dependency lock file
│       ├── pyproject.toml      # Poetry project config
│       └── Dockerfile          # Dockerfile for Cloud Run
├── packages/                   # Shared packages (code shared across apps)
│   ├── shared/                 # Shared TypeScript/Python types, interfaces, constants
│   │   ├── src/
│   │   │   ├── types/          # TypeScript interfaces (e.g., Scheme, Hospital, User, Conversation)
│   │   │   ├── constants/
│   │   │   └── python_models/  # Pydantic models for Python (sync with TS types)
│   │   ├── package.json        # For TS
│   │   └── pyproject.toml      # For Python (Poetry)
│   └── ui/                     # Potentially shared UI components/design system (if more FEs)
├── infrastructure/             # IaC definitions (Terraform for GCP)
│   └── gcp/
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
├── scripts/                    # Build/deploy/utility scripts
├── docs/                       # Documentation
│   ├── prd.md
│   ├── brief.md
│   ├── brainstorming-session-results.md
│   └── architecture.md
├── .env.example                # Environment variables template
├── package.json                # Root package.json for monorepo (if using npm/yarn workspaces)
├── tsconfig.json               # Root TypeScript config
└── README.md
```

## Development Workflow

### Local Development Setup

#### Prerequisites
```bash
# General
sudo apt update && sudo apt install -y build-essential # For Linux
# For macOS, install XCode Command Line Tools: xcode-select --install

# Git
git --version # Ensure Git is installed

# Python
python3 --version # Ensure Python 3.10+ is installed
curl -sSL https://install.python-poetry.org | python3 - # Install Poetry for Python package management

# Node.js
node --version # Ensure Node.js 18+ is installed
npm --version # Ensure npm is installed (comes with Node.js)
# Optional: yarn --version # If using Yarn workspaces

# Docker (for local Cloud Run emulation or container build)
docker --version # Ensure Docker is installed and running
```

#### Initial Setup
```bash
# Clone the repository
git clone <repository-url>
cd arogya-sahayak/

# Setup Python backend (whatsapp-bot)
cd apps/whatsapp-bot/
poetry install # Installs dependencies
poetry shell # Activates virtual environment
cd ../../ # Back to root

# Setup Admin Dashboard frontend
cd apps/admin-dashboard/
npm install # Installs Node.js dependencies
cd ../../ # Back to root

# Setup Shared package (if applicable)
cd packages/shared/
npm install # For TS types
poetry install # For Python models
cd ../../ # Back to root

# Install Terraform (if not already installed)
# E.g., for macOS: brew install terraform
```

#### Development Commands
```bash
# Start all services (conceptual - might use Docker Compose or local scripts)
# Assuming a script 'start-dev.sh' handles this
./scripts/start-dev.sh

# Start frontend (Admin Dashboard) only
cd apps/admin-dashboard/
npm run dev

# Start backend (whatsapp-bot) only
cd apps/whatsapp-bot/
poetry shell
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
# From root (assuming monorepo config for running all tests)
npm test # For Node.js/TS tests (Admin FE, shared types)
cd apps/whatsapp-bot/ && poetry run pytest # For Python backend tests
cd ../../
```

### Environment Configuration

#### Required Environment Variables
```bash
# Frontend (.env.local in apps/admin-dashboard)
VITE_API_BASE_URL="http://localhost:8000/v1" # Local backend API URL
VITE_GOOGLE_AUTH_CLIENT_ID="<your-google-client-id>"

# Backend (.env in apps/whatsapp-bot)
DATABASE_URL="postgresql://user:password@localhost:5432/arogya_sahayak"
WHATSAPP_API_TOKEN="<your-whatsapp-api-token>"
WHATSAPP_PHONE_NUMBER_ID="<your-phone-number-id>"
GCP_PROJECT_ID="<your-gcp-project-id>"
GCP_PUBSUB_IN_TOPIC="incoming-whatsapp-messages"
GCP_PUBSUB_OUT_TOPIC="outgoing-whatsapp-messages"
GCP_STT_API_KEY="<your-stt-api-key>" # Or use service account auth
GCP_TTS_API_KEY="<your-tts-api-key>" # Or use service account auth
JWT_SECRET_KEY="<your-jwt-secret-key>" # For Admin API auth
```

## Deployment Architecture

### Deployment Strategy

**Frontend Deployment:**
-   **Platform:** GCP Cloud Run (for containerized Admin Dashboard) or Cloud Storage + CDN (for static site if no server-side rendering). Let's assume Cloud Run for easier integration with Backend API and potentially server-side rendering in the future.
-   **Build Command:** `npm run build` (in `apps/admin-dashboard/`)
-   **Output Directory:** `dist/`
-   **CDN/Edge:** GCP Cloud CDN for global caching and performance.

**Backend Deployment:**
-   **Platform:** GCP Cloud Run (for all microservices: whatsapp-bot, RAG, STT/TTS Gateway, Admin API).
-   **Build Command:** `docker build -t gcr.io/<PROJECT-ID>/whatsapp-bot:latest .` (within `apps/whatsapp-bot/`)
-   **Deployment Method:** `gcloud run deploy whatsapp-bot --image gcr.io/<PROJECT-ID>/whatsapp-bot:latest --platform managed --region <REGION> --allow-unauthenticated` (and similar for other services)

### CI/CD Pipeline
```yaml
# .github/workflows/deploy.yaml (Example for GitHub Actions)
name: Deploy to GCP Cloud Run

on:
  push:
    branches:
      - main

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    env:
      GCP_PROJECT_ID: ${{ secrets.GCP_PROJECT_ID }}
      GCP_REGION: asia-south1 # Example region

    steps:
      - name: Checkout Repository
        uses: actions/checkout@v3

      - name: Authenticate to GCP
        uses: google-github-actions/auth@v1
        with:
          credentials_json: ${{ secrets.GCP_SA_KEY }}

      - name: Set up Docker
        uses: docker/setup-buildx-action@v2

      - name: Build & Push Admin Dashboard Image
        run: |
          gcloud auth configure-docker
          docker build ./apps/admin-dashboard -t gcr.io/${{ env.GCP_PROJECT_ID }}/admin-dashboard:$GITHUB_SHA
          docker push gcr.io/${{ env.GCP_PROJECT_ID }}/admin-dashboard:$GITHUB_SHA

      - name: Deploy Admin Dashboard to Cloud Run
        uses: google-github-actions/deploy-cloudrun@v1
        with:
          service: admin-dashboard
          image: gcr.io/${{ env.GCP_PROJECT_ID }}/admin-dashboard:$GITHUB_SHA
          region: ${{ env.GCP_REGION }}
          env_vars: |
            API_BASE_URL=/api # Or the actual backend URL

      - name: Build & Push WhatsApp Bot Image
        run: |
          gcloud auth configure-docker
          docker build ./apps/whatsapp-bot -t gcr.io/${{ env.GCP_PROJECT_ID }}/whatsapp-bot:$GITHUB_SHA
          docker push gcr.io/${{ env.GCP_PROJECT_ID }}/whatsapp-bot:$GITHUB_SHA

      - name: Deploy WhatsApp Bot to Cloud Run
        uses: google-github-actions/deploy-cloudrun@v1
        with:
          service: whatsapp-bot
          image: gcr.io/${{ env.GCP_PROJECT_ID }}/whatsapp-bot:$GITHUB_SHA
          region: ${{ env.GCP_REGION }}
          # Env vars for whatsapp-bot need to be securely configured in Cloud Run service
          # e.g., via gcloud run services update --set-env-vars ...
```

### Environments
| Environment | Frontend URL (Admin) | Backend URL (Bot/Admin API) | Purpose           |
| :---------- | :------------------- | :-------------------------- | :---------------- |
| Development | `localhost:5173`     | `localhost:8000`            | Local development |
| Staging     | `stg.arogya.app`     | `stg-api.arogya.app`        | Pre-production testing |
| Production  | `admin.arogya.app`   | `api.arogya.app`            | Live environment  |

## Security and Performance

### Security Requirements

**Frontend Security (Admin Dashboard):**
-   **CSP Headers:** Strict Content Security Policy to prevent XSS attacks and control resource loading.
-   **XSS Prevention:** React's automatic escaping, sanitization of user-generated content, use of secure coding practices.
-   **Secure Storage:** JWT tokens for authentication stored in HTTP-only cookies or memory (short-lived) to mitigate XSS. Sensitive user data not stored client-side.

**Backend Security (All Services):**
-   **Input Validation:** Strict Pydantic model validation for all incoming API requests and webhook payloads.
-   **Rate Limiting:** Implement rate limiting (e.g., via FastAPI middleware or API Gateway) on all public-facing endpoints (e.g., WhatsApp webhook) to prevent abuse and DDoS.
-   **CORS Policy:** Strict CORS configuration allowing only trusted origins for the Admin API.
-   **API Key/Token Security:** All sensitive API keys and tokens (WhatsApp, STT/TTS) stored securely as environment variables, secrets in GCP Secret Manager, and accessed via IAM roles for Cloud Run.
-   **Least Privilege:** IAM roles for Cloud Run services configured with minimum necessary permissions.

**Authentication Security:**
-   **Token Storage:** JWT tokens (from Google Identity Platform) for Admin Dashboard authenticated sessions. Tokens validated on each request.
-   **Session Management:** Stateless JWTs for API authentication. Sessions handled by Google Identity Platform.
-   **Password Policy:** Delegated to Google Identity Platform for admin users.

### Performance Optimization

**Frontend Performance (Admin Dashboard):**
-   **Bundle Size Target:** Aim for <500KB gzipped for initial load.
-   **Loading Strategy:** Lazy loading of routes and components. Critical CSS.
-   **Caching Strategy:** Browser caching for static assets, React Query caching for server state.

**Backend Performance (All Services):**
-   **Response Time Target:** NFR of <3 seconds for bot responses to WhatsApp. Acknowledge webhooks immediately (<200ms).
-   **Database Optimization:** Indexing on frequently queried columns, efficient query design. Connection pooling.
-   **Caching Strategy:** Redis (Cloud Memorystore) for frequently accessed RAG results, user session data, and rate limit counters.
-   **Asynchronous Processing:** Extensive use of `async`/`await` in Python (FastAPI) and Pub/Sub for background tasks.
-   **Scalability:** Cloud Run's auto-scaling capabilities based on request load.

## Testing Strategy

### Testing Pyramid
```plaintext
E2E Tests (Playwright)
/        \
Integration Tests (Pytest, React Testing Library)
/            \
Frontend Unit (Jest)  Backend Unit (Pytest)
```

### Test Organization

#### Frontend Tests (Admin Dashboard):
```
apps/admin-dashboard/
├── src/
│   ├── components/
│   │   ├── Button/
│   │   │   └── Button.test.tsx
│   ├── features/
│   │   ├── schemes/
│   │   │   └── SchemeList.test.tsx
│   ├── hooks/
│   │   └── useAuth.test.ts
│   └── utils/
│       └── helpers.test.ts
```

#### Backend Tests (WhatsApp Bot & Admin API):
```
apps/whatsapp-bot/
├── tests/
│   ├── unit/         # Unit tests for individual functions/classes
│   │   ├── core/
│   │   │   └── test_conversation_manager.py
│   │   ├── services/
│   │   │   └── test_whatsapp_service.py
│   ├── integration/  # Integration tests for service interactions, API endpoints
│   │   ├── api/
│   │   │   └── test_whatsapp_webhook.py
│   │   └── database/
│   │       └── test_scheme_repository.py
```

#### E2E Tests:
```
e2e/
├── specs/
│   ├── whatsapp-bot.spec.ts # Simulates WhatsApp user interaction (e.g., via API calls to bot)
│   └── admin-dashboard.spec.ts # End-to-end flows for admin UI
├── playwright.config.ts
```

### Test Examples

#### Frontend Component Test (React Testing Library)
```typescript
// apps/admin-dashboard/src/components/Button/Button.test.tsx
import React from 'react';
import { render, screen } from '@testing-library/react';
import Button from './Button';

describe('Button', () => {
  it('renders with children', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByText(/click me/i)).toBeInTheDocument();
  });

  it('calls onClick when clicked', () => {
    const handleClick = jest.fn();
    render(<Button onClick={handleClick}>Test</Button>);
    screen.getByText(/test/i).click();
    expect(handleClick).toHaveBeenCalledTimes(1);
  });
});
```

#### Backend API Test (Pytest with FastAPI TestClient)
```python
# apps/whatsapp-bot/tests/integration/api/test_whatsapp_webhook.py
from fastapi.testclient import TestClient
from apps.whatsapp_bot.src.main import app # Adjust import path

client = TestClient(app)

def test_whatsapp_webhook_validation_success():
    response = client.get(
        "/whatsapp/webhook",
        params={
            "hub.mode": "subscribe",
            "hub.challenge": "1234567890",
            "hub.verify_token": "YOUR_VERIFY_TOKEN" # Replace with actual token
        }
    )
    assert response.status_code == 200
    assert response.text == "1234567890"

def test_whatsapp_webhook_message_handling():
    # Mock Pub/Sub publish
    # Send a POST request with a sample WhatsApp message payload
    # Assert that Pub/Sub publish was called
    pass
```

#### E2E Test (Playwright)
```typescript
// e2e/specs/whatsapp-bot.spec.ts
import { test, expect } from '@playwright/test';

test('bot responds to "Hi" with welcome message', async ({ request }) => {
  // Simulate WhatsApp inbound message via API call to our webhook
  const webhookResponse = await request.post('http://localhost:8000/whatsapp/webhook', {
    data: {
      object: 'whatsapp_business_account',
      entry: [{
        changes: [{
          value: {
            messaging_product: 'whatsapp',
            metadata: { phone_number_id: '12345' },
            messages: [{
              from: '919876543210',
              id: 'wamid.XXX',
              text: { body: 'Hi' },
              type: 'text',
              timestamp: `${Math.floor(Date.now() / 1000)}`,
            }],
          },
          field: 'messages',
        }],
      }],
    },
  });
  expect(webhookResponse.ok()).toBeTruthy();

  // In a real E2E test, we'd need to poll for the *outgoing* message
  // For now, we assume the webhook processing triggers the response.
  // Advanced: Use a test double for the WhatsApp API to capture outgoing messages.
});
```

## Coding Standards

### Critical Fullstack Rules
-   **Type Sharing:** Always define shared types (interfaces/Pydantic models) in `packages/shared` and import from there. This ensures consistency between frontend and backend.
-   **API Calls (Frontend):** Never make direct `fetch` or `axios` calls from components. Always use the dedicated API client (`apiClient`) and corresponding service files (e.g., `schemeService.ts`).
-   **API Calls (Backend):** All external API integrations (WhatsApp, STT, TTS) must be encapsulated within dedicated service classes/functions in `apps/whatsapp-bot/src/services/`. 
-   **Environment Variables:** Access only through configuration objects (`config.ts`/`config.py`), never `process.env` or `os.environ` directly in application logic. This enhances testability and security.
-   **Error Handling:** All API routes (FastAPI) and frontend API calls must implement standard error handling as defined in the "Error Handling Strategy" section. Consistent error response formats are mandatory.
-   **Database Access:** All database interactions must go through the repository layer (`apps/whatsapp-bot/src/database/repository.py`). Direct SQLAlchemy/ORM usage in routes or core logic is forbidden.
-   **State Updates (Frontend):** Never mutate React state directly. Use `useState` setters, `Zustand` actions, or `React Query` invalidations.
-   **Commit Messages:** Follow Conventional Commits specification.

### Naming Conventions
| Element          | Frontend (React/TS)     | Backend (Python/FastAPI) | Example                                    |
| :--------------- | :---------------------- | :----------------------- | :----------------------------------------- |
| Components       | `PascalCase`            | -                        | `UserProfile.tsx`                          |
| Hooks            | `useCamelCase`          | -                        | `useAuth.ts`                               |
| API Routes       | -                       | `snake_case` (FastAPI)   | `/api/users` (URL), `get_users` (function) |
| Database Tables  | -                       | `snake_case`             | `user_profiles`                            |
| Database Columns | `camelCase` (in TS/JSON) | `snake_case` (in Python/DB) | `firstName` (TS), `first_name` (Python/DB) |
| Functions        | `camelCase`             | `snake_case`             | `calculateTotal()` (TS), `calculate_total()` (Python) |
| Variables        | `camelCase`             | `snake_case`             | `userName` (TS), `user_name` (Python)      |
| Interfaces/Types | `PascalCase`            | `PascalCase` (Pydantic)  | `Scheme`, `Hospital`                       |

## Error Handling Strategy

### Error Flow
```mermaid
sequenceDiagram
    participant User
    participant AdminFE as Admin Dashboard Frontend
    participant AdminAPI as Admin API Service
    participant BotCore as Bot Core Service
    participant ExternalAPI as External APIs (WhatsApp, STT, TTS, RAG)

    AdminFE->>AdminAPI: Request
    activate AdminAPI
    alt API Error in AdminAPI
        AdminAPI-->>AdminFE: Standard Error Response (4xx/5xx)
        AdminFE->>User: Display error notification
    end
    deactivate AdminAPI

    User->>BotCore: Interaction (via WhatsApp Webhook)
    activate BotCore
    alt Error in BotCore or External API
        BotCore->>ExternalAPI: Call External Service (e.g., STT failure)
        activate ExternalAPI
        ExternalAPI-->>BotCore: Error Response
        deactivate ExternalAPI
        BotCore->>BotCore: Log error with context
        BotCore->>User: User-friendly error message (e.g., "Sorry, I couldn't understand that. Please try again or type 'MENU'.")
    end
    deactivate BotCore
```

### Error Response Format
```typescript
interface ApiError {
  error: {
    code: string;           // Internal error code (e.g., "VALIDATION_ERROR", "DB_ERROR")
    message: string;        // User-friendly message
    details?: Record<string, any>; // Optional: detailed error info (e.g., validation failures)
    timestamp: string;      // ISO 8601 timestamp of the error
    requestId: string;      // Unique ID for correlation across logs
  };
}
```

### Frontend Error Handling (Admin Dashboard)
```typescript
// apps/admin-dashboard/src/utils/errorHandler.ts
import { AxiosError } from 'axios';
import { toast } from 'react-toastify'; // Example notification library

export const handleApiError = (error: AxiosError<ApiError>) => {
  if (error.response) {
    const { message, code, details } = error.response.data.error;
    console.error(`API Error [${code}]: ${message}`, details);
    toast.error(message || 'An unexpected error occurred.');
  } else if (error.request) {
    console.error('Network Error: No response received', error.request);
    toast.error('Network error. Please check your internet connection.');
  } else {
    console.error('Client Error:', error.message);
    toast.error('An unexpected client error occurred.');
  }
};

// Usage in React Query mutations/queries:
// useMutation(..., { onError: handleApiError });
```

### Backend Error Handling (FastAPI)
```python
# apps/whatsapp-bot/src/api/exception_handlers.py
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from uuid import uuid4
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class CustomException(HTTPException):
    def __init__(self, status_code: int, code: str, message: str, details: dict = None):
        super().__init__(status_code=status_code, detail={"code": code, "message": message, "details": details})

async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    request_id = str(uuid4())
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail} | Request ID: {request_id}", exc_info=True)

    if isinstance(exc.detail, dict) and "code" in exc.detail:
        # CustomException or similar structured error
        error_detail = exc.detail
    else:
        # Standard HTTPException
        error_detail = {
            "code": "GENERIC_HTTP_ERROR",
            "message": exc.detail,
        }

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": error_detail.get("code", "UNKNOWN_ERROR"),
                "message": error_detail.get("message", "An unexpected error occurred."),
                "details": error_detail.get("details") ,
                "timestamp": datetime.now().isoformat(),
                "requestId": request_id,
            }
        },
    )

def register_exception_handlers(app: FastAPI):
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    # Add other custom exception handlers as needed
```

## Monitoring and Observability

### Monitoring Stack
-   **Frontend Monitoring:** Google Analytics (for usage patterns on Admin Dashboard), Sentry (for error tracking), Lighthouse CI (for performance).
-   **Backend Monitoring:** GCP Cloud Monitoring (metrics, dashboards, alerts), Prometheus/Grafana (if more granular custom metrics needed on Cloud Run).
-   **Error Tracking:** GCP Error Reporting (integrated with Cloud Logging), Sentry (for both frontend and backend).
-   **Performance Monitoring:** GCP Cloud Trace (for distributed tracing across microservices), Cloud Monitoring (latency, resource utilization).

### Key Metrics

**Frontend Metrics (Admin Dashboard):**
-   Core Web Vitals (LCP, FID, CLS)
-   JavaScript errors (rate, unique errors)
-   API response times (from client perspective)
-   User interactions (e.g., form submissions, page views)

**Backend Metrics (All Services):**
-   Request rate (RPS) per service
-   Error rate (HTTP 5xx, application errors) per service
-   Response time (latency) per service
-   Database query performance (latency, throughput)
-   STT/TTS API usage and latency
-   Pub/Sub message backlog/latency

## Checklist Results Report

## Conclusion
This Fullstack Architecture Document provides a comprehensive technical blueprint for the AI Arogya Sahayak. It leverages GCP's robust suite of services, a Python-first backend for AI/ML capabilities, and a React-based admin dashboard. The design prioritizes scalability, security, and the unique accessibility requirements of our target senior citizen users. It is designed to be a living document, evolving as the project progresses and new insights are gained.