
<div align="center">

# 🤖 Customer Support AI Agent

### Intelligent Customer Service Automation with Google ADK & Gemini

An AI-powered customer support agent designed to handle shipping, delivery, tracking and return-related inquiries through workflow-based conversational intelligence.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Try_Now-000000?style=for-the-badge&logo=vercel)](https://customer-support-agent-five-alpha.vercel.app/)
[![GitHub](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/ayushk2263-lang/customer-support-agent-adk)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Google ADK](https://img.shields.io/badge/Google_ADK-2.0-4285F4?style=flat-square&logo=google&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-AI-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![Vercel](https://img.shields.io/badge/Deployment-Vercel-black?style=flat-square&logo=vercel)

</div>

---

## 📖 Overview

Customer Support AI Agent is a workflow-driven conversational application built using Google Agent Development Kit (ADK), Google Gemini and Agents CLI.

The project explores how agentic artificial intelligence can automate routine customer service interactions by understanding natural-language inquiries, processing requests through a structured workflow and generating relevant responses.

Unlike a general-purpose chatbot, the agent is designed around a specific customer support domain, helping maintain focused and contextually appropriate conversations.

---

## 🚀 Live Demo

| Resource | Link |
|----------|------|
| Live Application | [Launch Customer Support Agent](https://customer-support-agent-five-alpha.vercel.app/) |
| Source Code | [GitHub Repository](https://github.com/ayushk2263-lang/customer-support-agent-adk) |

No local installation is required to access the hosted demonstration.

The demo depends on Gemini API availability and applicable usage quotas.

---

## ✨ Key Features

### 💬 Intelligent Customer Support

- Natural-language customer interactions
- AI-generated customer service responses
- Shipping and delivery assistance
- Package tracking guidance
- Return-related inquiry handling
- Conversational support experience

### 🧠 Agentic AI Architecture

- Google Agent Development Kit integration
- Gemini-powered language understanding
- Workflow-based request routing
- ReAct-inspired agent foundation
- Domain-specific agent instructions
- Modular agent development

### 🛡️ Domain-Aware Responses

- Focused handling of supported customer inquiries
- Appropriate redirection of unrelated questions
- Defined customer support responsibilities
- Reduced scope for irrelevant responses
- Server-side API credential management

### ☁️ Cloud Deployment

- Vercel-hosted application
- Python-based server-side execution
- Browser-accessible conversational interface
- Environment-based configuration
- In-memory session initialization
- No database required for the current demonstration

---

## 📸 Application Preview

<!--
Add screenshots here after uploading them to the repository.

### Customer Support Interface

![Customer Support Interface](screenshots/dashboard.png)

### Shipping and Tracking Assistance

![Shipping Assistance](screenshots/shipping-support.png)

### Return Assistance

![Return Assistance](screenshots/return-support.png)
-->

[Explore the live application](https://customer-support-agent-five-alpha.vercel.app/)

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python |
| AI Framework | Google Agent Development Kit (ADK) |
| Language Model | Google Gemini |
| Agent Development | Google Agents CLI |
| Agent Architecture | ReAct-inspired, workflow-based |
| Package Management | uv |
| Dependency Configuration | pyproject.toml |
| Session Management | In-memory sessions |
| Testing Framework | pytest |
| Containerization Support | Docker |
| Cloud Deployment | Vercel |
| Version Control | Git & GitHub |

---


## 📸 Screenshots
<img width="855" height="892" alt="image" src="https://github.com/user-attachments/assets/e96a9942-ce7f-40c1-9f11-f1c45a409998" />
<img width="795" height="708" alt="image" src="https://github.com/user-attachments/assets/5451cd33-8917-4cc3-b3a3-596adfd6ea6e" />

---


## 🏗️ System Architecture

```mermaid
flowchart TD
    U[Customer] --> UI[Web Interface]
    UI --> B[Python Application]

    B --> S[In-Memory Session]
    S --> A[Google ADK Agent]

    A --> W[Customer Support Workflow]
    W --> G[Google Gemini]

    G --> R[Generated Support Response]
    R --> UI
    UI --> U
```

### Architecture Components

| Component | Responsibility |
|-----------|----------------|
| Web Interface | Collects customer questions and displays responses |
| Application Layer | Processes requests and initializes agent execution |
| Session Layer | Maintains temporary execution context |
| Google ADK | Orchestrates agent behavior and workflow |
| Support Workflow | Guides domain-specific request processing |
| Google Gemini | Understands inquiries and generates responses |

The application separates user interaction from agent orchestration and language model processing, supporting modular development and future extensibility.

---

## ⚙️ Agent Workflow

```mermaid
flowchart TD
    A[Customer Inquiry] --> B[Agent Processes Request]
    B --> C{Supported Inquiry?}

    C -->|Shipping| D[Shipping Assistance]
    C -->|Tracking| E[Tracking Guidance]
    C -->|Delivery| F[Delivery Assistance]
    C -->|Returns| G[Return Assistance]
    C -->|Out of Scope| H[Polite Redirection]

    D --> I[Generate Response]
    E --> I
    F --> I
    G --> I
    H --> I

    I --> J[Display Response]
```

This diagram illustrates the intended customer support behavior at a conceptual level.

### Request Processing

1. The customer submits a natural-language inquiry.
2. The application initializes an agent session.
3. The ADK agent processes the request using its configured workflow.
4. Gemini generates a response based on the inquiry and agent instructions.
5. The application displays the response to the customer.
6. Unsupported inquiries are redirected toward the supported service domain.

---

## 💡 Example Use Cases

| Category | Example Customer Inquiry |
|----------|--------------------------|
| Shipping | How long does standard shipping take? |
| Tracking | How can I track my package? |
| Delivery | What should I do if my package is delayed? |
| Returns | How can I return an item? |
| Shipping Costs | How can I check the shipping charges? |
| Missing Package | What should I do if my package has not arrived? |
| Out-of-Scope Query | Can you help me write a computer program? |

The agent provides conversational assistance and general guidance.

The current demonstration is not connected to a live order management, logistics or shipment tracking system.

---

## 📂 Project Structure

```text
customer-support-agent-adk/
│
├── app/
│   ├── agent.py
│   └── app_utils/
│
├── tests/
│
├── Dockerfile
├── GEMINI.md
├── agents-cli-manifest.yaml
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

### Core Files

| File / Directory | Purpose |
|------------------|---------|
| `app/agent.py` | Core agent logic and configuration |
| `app/app_utils/` | Supporting application utilities |
| `tests/` | Project testing resources |
| `pyproject.toml` | Project metadata and dependencies |
| `uv.lock` | Reproducible dependency resolution |
| `Dockerfile` | Containerized execution configuration |
| `GEMINI.md` | AI-assisted development context |
| `agents-cli-manifest.yaml` | Agents CLI project configuration |

---

## 💻 Local Development

### Prerequisites

- Python
- Git
- uv package manager
- Google Gemini API key
- Google Agents CLI

Install uv using the official installation guide:

https://docs.astral.sh/uv/getting-started/installation/

Generate a Gemini API key:

https://aistudio.google.com/apikey

### 1. Clone the Repository

```bash
git clone https://github.com/ayushk2263-lang/customer-support-agent-adk.git

cd customer-support-agent-adk
```

### 2. Install Agents CLI

```bash
uv tool install google-agents-cli
```

Initialize the development tools:

```bash
uvx google-agents-cli setup
```

### 3. Install Project Dependencies

```bash
agents-cli install
```

Alternatively, synchronize the project dependencies:

```bash
uv sync
```

### 4. Configure the Gemini API Key

For Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your_gemini_api_key"
```

For Linux or macOS:

```bash
export GEMINI_API_KEY="your_gemini_api_key"
```

Never commit API keys, credentials or sensitive environment files to version control.

### 5. Launch the Agent Playground

```bash
agents-cli playground
```

Open the local URL displayed in the terminal to interact with the agent.

Additional ADK commands can be accessed using:

```bash
uv run adk --help
```

---

## 🔑 Environment Configuration

| Environment Variable | Description |
|----------------------|-------------|
| `GEMINI_API_KEY` | API credential used to access Google Gemini |

The Gemini API key must remain on the server side and should be configured through environment variables.

---

## 🧪 Testing and Evaluation

The project includes development resources for testing and evaluating agent behavior.

### Run Unit and Integration Tests

```bash
uv run pytest tests/unit tests/integration
```

### Run Code Quality Checks

```bash
agents-cli lint
```

### Agent Evaluation

```bash
agents-cli eval --help
```

The evaluation tooling supports structured assessment of agent responses and behavior.

### Suggested Evaluation Scenarios

| Test Scenario | Expected Behavior |
|---------------|-------------------|
| Valid shipping inquiry | Relevant shipping assistance |
| Return-related inquiry | Appropriate return guidance |
| Tracking inquiry | Useful tracking instructions |
| Unrelated question | Polite domain-specific redirection |
| Ambiguous question | Appropriate clarification |
| Empty input | Graceful handling |
| API failure | Controlled error handling |

These scenarios describe intended behavior rather than a verified automated test report.

---

## ☁️ Deployment

The application is deployed on Vercel using its Python-based execution environment.

```mermaid
flowchart LR
    G[GitHub Repository] --> V[Vercel Deployment]
    U[Customer Browser] --> V
    V --> A[Google ADK Agent]
    A --> M[Google Gemini API]
    M --> A
    A --> V
    V --> U
```

### Deploy Your Own Instance

1. Fork or clone the repository.
2. Sign in to Vercel.
3. Import the GitHub repository.
4. Select the Python framework preset.
5. Configure `GEMINI_API_KEY` in the environment variables.
6. Deploy the application.

Alternatively, use the Vercel CLI:

```bash
npx vercel@latest login
npx vercel@latest link
npx vercel@latest env add GEMINI_API_KEY preview
npx vercel@latest deploy
```

Configure the API key separately for the production environment before creating a production deployment.

### Google Cloud Deployment Support

The Agents CLI also provides tooling for Google Cloud deployment:

```bash
gcloud config set project <your-project-id>
agents-cli deploy
```

Google Cloud deployment requires additional cloud configuration and is separate from the currently hosted Vercel demonstration.

---

## 📊 Observability and Development Tooling

The underlying Agents CLI scaffold provides support for:

- Agent evaluation workflows
- Application telemetry
- Cloud Trace integration
- Cloud Logging integration
- BigQuery telemetry exports
- Infrastructure scaffolding
- CI/CD configuration

Cloud telemetry and infrastructure features require appropriate configuration and are not necessarily enabled in the hosted demonstration.

### Development Commands

| Command | Description |
|---------|-------------|
| `agents-cli install` | Install project dependencies |
| `agents-cli playground` | Launch the local agent playground |
| `agents-cli lint` | Run code quality checks |
| `agents-cli eval` | Evaluate agent behavior |
| `agents-cli scaffold enhance` | Extend infrastructure and CI/CD scaffolding |
| `agents-cli scaffold upgrade` | Upgrade the project scaffold |
| `uv sync` | Synchronize dependencies |

---

## 🔐 Security and Engineering Practices

- Server-side API credential management
- Environment-based configuration
- Domain-specific agent instructions
- Modular application organization
- Dependency locking with uv
- Separation of agent logic and application utilities
- HTTPS-enabled cloud deployment
- Structured agent evaluation tooling

The current implementation is a demonstration project and should undergo additional security, reliability and performance testing before enterprise adoption.

---

## ⚠️ Current Limitations

- No live shipment tracking integration.
- No connection to an order management database.
- No automated refund or return processing.
- Each hosted request uses a fresh in-memory session.
- AI responses may occasionally be inaccurate.
- Availability depends on Gemini API quotas and external services.
- Enterprise-scale performance has not been validated.

---

## 🗺️ Future Roadmap

- [ ] Persistent conversation history
- [ ] Multi-agent customer support architecture
- [ ] Live shipment tracking API integration
- [ ] Order management system integration
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Company-specific knowledge base
- [ ] Automated support ticket creation
- [ ] Human-agent escalation
- [ ] Customer sentiment analysis
- [ ] Multilingual customer support
- [ ] Customer feedback collection
- [ ] Administrative analytics dashboard
- [ ] Authentication and role-based access
- [ ] Distributed rate limiting
- [ ] Automated agent evaluation pipelines
- [ ] Production monitoring and observability

---

## 🎯 Project Objectives

This project demonstrates the practical application of:

- Agentic artificial intelligence
- Large language model integration
- Workflow-driven software architecture
- Conversational application development
- Domain-specific AI behavior
- Python backend engineering
- Agent testing and evaluation
- Cloud application deployment
- Secure configuration management
- Modular software development

The long-term objective is to explore how AI agents can evolve from conversational assistants into reliable customer support automation systems.

---

## 🙏 Acknowledgements

- [Google Agent Development Kit](https://google.github.io/adk-docs/)
- [Google Gemini API](https://ai.google.dev/)
- [Google AI Studio](https://aistudio.google.com/)
- [uv Package Manager](https://docs.astral.sh/uv/)
- [Vercel](https://vercel.com/)
- [Docker](https://www.docker.com/)
- [pytest](https://pytest.org/)

---

## 👨‍💻 Developer

### Ayush Kumar

B.Tech Information Technology  
SASTRA Deemed University

Interested in Software Engineering, Backend Development, Agentic AI and Full-Stack Application Development.

[![GitHub](https://img.shields.io/badge/GitHub-ayushk2263--lang-181717?style=for-the-badge&logo=github)](https://github.com/ayushk2263-lang)

---

<div align="center">

### 🤖 Customer Support AI Agent

**Intelligent Conversations. Smarter Customer Support.**

Built with Python, Google ADK and Gemini.

⭐ If you find this project useful, consider starring the repository.

[Live Demo](https://customer-support-agent-five-alpha.vercel.app/) · [Source Code](https://github.com/ayushk2263-lang/customer-support-agent-adk)

</div>
