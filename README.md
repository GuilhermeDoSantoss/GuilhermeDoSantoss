<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img src="./assets/banner-light.svg" width="100%" alt="Guilherme dos Santos — Software Engineer. Backend, Product Engineering and Applied AI. Java, Spring Boot, distributed systems and event-driven architecture. Rio de Janeiro, Brazil.">
</picture>

<br>

**Software engineer building backend systems that hold up in production, and the products around them.**

[Projects](#featured-projects) · [Expertise](#technical-expertise) · [Principles](#engineering-principles) · [Experience](#experience) · [Contact](#lets-connect)

</div>

<br>

I'm Guilherme, a software engineer from Rio de Janeiro working mostly with **Java and Spring Boot**. I design and build APIs, asynchronous flows and integrations, and I care about what happens after the deploy: failure modes, idempotency, tests that prove something, and code that the next person can change safely.

I work across the whole cycle — from understanding the business problem to architecture, implementation and the metrics that tell whether it worked. Lately that includes **applying LLMs and AI agents** to real products, with the same engineering discipline as any other part of the system.

<br>

## About me

- **End-to-end ownership.** I follow a problem from discovery to production: requirements, trade-offs, implementation, rollout and follow-up.
- **Architecture that matches the problem.** A modular monolith when the scale calls for one, queues and events where decoupling pays off — and decisions written down as ADRs.
- **Quality as part of the design.** Unit, integration and end-to-end tests, CI that fails loudly, security reviewed at every boundary.
- **Business context first.** I translate customer and operational needs into technical decisions, and measure the outcome.
- **Continuous learning.** I study in public: most of my repositories are focused explorations of architecture, testing and backend fundamentals.

<br>

## Featured projects

### Pedacinhos de Maria &nbsp;·&nbsp; restaurant ordering & operations platform

> A real family restaurant was explaining the same menu to every customer and relaying orders to the kitchen by voice. This system digitizes the flow end to end: QR-code menu, real-time kitchen queue, staff access control and online PIX payments.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pedacinhos-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/pedacinhos-architecture-light.svg">
  <img src="./assets/pedacinhos-architecture-light.svg" width="100%" alt="Pedacinhos de Maria architecture: three static frontends call a Spring Boot modular monolith over REST and STOMP. Online PIX confirmations flow from the OpenPix webhook through API Gateway, a signature-verifying Lambda, SQS with a dead-letter queue and a consumer Lambda that calls the backend with HMAC. The backend re-verifies the charge with the provider, persists to MongoDB Atlas and sends WhatsApp notifications.">
</picture>

- **Architecture.** Spring Boot **modular monolith** (`auth`, `menu`, `order`, `payment`) — a deliberate choice for a single-restaurant scale. Use case per class, port/adapter at external integrations, order lifecycle enforced by an explicit state machine.
- **Event-driven payments.** OpenPix webhook → API Gateway → Lambda (RSA-SHA256 signature) → **SQS + DLQ** → consumer Lambda → backend (HMAC-SHA256, ±60 s window). The event is only a trigger: the backend re-checks the charge with the provider and confirms the order in one **atomic, idempotent** step. Fail-closed when no provider is configured.
- **Real time & security.** WebSocket/STOMP with per-destination authorization, JWT + role-based access (`KITCHEN`, `OWNER`), owner approval flow for staff accounts, deny-by-default routes and a per-session subscription limit against order-code enumeration.
- **Quality.** CI on GitHub Actions with a disposable MongoDB, frontend and Lambda suites, plus a local E2E suite (backend, SQS, both Lambdas, WebSocket and Chromium) covering duplicates, replays, timeouts and DLQ redrive. 10 ADRs document the key decisions.

`Java 21` `Spring Boot 3` `Spring Security` `MongoDB Atlas` `WebSocket/STOMP` `AWS Lambda` `SQS` `API Gateway` `AWS SAM` `TypeScript` `Docker` `GitHub Actions` `WhatsApp Cloud API`

**[Repository](https://github.com/GuilhermeDoSantoss/pedacinhos-de-maria)** &nbsp;·&nbsp; **[Live demo](https://pedacinhos-de-maria.onrender.com/)** <sub>(free tier — the first request may take a few seconds)</sub> &nbsp;·&nbsp; **[ADRs](https://github.com/GuilhermeDoSantoss/pedacinhos-de-maria/tree/master/docs/adr)**

<br>

### PIX Simulator &nbsp;·&nbsp; financial transactions with idempotency and async anomaly detection

> Instant payments must never be applied twice and must stay consistent under concurrent requests. This simulator reproduces those guarantees in a PIX-like transfer flow.

- **Idempotency** keyed by a client-supplied UUID, backed by Redis `SET NX` and a distributed lock to block concurrent duplicates.
- **Atomic transfers**: debit, credit and status change in a single database transaction.
- **Event-driven anomaly detection**: transfers are published to **Kafka** and a consumer flags amounts far above the account's 30-day average.
- **Account isolation** with JWT — each token can only operate on its own account.
- Presented as a talk at the **SouJava** community (JWT, Kafka and idempotency with Redis).

`Java 17` `Spring Boot 3` `Spring Security` `PostgreSQL` `Redis` `Apache Kafka` `Docker Compose` `JUnit 5` `Mockito` `OpenAPI`

**[Repository](https://github.com/GuilhermeDoSantoss/pix-simulator)**

<br>

### Task Scheduler &nbsp;·&nbsp; microservices with a BFF

> Users schedule tasks and get notified by e-mail when they are due — split into services with independent data stores.

- **Four services**: [`usuario`](https://github.com/GuilhermeDoSantoss/usuario) (users, JWT, PostgreSQL, address lookup via ViaCEP), [`agendador-tarefas`](https://github.com/GuilhermeDoSantoss/agendador-tarefas) (tasks, MongoDB), [`notificacao`](https://github.com/GuilhermeDoSantoss/notificacao) (HTML e-mails with Thymeleaf) and a [`bff-agendador-tarefas`](https://github.com/GuilhermeDoSantoss/bff-agendador-tarefas) that aggregates them.
- Service-to-service calls with **OpenFeign**, centralized error handling and a **scheduled job** in the BFF that dispatches notifications.
- Dockerfiles per service and CI workflows with GitHub Actions.

`Java` `Spring Boot` `Spring Security` `OpenFeign` `PostgreSQL` `MongoDB` `Docker` `GitHub Actions`

<br>

<details>
<summary><b>More projects</b></summary>

<br>

| Project | What it shows | Stack |
|---|---|---|
| [**AI e-mail classifier**](https://github.com/GuilhermeDoSantoss/projeto.AutoU) | Classifies e-mails as productive or not and drafts a reply with an LLM; text preprocessing with NLTK, PDF input, serverless-ready deploy. | `Python` `Flask` `OpenAI API` `NLTK` |
| [**Investment aggregator**](https://github.com/GuilhermeDoSantoss/agregrador.investimentos) | Layered REST API with JPA relationships, external stock-market API via OpenFeign and service-level unit tests. | `Java 21` `Spring Boot` `MySQL` `OpenFeign` `JUnit 5` `Mockito` |
| [**Product management**](https://github.com/GuilhermeDoSantoss/desafio-infinix) | Full-stack CRUD with a typed frontend and containerized environment. | `Django REST` `React` `TypeScript` `Docker` |
| [**Portfolio**](https://github.com/GuilhermeDoSantoss/Portfolio) | Personal site, hand-written with no framework or build step. | `HTML` `CSS` `JavaScript` |
| Architecture studies | [Clean Architecture](https://github.com/GuilhermeDoSantoss/arquitetura-limpa) · [Hexagonal](https://github.com/GuilhermeDoSantoss/projecthexagonal) · [TDD](https://github.com/GuilhermeDoSantoss/projectregisterTDD) · [JUnit 5](https://github.com/GuilhermeDoSantoss/testeunitarios-junit5) | `Java` `Spring Boot` |

</details>

<br>

## Technical expertise

| Domain | Technologies | Public evidence |
|---|---|---|
| **Backend & languages** | `Java 8–21` `Spring Boot` `Spring Security` `REST APIs` `JWT` `WebSocket/STOMP` `TypeScript` `Node.js` `Python` | Pedacinhos de Maria, PIX Simulator, Task Scheduler |
| **Architecture & design** | `Modular Monolith` `Microservices` `BFF` `Event-Driven Architecture` `Ports & Adapters` `Clean Architecture` `DDD` `SOLID` `Design Patterns` | Pedacinhos de Maria, Task Scheduler, architecture studies |
| **Messaging & data** | `Apache Kafka` `Amazon SQS` `RabbitMQ` `PostgreSQL` `MySQL` `MongoDB` `Redis` | PIX Simulator (Kafka, Redis, PostgreSQL), Pedacinhos de Maria (SQS, MongoDB) |
| **Cloud & DevOps** | `AWS` (Lambda, SQS, API Gateway, SAM, EC2, S3, SNS) `Docker` `GitHub Actions` `CI/CD` `Linux` `Maven` `Gradle` | Pedacinhos de Maria (Lambda, SQS, API Gateway, SAM), Task Scheduler |
| **Quality & reliability** | `JUnit 5` `Mockito` `MockMvc` `Integration & E2E testing` `TDD` `Idempotency` `Retries & DLQ` `Structured logging` | Pedacinhos de Maria, PIX Simulator |
| **Applied AI** | `LLM integration` `AI agents` `Prompt engineering` `RAG` `Tool calling` | AI e-mail classifier |

<sub>Not every technology above has a public repository; those without one come from professional experience.</sub>

<br>

## Engineering principles

| Principle | In practice |
|---|---|
| **Start from the business problem** | Requirements and expected outcome come before the choice of technology. |
| **Right-sized architecture** | I pick the simplest design that meets today's constraints and keep the path to the next one open. |
| **Secure by default** | Deny by default, verify every boundary, keep secrets out of code. |
| **Tests as evidence** | A test should prove a rule or a failure mode, not only raise coverage. |
| **Design for failure** | Idempotency, retries, dead-letter queues and observability are part of the feature. |
| **Decisions on the record** | Trade-offs are written down so the team can revisit them with context. |
| **Ownership after deploy** | Metrics and feedback decide what to improve next. |

<br>

## Experience

**Product Engineer · AI Software Engineer** — BNW.ad &nbsp;<sub>`Jan 2023 – present`</sub><br>
REST APIs, backend services and integrations with Java, Spring Boot, TypeScript and Node.js; asynchronous processing with messaging, idempotency, retries and failure handling; architectural decisions and code reviews; unit, integration and E2E tests with observability and structured logging; product and engineering metrics to prioritize improvements.

**Volunteer & Speaker** — SouJava &nbsp;<sub>`2025 – present`</sub><br>
Helping organize bimonthly technical events for the Java community. Talk on building a PIX simulator with JWT, Kafka and Redis-based idempotency.

**Education** — Technologist degree in Systems Analysis and Development, UniCesumar &nbsp;<sub>`expected Dec 2026`</sub><br>
**Languages** — Portuguese (native) · English (intermediate)

<br>

## Let's connect

<div align="center">

Open to conversations about backend engineering, distributed systems and applied AI.

**[LinkedIn](https://www.linkedin.com/in/guilhermedevjava/)** &nbsp;·&nbsp; **[Portfolio](https://guilhermedosantoss.github.io/Portfolio/)** &nbsp;·&nbsp; **[guilherme.devsoft@gmail.com](mailto:guilherme.devsoft@gmail.com)**

</div>
