# 🌍 AidSphere Nexus

**AidSphere Nexus** is a production-grade, AI-driven observatory designed to drastically improve targeting, resource allocation, and vulnerability assessment for humanitarian crises.

Transitioning from rigid heuristic rules to a robust Machine Learning backend, AidSphere Nexus mathematically identifies hidden patterns in refugee and IDP demographics, detects anomalies in field data, and securely scales across global NGO operations.

---

## 🚀 Key Features & Architecture

The platform was built across five strategic phases, culminating in a highly scalable and secure enterprise application.

### 1. 🧠 Machine Learning Agents (Scikit-Learn)
- **Vulnerability Scoring**: Utilizes **K-Means Clustering** in n-dimensional space (Age, Income, Displacement, Education) to dynamically group beneficiaries into vulnerability clusters, replacing static thresholds.
- **Security Anomaly Detection**: Uses **Isolation Forests** to detect irregular access patterns (time of day, data sensitivity, action type), thwarting insider threats and compromised accounts.
- **NLP Analysis**: Uses **TF-IDF Vectorization** to mathematically analyze unstructured field enumerator notes, flagging urgent crisis keywords (e.g., "cholera", "starvation").

### 2. 🛡️ Robust Backend (FastAPI & PostgreSQL)
- High-performance asynchronous REST API built with Python **FastAPI**.
- Robust **Pydantic** validation and **SQLAlchemy** ORM mapping.
- Database migrations managed by **Alembic**.

### 3. 💻 Premium Frontend (React & TypeScript)
- A beautifully designed, custom **Vanilla CSS** interface featuring glassmorphism and micro-animations (No Tailwind!).
- **Human-in-the-Loop (HITL)** review dashboards for overriding AI bias flags.
- **Analytics Dashboard** powered by **Recharts** for real-time visualization of budget utilization and regional vulnerabilities.
- **Offline-First Field Data Collection**: Surveys that cache to native browser **IndexedDB** when internet is lost, auto-syncing upon reconnection.

### 4. 🐳 Enterprise DevOps (Docker & Kubernetes)
- Multi-stage, ultra-lightweight **Docker** containerization for both Frontend (Nginx) and Backend.
- Fully declarative **Kubernetes** manifests (`StatefulSet`, `Deployment`, `Service`) for horizontal auto-scaling and database persistence.
- **GitHub Actions** CI/CD pipelines enforcing `pytest` testing and strict `tsc` linting before image builds.

---

## 🛠️ Quick Start (Docker)

To run AidSphere Nexus locally for development or demonstration:

```bash
# Clone the repository
git clone https://github.com/hassanupf24/AidSphere-Nexus.git
cd AidSphere-Nexus

# Spin up the entire stack (Database, Redis, Backend, Frontend)
docker-compose up -d --build
```
- **Frontend Dashboard:** [http://localhost:3000](http://localhost:3000)
- **Backend API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🤝 Contributing
We welcome contributions from data scientists, software engineers, and humanitarian workers worldwide. Please read our [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct, pull request process, and how to set up your development environment.

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Hassan Gasim**  
*Data Analyst & AI Developer*

- 📧 **Email:** [Hassan.gasim.data@gmail.com](mailto:Hassan.gasim.data@gmail.com) | [hassanupf2@gmail.com](mailto:hassanupf2@gmail.com)
- 💼 **LinkedIn:** [Hassan Gasim](https://www.linkedin.com/in/hassan-gasim-b05377108?utm_source=share_via&utm_content=profile&utm_medium=member_android)
- 🐙 **GitHub:** [hassanupf24](https://github.com/hassanupf24)
- 📊 **Kaggle:** [hassangasem](https://kaggle.com/hassangasem)
