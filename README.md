# Hydra-Logic

**An orchestration framework for managing dynamic pipeline events, domain models, system health, and concurrent agent logic through robust testing patterns and structured middleware.**

## 🧭 Overview

Hydra-Logic is a highly structured orchestration framework designed to manage complex workflows by synchronizing pipeline events, maintaining comprehensive domain models, monitoring system health, and managing concurrent agent execution. It leverages layered middleware and defined resilience patterns to ensure reliable and scalable operation of data processing and analytical jobs.

The framework is built on principles of modularity, separating core business logic, agent operational definitions, data querying, and event handling into distinct functional components.

## ✨ Features

*   **Dynamic Pipeline Orchestration:** Manages the state and flow of dynamic pipeline events, allowing for sophisticated execution control.
*   **Agent System Management:** Facilitates the execution and observation of concurrent agent logic, including complex planning and prompt observation systems.
*   **Domain Modeling:** Provides structured entities and models (e.g., `ResearchJobModels`, `DatasetRecord`) necessary for defining system context accurately.
*   **System Health & Monitoring:** Implements mechanisms for tracking system health and responding dynamically, monitored via separate routing and analysis components.
*   **Structured Middleware:** Utilizes layered middleware components (`middleware.py`, `resilience_patterns.py`, `sandbox.py`) to enforce operational integrity and handle complex dependencies safely.
*   **Resilience and Testing:** Incorporates specific resilience patterns and extensive testing infrastructure to ensure robust performance under various conditions.
*   **Data Management Layer:** Integrates data handling by supporting database wrappers and consumer functionalities (e.g., `pgqueuer_consumer.py`).

## 🏛️ Architecture & Modules

The Hydra-Logic architecture is structured across dedicated source directories, ensuring high cohesion and low coupling.

### Orchestration & Events
This layer handles the input flow and coordination of jobs.
*   **Event Management:** System for triggering events and defining event flow.
*   **Pipeline Control:** Configurations for various ingestion and pipeline types.

### Agents & Logic
This layer manages the actionable components performing the work.
*   **Agent Definitions:** Models for defining and coordinating agents (e.g., MOE Plotter, Prompt Observer).
*   **Core Logic:** Business rules, rule discovery, and specialized symbolic and mathematical functions that drive the decisions.

### System Infrastructure
This layer focuses on robust operations, monitoring, and integration.
*   **Domain Layer:** Persistent and business entity structures.
*   **Data Access:** Wrappers and consumers for database interactions.
*   **Middleware:** The foundational layer for cross-cutting concerns, resilience mechanisms, and execution sandboxing.

## 🚀 Setup Instructions

### Prerequisites

Ensure you have Python installed (recommended version 3.x). All development relies on standard project environment setup.

### Installation

Clone the repository and activate the virtual environment:

```bash
git clone https://github.com/themegafartingpoopman/Hydra-Logic.git
cd Hydra-Logic
python -m venv venv
source venv/bin/activate  # On Linux/macOS
# venv\Scripts\activate    # On Windows
```

### Dependencies

Install all necessary libraries and project requirements:

```bash
pip install -r requirements.txt
```

### Usage

The framework is designed to be utilized through specific entry points defined by the event triggering mechanism (`src/events/trigger_event.py`) which coordinates flow control from `src/pipeline` and Agent execution in `src/agents`. Developers interact with the system primarily by defining pipeline configurations, triggering events, and ensuring operational health.