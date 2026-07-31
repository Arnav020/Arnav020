<h1 align="center">Arnav Joshi</h1>

<p align="center">
  <b>AI/ML Engineer</b> &nbsp;·&nbsp; Agentic Systems, Backend &amp; Production ML
</p>

<p align="center">
  Cloud AI/ML @ Samsung R&amp;D Institute, Bengaluru
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/arnav-joshi-038693291/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:arnavjoshi020@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://github.com/Arnav020"><img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"></a>
</p>

---

### About

I build AI systems that hold up in production — multi-agent LLM pipelines with failover and circuit breakers, Go backends that survive injected faults, and ML models shipped behind real APIs instead of notebooks. Comfortable across the stack: Python/Go services, Postgres, Docker/Kubernetes, and the LLM orchestration layer on top.

- 💼 **Currently** — Cloud AI/ML at **Samsung R&D Institute Bengaluru**, building a RAG pipeline and agentic decision layer for a Kubernetes operations assistant.
- 🎓 **B.Tech Computer Science**, Thapar Institute of Engineering and Technology (2023–2027) — CGPA **9.57**, Merit Scholarship for three consecutive years.
- 🛠 **Working with** — agentic AI architectures, distributed systems, MLOps, and full-stack product engineering.
- 📬 **Open to** — AI/ML Engineer and SDE roles, internships, and open-source collaboration.

---

### Featured Projects

**[SynthSales — Agentic AI Sales CRM](https://github.com/Arnav020)** &nbsp;`Python` `FastAPI` `Next.js` `PostgreSQL` `TypeScript`<br>
Production-grade multi-agent CRM: an 8-agent pipeline covering research → scoring → contact discovery → outreach → follow-up → reply classification, with status-driven state transitions, 4-way concurrent workers, and snapshot-based rollback for safe re-runs. Fault tolerance via a 3-provider LLM failover chain (Gemini/Groq/OpenRouter) and search-backend failover behind a circuit breaker; cost control via a free DNS/MX email-verification path with caching that skips paid API calls.

**[Failure Injection & Observability Engine](https://github.com/Arnav020)** &nbsp;`Go` `Goroutines` `Docker` `Distributed Systems`<br>
Go fault-injection backend simulating five real-world failure modes (latency, timeout, error, flaky) through goroutine worker pools, with structured JSON logging for end-to-end request observability. Ships with a concurrent log-analysis engine computing P95/P99 latencies across five root-cause detection rules; multi-stage Docker builds shrank the deployment image from 300MB to 20MB (**93% reduction**).

**[Linear.app Clone — Issue Tracker](https://github.com/Arnav020)** &nbsp;`Next.js 15` `TypeScript` `PostgreSQL` `Supabase`<br>
High-fidelity project management platform with keyboard-first workflows, command-palette navigation, and drag-and-drop Kanban boards. Real-time multi-user collaboration through Supabase Realtime and PostgreSQL, with optimistic UI updates that cut perceived update latency to near-zero under concurrent edits.

**[Halo CME Detection System](https://github.com/Arnav020)** &nbsp;`Python` `XGBoost` `scikit-learn` `Streamlit`<br>
End-to-end ML pipeline on ISRO Aditya-L1 solar-wind telemetry. Feature selection narrowed 8 candidates to 4 via class-separability screening; a soft-voting ensemble (Random Forest, XGBoost, Logistic Regression) hit **85% accuracy with zero false negatives** on 43 labeled event windows, deployed as a public Streamlit app.

**[Speech Emotion Recognition](https://github.com/Arnav020)** &nbsp;`PyTorch` `Wav2Vec2` `Streamlit`<br>
Emotion classification from raw audio using Wav2Vec2 embeddings fused with handcrafted acoustic features, trained across 3 benchmark datasets with augmentation — **89.1% accuracy**, served through an interactive inference app.

---

### Tech Stack

**Languages**<br>
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)

**Backend & Databases**<br>
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white)

**AI/ML & Generative AI**<br>
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-337AB7?style=flat-square)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)

**DevOps & MLOps**<br>
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![AWS](https://img.shields.io/badge/AWS%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white)
![DVC](https://img.shields.io/badge/DVC-13ADC7?style=flat-square&logo=dvc&logoColor=white)

**Frontend**<br>
![React](https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)

---

### Experience

**Samsung R&D Institute, Bengaluru** — Cloud AI/ML &nbsp;·&nbsp; *Jul 2026 – Dec 2026*<br>
Building a Retrieval-Augmented Generation pipeline for an AI-powered cloud-operations and Kubernetes assistant, enriching natural-language queries with application-specific context. Designing an agentic decision layer that lets users accept or reject AI-recommended Kubernetes actions, orchestrating multiple LLM backends behind a single troubleshooting interface.

**IIT Delhi — FE2B Lab** — AI/ML Intern &nbsp;·&nbsp; *May 2026 – Jul 2026*<br>
Built signal-classification and adaptive denoising pipelines for low-amplitude acoustic data in high-noise conditions, reaching **95.56%** cross-validated accuracy across 90 recordings. Developed MATLAB/Python data-processing pipelines across 6 experimental configurations.

---

### Achievements

- **Top 1500 globally** — Google Big Code Competition
- **National Semi-Finalist** — Flipkart GRiD 8.0
- **Merit Scholarship**, three consecutive years — ranked among the top students in Computer Science at Thapar Institute

---

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Arnav020&show_icons=true&hide_border=true&theme=transparent&hide_title=true" alt="GitHub stats" height="150">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Arnav020&layout=compact&hide_border=true&theme=transparent&hide_title=true" alt="Top languages" height="150">
</p>

<p align="center">
  <i>Open to AI/ML Engineer and SDE opportunities — <a href="mailto:arnavjoshi020@gmail.com">arnavjoshi020@gmail.com</a></i>
</p>
