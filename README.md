# Agentic AI Orchestrator, MCP Routing & FinOps Governance

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![MCP](https://img.shields.io/badge/Protocol-MCP_Multi--Agent-7C3AED?style=for-the-badge)](#architecture-diagram)
[![Azure Policy](https://img.shields.io/badge/Governance-Azure_Policy_%2B_FinOps-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](#repository-structure)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](LICENSE)

Production-ready **AI Orchestrator & Multi-Engine Decision Engine** implementation routing tasks across **Kubernetes (`K8s MCP`)**, **Azure DevOps (`ADO MCP`)**, **GitHub (`GitHub MCP`)**, **Azure (`Azure MCP`)**, and **RAG (`Vector DB`)**, paired with a **Documents -> Chunking -> Embeddings -> Vector DB** ingestion pipeline and **Azure Policy / FinOps** automation runbooks.

---

## Architecture Diagram

```mermaid
graph TD
    Orch["AI Orchestrator"] --> Engine["Multi-Engine Decision Engine"]
    Engine --> K8sA["Kubernetes Agent"]
    Engine --> ADOA["ADO Agent"]
    Engine --> GHA["GitHub Agent"]
    Engine --> AzA["Azure Agent"]
    Engine --> RAGA["RAG Agent"]

    K8sA --> K8sMCP["K8s MCP"]
    ADOA --> ADOMCP["ADO MCP"]
    GHA --> GHMCP["GitHub MCP"]
    AzA --> AzMCP["Azure MCP"]
    RAGA --> VDB["Vector DB"]

    Docs["Documents"] --> Chunk["Chunking"]
    Chunk --> Emb["Embeddings"]
    Emb --> VDB
```

---

## Repository Structure

```text
agentic-ai-rag-mcp-orchestrator/
├── src/
│   ├── orchestrator.py              # AI Orchestrator & Multi-Engine Decision Engine
│   └── rag_pipeline.py              # Documents -> Chunking -> Embeddings -> Vector DB
├── policies/
│   └── azure-policy-governance.json # Azure Policy deny/audit rules for Landing Zone
├── runbooks/
│   └── finops-cost-governance.ps1   # Multi-region FinOps cost & compliance runbook
├── .gitignore
├── LICENSE
└── README.md
```

---

## Quick Start

```bash
# Run the Multi-Engine Decision Engine & RAG pipeline demo
python src/orchestrator.py
python src/rag_pipeline.py
```

```powershell
# Run FinOps & Azure Policy governance audit across India & USA
./runbooks/finops-cost-governance.ps1 -SubscriptionId "00000000-0000-0000-0000-000000000000"
```

---

## Author

**Abhinesh Srivastava** — DevSecOps Engineer & Cloud Solutions Architect  
[GitHub](https://github.com/abhineshsrivastav) · [LinkedIn](https://www.linkedin.com/in/abhinesh-srivastav-7a60b83b9)
