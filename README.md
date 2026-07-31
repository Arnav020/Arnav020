<h1 align="center">Arnav Joshi</h1>

<p align="center">
  <b>AI/ML Engineer</b> &nbsp;·&nbsp; Applied ML, Agentic Systems &amp; Backend Engineering
</p>

<p align="center">
  Research Intern @ Samsung R&amp;D Institute, Bengaluru &nbsp;|&nbsp; ex-AI/ML Intern @ IIT Delhi (FE2B Lab)
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/arnav-joshi-038693291/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:arnavjoshi020@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://github.com/Arnav020"><img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"></a>
</p>

---

### About

I build machine learning systems that survive contact with real data — noisy hydrophone recordings, unlabeled solar-wind telemetry, flaky LLM APIs. My work sits between applied research and production engineering: physics-informed models and signal processing on one side, fault-tolerant Go/Python backends and containerized deployment on the other.

- 🔬 **Currently** — Research Intern, Cloud AI/ML at **Samsung R&D Institute Bengaluru**, building a RAG pipeline and agentic decision layer for a Kubernetes troubleshooting assistant.
- 🎓 **B.Tech Computer Science**, Thapar Institute of Engineering and Technology (2023–2027) — CGPA **9.57**, Merit Scholarship for three consecutive years.
- 🧠 **Interests** — agentic architectures, physics-informed ML, MLOps, and distributed systems design.
- 🤝 **Open to** — applied AI/ML collaborations, research-to-product work, and open-source contributions.

---

### Experience

| | Role | Focus |
|---|---|---|
| **Samsung R&D Institute, Bengaluru** <br> *Jul 2026 – Dec 2026* | Research Intern, Cloud AI/ML | RAG pipeline for an AI cloud-operations assistant; agentic layer letting users accept/reject recommended Kubernetes actions across multiple LLM backends |
| **IIT Delhi — FE2B Lab** <br> *May 2026 – Jul 2026* | AI/ML Intern <br> *Advisor: Dr. Narsing Kumar Jha* | Bubble-acoustic flow-regime classification (**95.56%** CV accuracy, 90 real hydrophone recordings); PINN-inspired regression fusing PIV velocity fields with force-balance priors, validated on 110 experimental frames; SPOD/POD/DMD modal decomposition pipelines |

---

### Featured Projects

**[SynthSales — Agentic AI Sales CRM](https://github.com/Arnav020)** &nbsp;`Python` `FastAPI` `Next.js` `PostgreSQL`<br>
An 8-agent LLM pipeline covering research → scoring → contact discovery → outreach → reply classification, with status-driven transitions, 4-way concurrent workers, and snapshot-based rollback. Hardened with a 3-provider LLM failover chain (Gemini/Groq/OpenRouter) behind a circuit breaker, a confidence-calibrated ranking layer that penalizes weak-evidence scores by up to 54 points, and a free DNS/MX email-verification path that avoids paid API calls.

**[Failure Injection & Observability Engine](https://github.com/Arnav020)** &nbsp;`Go` `Goroutines` `Docker`<br>
A fault-injection backend simulating five real-world failure modes via goroutine worker pools, with structured JSON logging for full request observability. Includes a concurrent log-analysis engine computing P95/P99 latencies across five root-cause detection rules; multi-stage Docker builds cut the deployment image from 300MB to 20MB (**93% reduction**).

**[Physics-Informed Halo CME Detection](https://github.com/Arnav020)** &nbsp;`Python` `XGBoost` `Streamlit`<br>
Detects Halo Coronal Mass Ejections from ISRO Aditya-L1 SWIS solar-wind data. Derived 4 domain-specific features from 8 candidates via class-separability screening and trained a soft-voting ensemble (Random Forest, XGBoost, Logistic Regression) on 43 labeled event windows — **85% accuracy with zero false negatives**, deployed as a public Streamlit app.

**[Linear.app Clone — Issue Tracker](https://github.com/Arnav020)** &nbsp;`Next.js 15` `TypeScript` `Supabase`<br>
Keyboard-first project management platform with command-palette navigation and drag-and-drop Kanban boards. Real-time multi-user sync via Supabase Realtime and PostgreSQL, with optimistic UI updates that reduce perceived latency to near-zero under concurrent edits.

**[Speech Emotion Recognition](https://github.com/Arnav020)** &nbsp;`PyTorch` `Wav2Vec2` `Streamlit`<br>
Emotion classification from raw audio using Wav2Vec2 embeddings fused with handcrafted acoustic features, trained across 3 benchmark datasets with augmentation — **89.1% accuracy**, served through an interactive inference app.

---

### Tech Stack

**Languages**<br>
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)

**ML & Generative AI**<br>
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-337AB7?style=flat-square)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)

**Backend & Data**<br>
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)

**MLOps & Infrastructure**<br>
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![AWS](https://img.shields.io/badge/AWS%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white)
![DVC](https://img.shields.io/badge/DVC-13ADC7?style=flat-square&logo=dvc&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

**Frontend**<br>
![React](https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)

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
  <i>Open to research and applied ML opportunities — reach out at <a href="mailto:arnavjoshi020@gmail.com">arnavjoshi020@gmail.com</a></i>
</p>
