<!--
  ============================================================
  ANTES DE PUBLICAR — substitua estes valores no arquivo todo:

  SEU_USUARIO_GITHUB   → seu username do GitHub (ex.: guilhermedossantos)
  SEU_LINKEDIN          → seu usuário do LinkedIn (ex.: guilherme-dos-santos-dev)
  SEU_EMAIL             → seu e-mail de contato
  SEU_NOME_COMPLETO     → seu nome, como já usado no projeto: Guilherme dos Santos

  Os widgets de GitHub Stats, Streak, Trophy e o contador de
  visitas só funcionam com um usuário real do GitHub — por isso
  não inventei um valor aqui. Busque e substitua "SEU_USUARIO_GITHUB"
  em todo o arquivo antes de publicar.
  ============================================================
-->

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=26&duration=3000&pause=1000&color=A6231D&center=true&vCenter=true&width=650&lines=Software+Engineer;Java+Backend+Developer;Full+Stack+Developer;Spring+Boot+%7C+Cloud+%26+DevOps+Enthusiast" alt="Typing SVG" />

### Building scalable backend systems with Java, Spring Boot and Cloud Technologies.

<br/>

[![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)](#)
[![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)](#)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](#)
[![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](#)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](#)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](#)
[![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonaws&logoColor=white)](#)
[![Angular](https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular&logoColor=white)](#)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](#)

[![Remote](https://img.shields.io/badge/Remote-Friendly-2B211D?style=for-the-badge&logo=googlemeet&logoColor=white)](#)

</div>

<br/>

## 👋 About Me

I'm a **Software Engineer** with a strong focus on **Java backend development** and a genuine interest in **software architecture** — not architecture for its own sake, but as the discipline that decides whether a system can still be maintained a year from now by someone who isn't me.

A few things that describe how I work:

- 🧱 I care about **building scalable, well-layered applications** — Clean Architecture, clear separation of concerns, and code that documents *why* a decision was made, not just *what* it does.
- ☕ **Java + Spring Boot** is where I'm strongest, but I don't treat the backend as an island — I follow the request all the way from the database to the browser.
- ☁️ I'm actively growing into **Cloud and DevOps** — containerizing applications with Docker, deploying to production, and thinking about infrastructure as part of the design, not an afterthought.
- 🤖 I'm exploring **AI-assisted engineering workflows** as a working practice, not a novelty — using it the way a senior engineer uses any tool: to move faster without lowering the bar.
- 📚 I'm always studying — new tools are worth learning when they solve a real constraint, not because they're trending.
- 🎯 What actually motivates me is **solving real problems with software** — see the project below, which exists because of a real bottleneck in a real small business, not as a portfolio exercise.

<br/>

## 🚀 Featured Project

### Pedacinho de Maria — Restaurant Digital Ordering System

A complete digital ordering system built to solve a real, everyday problem for a small family restaurant: customers had to be told the menu out loud, one by one, every single day, and the kitchen depended entirely on someone physically walking the order over. This project replaces that with a QR-code menu, a live kitchen dashboard, and real-time order synchronization — currently deployed and in use.

**What it does:**
- 📱 Digital menu accessed via **QR Code** at the table — always up to date, nothing hardcoded
- 🛒 Customer builds the order end-to-end: dish, side, extras, drinks, pickup time, payment
- 👨‍🍳 **Kitchen Dashboard** receives every order instantly, no page refresh
- 🔌 **Real-time communication** via WebSocket/STOMP — order status changes propagate live in both directions
- 📲 WhatsApp Cloud API integration for automatic "order ready" notifications *(recently shipped)*
- 🐳 Fully **Dockerized**, deployed on Render as three independent services (backend + two static frontends)
- 🧪 Backend covered by **JUnit 5 + Mockito**, with centralized exception handling and a documented Clean Architecture per domain module

#### Tech Stack

<div align="left">

![Java](https://img.shields.io/badge/Java_21-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot_3-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring Security](https://img.shields.io/badge/Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB_Atlas-47A248?style=flat-square&logo=mongodb&logoColor=white)
![WebSocket](https://img.shields.io/badge/WebSocket_%2F_STOMP-010101?style=flat-square&logo=socketdotio&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=white)
![JavaScript](https://img.shields.io/badge/Vanilla_JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![JUnit5](https://img.shields.io/badge/JUnit_5-25A162?style=flat-square&logo=junit5&logoColor=white)

</div>

#### Features

- ✅ QR Code digital menu
- ✅ Real-time Kitchen Dashboard
- ✅ Live order status updates (WebSocket/STOMP)
- ✅ REST API with OpenAPI/Swagger documentation
- ✅ Dockerized, multi-service deployment
- ✅ MongoDB Atlas with TTL-indexed data retention
- ✅ Responsive design across two independent frontends
- ✅ Unit tests with JUnit 5 + Mockito
- ✅ Layered / Clean Architecture per domain module
- ✅ WhatsApp Cloud API integration for customer notifications
- ✅ Centralized, structured exception handling

> 🔗 **[[View full project & documentation](https://github.com/GuilhermeDoSantoss/pedacinho-de-maria) →](#)** <!-- substitua pelo link do repositório -->

<br/>

## 🛠️ Tech Stack

### Backend
![Java](https://img.shields.io/badge/-Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/-Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring Security](https://img.shields.io/badge/-Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white)
![JWT](https://img.shields.io/badge/-JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white)
![REST](https://img.shields.io/badge/-REST_APIs-02569B?style=flat-square&logo=fastapi&logoColor=white)
![Swagger](https://img.shields.io/badge/-Swagger-85EA2D?style=flat-square&logo=swagger&logoColor=black)
![JUnit](https://img.shields.io/badge/-JUnit-25A162?style=flat-square&logo=junit5&logoColor=white)
![Mockito](https://img.shields.io/badge/-Mockito-78A641?style=flat-square&logo=mockito&logoColor=white)

### Frontend
![Angular](https://img.shields.io/badge/-Angular-DD0031?style=flat-square&logo=angular&logoColor=white)
![JavaScript](https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/-HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/-CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)

### Database
![MongoDB](https://img.shields.io/badge/-MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/-PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MySQL](https://img.shields.io/badge/-MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Redis](https://img.shields.io/badge/-Redis-DC382D?style=flat-square&logo=redis&logoColor=white)

### Messaging
![Kafka](https://img.shields.io/badge/-Apache_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white)
![RabbitMQ](https://img.shields.io/badge/-RabbitMQ-FF6600?style=flat-square&logo=rabbitmq&logoColor=white)

### DevOps
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Docker Compose](https://img.shields.io/badge/-Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/-GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Terraform](https://img.shields.io/badge/-Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white)
![AWS](https://img.shields.io/badge/-AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![Render](https://img.shields.io/badge/-Render-46E3B7?style=flat-square&logo=render&logoColor=white)
![Git](https://img.shields.io/badge/-Git-F05032?style=flat-square&logo=git&logoColor=white)

<br/>

## 🏗️ Architecture & Principles

I try to hold my own code to the same standard I'd expect reviewing someone else's:

<table>
<tr>
<td>

- ✅ Clean Code
- ✅ SOLID Principles
- ✅ RESTful API Design
- ✅ Layered / Clean Architecture

</td>
<td>

- ✅ Domain-Driven Design concepts
- ✅ Microservices concepts
- ✅ Dockerized applications
- ✅ CI/CD pipelines

</td>
<td>

- ✅ Scalable system design
- ✅ Automated testing
- ✅ Centralized error handling
- ✅ Infrastructure as configuration

</td>
</tr>
</table>

<br/>

## 🎓 Certifications

> **Latest Certifications**

- 🎓 Claude AI Courses — **Anthropic** (Professor Michael Pogrebinsky)
- 🎓 FIAP — *in progress*
- 🎓 AWS Certification — *planned*

<br/>

## 📫 Connect With Me

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/guilhermedevjava/)
[![Gmail](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:guilherme.devsoft@gmail.com)

</div>
<br/>
<br/>
<div align="center">

### *"Always learning. Always building."*

</div>
