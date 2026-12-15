<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img src="./assets/banner-light.svg" width="100%" alt="Guilherme dos Santos — Software Engineer. Backend, Product Engineering and Applied AI. Java, Spring Boot, distributed systems and event-driven architecture. Rio de Janeiro, Brazil.">
</picture>

<br>

**Backend software engineer · Java & Spring Boot · distributed systems**

[Projects](#featured-projects) · [Expertise](#technical-expertise) · [Experience](#experience) · [Contact](#lets-connect)

</div>

<br>

I build backend systems in **Java and Spring Boot**: APIs, event-driven flows and integrations designed for failure — idempotent, observable and covered by tests that prove the business rules. I own the work end to end, from requirements and architecture decisions to production and the metrics that follow.

- **Right-sized architecture** — a modular monolith or microservices, chosen by the problem and recorded in ADRs.
- **Reliability by design** — idempotency, retries, dead-letter queues and tracing are part of the feature.
- **Tests as evidence** — unit, integration and end-to-end tests running in CI on every change.

<br>

## Featured projects

### Pedacinhos de Maria &nbsp;·&nbsp; restaurant ordering platform

> QR-code menu, real-time kitchen queue, staff access control and online PIX payments for a family restaurant.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pedacinhos-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/pedacinhos-architecture-light.svg">
  <img src="./assets/pedacinhos-architecture-light.svg" width="100%" alt="Pedacinhos de Maria architecture: three static frontends call a Spring Boot modular monolith over REST and STOMP. Online PIX confirmations flow from the OpenPix webhook through API Gateway, a signature-verifying Lambda, SQS with a dead-letter queue and a consumer Lambda that calls the backend with HMAC. The backend re-verifies the charge with the provider, persists to MongoDB Atlas and sends WhatsApp notifications.">
</picture>

- **Modular monolith** — Java 21 and Spring Boot with `auth`, `menu`, `order` and `payment` modules on MongoDB Atlas; order lifecycle enforced by an explicit state machine.
- **PIX payments on AWS serverless** — OpenPix webhook → API Gateway → Lambda (RSA-SHA256) → SQS + DLQ → consumer Lambda → backend (HMAC). The backend re-checks the charge with the provider and confirms the order in one atomic, idempotent step. Production rollout is pending provider homologation.
- **Security & real time** — Spring Security with JWT and roles, deny-by-default routes, WebSocket/STOMP with per-topic authorization.
- **Tests & CI/CD** — unit and MongoDB integration tests on GitHub Actions, a local E2E suite in Chromium, AWS SAM for infrastructure as code and 10 ADRs.

`Java 21` `Spring Boot` `MongoDB` `AWS Lambda` `SQS` `API Gateway` `WebSocket` `Docker` `GitHub Actions`

**[Repository](https://github.com/GuilhermeDoSantoss/pedacinhos-de-maria)** &nbsp;·&nbsp; **[Live demo](https://pedacinhos-de-maria.onrender.com/)** &nbsp;·&nbsp; **[ADRs](https://github.com/GuilhermeDoSantoss/pedacinhos-de-maria/tree/master/docs/adr)**

<br>

### Saga Commerce &nbsp;·&nbsp; choreographed Saga pattern

> Distributed order processing across Orders, Inventory and Payments — no global transaction, no central orchestrator.

- **Microservices** — three Spring Boot services, each with its own database (MySQL, PostgreSQL) and a hexagonal core enforced by ArchUnit.
- **Eventual consistency over Kafka** — services react to events only; **Transactional Outbox** and **Inbox** give exactly-once effects on at-least-once delivery, plus `Idempotency-Key` on the API.
- **Compensating transactions** — a denied payment releases the reserved stock; a lost provider response is reconciled, never treated as a denial; persistent failures go to DLTs with audited replay.
- **Observability** — one trace across services and Kafka with OpenTelemetry and Jaeger, logs in Loki, metrics, alerts and dashboards in Prometheus and Grafana.
- **Automated tests** — unit, architecture and Testcontainers integration tests (real MySQL, PostgreSQL and Kafka) gated in CI, plus end-to-end saga scenarios; 17 ADRs.

`Java 21` `Spring Boot 4` `Apache Kafka` `MySQL` `PostgreSQL` `Testcontainers` `OpenTelemetry` `Prometheus` `Grafana`

**[Repository](https://github.com/GuilhermeDoSantoss/projeto-padrao-saga-coreagrafada)** &nbsp;·&nbsp; **[ADRs](https://github.com/GuilhermeDoSantoss/projeto-padrao-saga-coreagrafada/tree/main/docs/adr)**

<br>

## Technical expertise

| Area | Technologies |
|---|---|
| **Backend** | `Java 8–21` `Spring Boot` `Spring Security` `REST APIs` `JWT` `WebSocket` `TypeScript` `Node.js` |
| **Architecture** | `Microservices` `Modular Monolith` `Event-Driven Architecture` `Saga` `Transactional Outbox` `Hexagonal` `Clean Architecture` `DDD` `SOLID` |
| **Messaging & data** | `Apache Kafka` `Amazon SQS` `RabbitMQ` `PostgreSQL` `MySQL` `MongoDB` `Redis` |
| **Cloud & DevOps** | `AWS` `Docker` `GitHub Actions` `CI/CD` `Linux` `Maven` |
| **Quality & observability** | `JUnit` `Mockito` `Testcontainers` `ArchUnit` `TDD` `OpenTelemetry` `Prometheus` `Grafana` |
| **Applied AI** | `LLM integration` `AI agents` `Prompt engineering` `RAG` |

<br>

## Experience

**Product Engineer · AI Software Engineer** — BNW.ad &nbsp;<sub>`Jan 2023 – present`</sub><br>
Backend services, REST APIs and integrations with Java, Spring Boot, TypeScript and Node.js; asynchronous processing with idempotency and retries; architecture decisions, code reviews and automated tests.

**Volunteer & Speaker** — SouJava &nbsp;<sub>`2025 – present`</sub><br>
Helps organize technical events for the Java community; talk on JWT, Kafka and Redis-based idempotency.

**Education** — Systems Analysis and Development, UniCesumar &nbsp;<sub>`expected Dec 2026`</sub><br>
**Languages** — Portuguese (native), English (intermediate)

<br>

## Let's connect

<div align="center">

**[LinkedIn](https://www.linkedin.com/in/guilhermedevjava/)** &nbsp;·&nbsp; **[Portfolio](https://guilhermedosantoss.github.io/Portfolio/)** &nbsp;·&nbsp; **[guilherme.devsoft@gmail.com](mailto:guilherme.devsoft@gmail.com)**

</div>
