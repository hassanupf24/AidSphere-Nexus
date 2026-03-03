# AidSphere Nexus

AidSphere Nexus is a supervised AI infrastructure designed for responsible humanitarian operations and NGO management. It prioritizes human-in-the-loop (HITL) validation, data integrity, and ethical AI deployment.

## 🚀 Key Features

- **Human-Supervised Intelligence**: All AI outputs require human validation before being considered actionable.
- **Bilingual Support**: Built-in support for English and Arabic (RTL).
- **Multi-Tenant Data Isolation**: Secure project management for multiple NGO branches or organizations.
- **Field Integrity Engine**: Designed for offline-first field data uploads with anomaly detection.
- **Explainable Agents**: AI agents provide structured insights with confidence levels and methodology transparency.

## 🛠️ Architecture

- **Backend**: FastAPI with PostgreSQL (Async) and Redis.
- **AI Agents**: Modular agent system for risk detection, data quality, and impact modeling.
- **Security**: RBAC (Role-Based Access Control) with field-level encryption.

## 📦 Project Structure

```text
/backend
    /app
        /agents     # Specialized AI agents (Risk, Quality, Vulnerability)
        /core       # Security, Audit, and RBAC logic
        /models     # Database models (NGO, Project, Beneficiary)
        /schemas    # Pydantic validation schemas
        /config.py  # System settings
```

## 🚦 Getting Started

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/hassanupf24/AidSphere-Nexus.git
    cd AidSphere-Nexus
    ```

2.  **Environment Setup**:
    Create a `.env` file in the `backend` directory based on the configuration settings.

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Server**:
    ```bash
    uvicorn backend.app.main:app --reload
    ```

## 🛡️ Responsible AI Ethos

AidSphere Nexus is built on the principle that AI should empower humanitarian workers, not replace their judgment. Every automated insight is presented as a suggestion with explicit confidence scores and limitation disclaimers.
