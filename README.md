
# Agentic AI Governance & Compliance System

### Multi-Agent System for Responsible AI Assessment
Based on SDAIA AI Ethics Principles

**Developed by:** Kholoud Bin Shwayah  
**Program:** Advanced Agentic AI Systems  
**Final Project:** December 2026

---

## 1. Project Overview

The Agentic AI Governance & Compliance System is a multi-agent
prototype designed to support responsible AI governance, risk
assessment, and compliance evaluation.

The system evaluates AI projects against selected assessment
controls derived from SDAIA AI Ethics Principles.

It combines specialized AI agents, Retrieval-Augmented Generation
(RAG), structured knowledge retrieval, reflection, security
guardrails, audit logging, and human oversight.

The system supports human decision-making rather than replacing
human governance authorities.

## 2. Problem Statement

Organizations adopting AI face several governance challenges:

- Manual and time-consuming governance assessments.
- Inconsistent risk and compliance evaluations.
- Limited traceability of evidence and decisions.
- Potential bias, privacy, and transparency risks.
- Insufficient human oversight.

## 3. Proposed Solution

A modular multi-agent system that analyzes AI projects,
identifies governance risks, evaluates selected compliance
controls, reviews its own findings, and produces a structured
governance assessment report.

**Using AI to Govern AI.**

## 4. Multi-Agent Architecture

The system consists of four specialized agents.

| Agent | Responsibility |
|---|---|
| Project Assessment Agent | Analyzes project information, stakeholders, and missing information. |
| Risk Assessment Agent | Classifies risks and recommends mitigation measures using retrieved knowledge. |
| Compliance Agent | Evaluates selected SDAIA assessment controls and supporting evidence. |
| Governance Reviewer Agent | Reviews assessment quality, detects unsupported claims, and requests revisions. |

All agents inherit from a shared BaseAgent class and exchange
information through GovernanceState.




### System Architecture

```mermaid
flowchart TD
    A[AI Project Data] --> B[Input Guardrails]
    B --> C[Project Assessment Agent]
    C --> D[Risk Assessment Agent]
    D --> E[Compliance Agent]
    E --> F[Governance Reviewer Agent]

    F --> G{Review Decision}
    G -->|Revision Required - Within Limit| D
    G -->|Review Complete or Limit Reached| H[Governance Report]

    H --> I[Output Guardrails]
    I --> J[Human Review]

    K[SDAIA Ethics PDF] --> L[ChromaDB Vector Store]
    L --> M[RAG Retrieval]
    M --> D
    M --> E

    N[Structured JSON Knowledge Base] --> D
    N --> E

    O[Groq LLM API] <--> C
    O <--> D
    O <--> E
    O <--> F

    P[Shared GovernanceState] --- C
    P --- D
    P --- E
    P --- F

    Q[Audit Logger] -.-> B
    Q -.-> F
    Q -.-> I
    Q -.-> J
```

## 5. Governance Workflow

1. Load AI project information from a JSON file.
2. Initialize the shared governance state and audit session.
3. Validate project inputs using Input Guardrails.
4. Execute the Project Assessment Agent.
5. Execute the Risk Assessment Agent.
6. Execute the Compliance Agent.
7. Execute the Governance Reviewer Agent.
8. Perform bounded reflection and revision when required.
9. Generate a structured governance assessment report.
10. Validate the report using Output Guardrails.
11. Return the assessment for human review.

The Human-in-the-Loop module supports subsequent human
approval, rejection, or requests for changes.

Human approval of an assessment does not automatically
authorize AI system deployment.

## 6. Knowledge Base and RAG

The system combines two knowledge retrieval approaches:

### Structured Knowledge Retrieval

- 7 AI ethics principles.
- 4 risk categories.
- 14 selected assessment controls.

### Retrieval-Augmented Generation (RAG)

- Reference: SDAIA AI Ethics Principles.
- Original PDF: 50 pages.
- Indexed text chunks: 108.
- Embedding model: all-MiniLM-L6-v2.
- Vector database: ChromaDB.
- Document processing: PyMuPDF.

The RAG pipeline retrieves relevant reference passages
and provides contextual information to the language model.

Source pages and chunk identifiers support traceability.
Citation ID validation checks whether cited identifiers
exist in the retrieved reference set.

Citation ID validation does not guarantee the factual
correctness of every generated claim.

## 7. Reflection and Self-Correction

The Governance Reviewer Agent evaluates assessment findings
and provides feedback when revisions are necessary.

The workflow supports bounded reflection to prevent
unlimited execution loops.

During testing, the reviewer identified an unsupported
evidence claim associated with assessment control PD.20
and requested correction.

This demonstrates the value of iterative review and
evidence-based assessment.

## 8. Security and Guardrails

### Input Guardrails

- Required field validation.
- Prompt injection pattern detection.
- Duplicate evidence detection.
- Personal data warnings.

### Output Guardrails

- Assessment report validation.
- Compliance control coverage checks.
- Reflection limit enforcement.
- Prevention of unauthorized deployment approval.

### Audit Logging

- Unique execution identifiers.
- Event timestamps.
- Agent execution duration.
- Security events and warnings.
- API key redaction.
- JSONL audit records.

### Human-in-the-Loop

- Human approval.
- Human rejection.
- Requests for changes.
- Mandatory decision justification.
- Preservation of the original AI assessment.
- Human decision audit trail.

These safeguards are prototype-level controls and do not
guarantee complete protection against all security threats.

## 9. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11.9 | Core development |
| Groq API | LLM inference |
| openai/gpt-oss-120b | Language model |
| ChromaDB | Persistent vector database |
| all-MiniLM-L6-v2 | Text embeddings |
| ONNX Runtime | Embedding inference |
| PyMuPDF | PDF text extraction |
| python-dotenv | Environment configuration |
| JSON | Structured knowledge and reports |
| JSONL | Audit logging |

## 10. Project Structure

```text
agentic-ai-governance/
├── agents/
│   ├── base_agent.py
│   ├── project_assessment_agent.py
│   ├── risk_assessment_agent.py
│   ├── compliance_agent.py
│   └── governance_reviewer_agent.py
├── core/
│   ├── llm_client.py
│   ├── state.py
│   ├── audit_logger.py
│   └── human_review.py
├── data/
│   └── recruitment_system.json
├── guardrails/
│   ├── input_guardrails.py
│   └── output_guardrails.py
├── knowledge_base/
│   ├── ethics_principles.json
│   ├── risk_categories.json
│   └── assessment_controls.json
├── references/
├── tools/
│   ├── validate_knowledge_base.py
│   ├── knowledge_retriever.py
│   ├── build_vector_store.py
│   ├── rag_retriever.py
│   └── rag_pipeline.py
├── workflows/
│   └── governance_workflow.py
├── tests/
│   ├── test_project_agent.py
│   ├── test_risk_agent.py
│   ├── test_compliance_agent.py
│   ├── test_reviewer_agent.py
│   ├── test_workflow.py
│   ├── test_guardrails.py
│   ├── test_audit_logger.py
│   └── test_human_review.py
├── logs/
├── reports/
├── vector_store/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 11. Installation and Setup

### Prerequisites

- Python 3.11
- Groq API key
- Internet connection for API access and initial model download

### Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

Never commit the actual `.env` file or API key to GitHub.

### Prepare the Reference Document

Place the SDAIA AI Ethics Principles PDF inside:

```text
references/sdaia_ai_ethics_principles.pdf
```

### Validate the Knowledge Base

```powershell
python tools/validate_knowledge_base.py
```

### Test the LLM Connection

```powershell
python core/llm_client.py
```

### Build the Vector Database

```powershell
python tools/build_vector_store.py
```

### Test the RAG Pipeline

```powershell
python -m tools.rag_pipeline
```

## 12. Running the Governance Assessment

From the project root, run:

```powershell
python -m tests.test_workflow
```

The workflow uses the sample project:

```text
data/recruitment_system.json
```

The generated assessment report is saved to:

```text
reports/governance_workflow_test.json
```

Audit records are generated in the `logs/` directory.

The workflow may require multiple LLM API calls.
Execution time and generated findings may vary.

## 13. Use Case: AI Recruitment System

The prototype was evaluated using a sample AI recruitment
system that automatically analyzes resumes and ranks
job applicants.

Key governance concerns included:

- Potential discrimination and algorithmic bias.
- Lack of mandatory human oversight.
- Insufficient privacy documentation.
- Limited explainability.
- Missing risk management evidence.

### Observed Workflow Results

| Metric | Result |
|---|---|
| Risk Classification | High Risk |
| Selected Assessment Controls | 14 |
| Non-Compliant | 6 |
| Insufficient Evidence | 8 |
| Reflection Iterations | 1 |
| Final Workflow Status | HUMAN_REVIEW_REQUIRED |
| Deployment Authorized | False |

These results represent a previously completed workflow
execution. Subsequent executions may produce different
findings.

## 14. Testing and Validation

The following results were observed during development:

| Component | Result |
|---|---|
| LLM Connection | SUCCESS |
| Shared State | SUCCESS |
| Knowledge Retrieval | SUCCESS |
| Vector Store Construction | SUCCESS |
| Semantic Retrieval | SUCCESS |
| RAG Pipeline | SUCCESS |
| Project Assessment Agent | PASS |
| Risk Assessment Agent | PASS |
| Compliance Agent | PASS |
| Governance Reviewer Agent | PASS |
| Governance Workflow | SUCCESS |
| Security Guardrails | 9/9 Passed |
| Audit Logger | 7/7 Passed |
| Human-in-the-Loop | 9/9 Passed |

**Total dedicated security, audit, and human review tests:
25/25 passed.**

### Run Individual Tests

```powershell
python -m tests.test_guardrails
python -m tests.test_audit_logger
python -m tests.test_human_review
```

Some tests use a previously generated governance report.
Run the workflow first if that report is unavailable.

The security, audit, and human review test suites were
executed without additional LLM API calls.

## 15. Current Status and Limitations

This project is a functional academic prototype.

Core agents, RAG retrieval, governance workflow, security
guardrails, audit logging, and human review components
have been implemented and tested during development.

A complete end-to-end regression test incorporating all
latest enhancements has not yet been performed.

Current limitations include:

- Selected Plan and Design assessment controls only.
- Limited evaluation scenarios.
- Dependence on LLM output quality and API availability.
- Potential retrieval and citation relevance limitations.
- Prototype-level security safeguards.
- Human review is required for governance decisions.
- No automatic deployment authorization.

This system is not an official SDAIA certification tool
and does not provide a legal compliance determination.

## 16. Future Work

- Interactive governance dashboard.
- Expanded assessment controls and lifecycle coverage.
- Support for additional AI governance frameworks.
- Performance and token usage optimization.
- Improved evidence and citation validation.
- Additional security and end-to-end testing.
- Broader evaluation across different AI project domains.

## 17. Reference

Saudi Data and Artificial Intelligence Authority (SDAIA).

AI Ethics Principles.

Official website: https://sdaia.gov.sa/

## 18. Author

**Kholoud Bin Shwayah**

Advanced Agentic AI Systems - Final Project

December 2026

---

**Using AI to Govern AI.**

Building Trustworthy and Responsible AI Systems.



## SDAIA Academy GitHub Repository

This project was developed as part of the Advanced
Agentic AI Systems program.

[SDAIA Academy - Official GitHub](https://github.com/SDAIAAcademy)
