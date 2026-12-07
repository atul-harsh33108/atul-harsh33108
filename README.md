<div align="center">

<img src="assets/profile-header.svg" width="100%" alt="Atul Harsh, AI and machine learning engineer" />

[Featured projects](#featured-projects) · [Earlier projects](#earlier-projects) · [IEEE research](#publications) · [Repository index](#repository-index) · [Tech stack](#tech-stack) · [GitHub activity](#github-activity)

**GenAI · Multimodal RAG · LLM applications · MLOps · DevOps & AWS**

I build AI systems that run offline, ship on Kubernetes, and can be measured in production.

</div>

<div align="center">

[![Explore Commerce Intelligence](https://img.shields.io/badge/Explore%20Commerce%20Intelligence-155E75?style=for-the-badge&logo=github&logoColor=white)](https://github.com/atul-harsh33108/Commerce-Intelligence)
[![Read the research](https://img.shields.io/badge/Read%20the%20research-4338CA?style=for-the-badge)](#publications)
[![Connect on LinkedIn](https://img.shields.io/badge/Connect%20on%20LinkedIn-1E3A5F?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/atul-harsh-7-0000000ah/)

</div>

| [Commerce Intelligence](https://github.com/atul-harsh33108/Commerce-Intelligence) | [IEEE research](#publications) | [Offline multimodal RAG](#publications) |
| :---: | :---: | :---: |
| **9** Spring Boot services | **2** conference papers | **0.86** Recall@5 in MORAG |

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/atul-harsh33108)
[![Followers](https://img.shields.io/github/followers/atul-harsh33108?style=for-the-badge&color=8B5CF6&label=Followers&logo=github)](https://github.com/atul-harsh33108)
[![Public Repos](https://badges.pufler.dev/repos/atul-harsh33108?style=for-the-badge&color=36BCF7&label=Public%20Repos&logo=github)](https://github.com/atul-harsh33108?tab=repositories)
[![Profile Views](https://komarev.com/ghpvc/?username=atul-harsh33108&style=for-the-badge&color=blueviolet&label=Profile+Views)](https://github.com/atul-harsh33108)
[![Location](https://img.shields.io/badge/Location-Gurugram,%20India-36BCF7?style=for-the-badge&logo=googlemaps&logoColor=white)](https://github.com/atul-harsh33108)
[![Status](https://img.shields.io/badge/Status-Innovating-8B5CF6?style=for-the-badge&logo=rocket&logoColor=white)](https://github.com/atul-harsh33108)

</div>

---

## About me

I’m an AI/ML engineer based in Gurugram, India. I work across model training, serving, containerized deployment, and CI/CD. My research covers NLP, computer vision, and deep learning. I’m open to internships, research, open-source work, and collaborations in GenAI, RAG, MLOps, and DevOps.

> **In the works** · I’m privately developing the next iteration of my offline multimodal RAG work.

---

## Featured projects

### [Commerce Intelligence](https://github.com/atul-harsh33108/Commerce-Intelligence)

An e-commerce storefront and analytics platform built around **nine Spring Boot services** and roughly **481,000 rows** from the public Olist dataset. Debezium and Kafka stream PostgreSQL changes into a MySQL warehouse, where a LangGraph agent generates and validates SQL for questions asked in plain English.

`Java` `Spring Boot` `Kafka` `Debezium` `PostgreSQL` `MySQL` `LangGraph` `React`

### [Packet Analyzer Agent](https://github.com/atul-harsh33108/Packet_analyzer_Agent)

A Python packet-capture analysis tool that classifies application traffic and writes filtered captures and reports. Differential tests compare its behavior with the original C++ engine, and tests verify that single-process and parallel runs produce identical output for the same input and rules.

`Python` `C++` `PCAP` `Multiprocessing` `Differential testing`

### [MedBotAI HealthBot](https://github.com/atul-harsh33108/MedBotAI-HealthBot)

A health-information assistant with a LangGraph workflow for retrieving evidence from selected medical sources, producing plain-language summaries, and reviewing citations. A FastAPI gateway streams the results to a React portal with voice input and printable summaries.

`Python` `LangGraph` `FastAPI` `React` `RAG` `Server-Sent Events`

### [ChainChat](https://github.com/atul-harsh33108/ChainChat)

A team workspace for building, running, and sharing multi-step AI workflows. The visual editor connects prompt steps, the execution engine runs them in dependency order, and teams can inspect individual outputs or reuse workflows as templates.

`Python` `FastAPI` `React` `TypeScript` `PostgreSQL` `Redis`

## Earlier projects

### 🏆 [rag-mlops-platform](https://github.com/atul-harsh33108/rag-mlops-platform)
> **Flagship** — production-grade multi-tenant RAG SaaS

<a href="https://github.com/atul-harsh33108/rag-mlops-platform"><img src="assets/rag-platform-overview.svg" width="100%" alt="RAG platform request flow from the tenant's query through hybrid retrieval and reranking to a traced, evaluated, and metered answer" /></a>

Every answer **traced · costed · evaluated · billable**. FastAPI + LangChain + Qdrant, MLflow + Airflow + Langfuse observability, RAGAS/DeepEval eval gates, with an **AWS EKS deployment path via one Helm chart**.

- **Retrieval** combines dense and sparse search in Qdrant and uses a cross-encoder to rerank results.
- **Operations** include per-tenant usage metering, quality evaluation in CI, and deployment paths from Docker Compose to Kubernetes.

`FastAPI` `LangChain` `Qdrant` `MLflow` `Airflow` `Langfuse` `Helm` `Argo CD` `Terraform` `AWS EKS`

### 🎨 [Offline-MultiModal-RAG](https://github.com/atul-harsh33108/Offline-MultiModal-RAG)
> **Text + images + audio, fully offline** — zero cloud dependency

Multi-modal RAG running entirely on local models — private, air-gap-friendly retrieval over heterogeneous data. 📄 **Published as MORAG (IEEE ECAI 2026)** — see [Publications](#publications) above.

`Multi-modal` `Local LLMs` `Whisper` `CLIP` `ChromaDB`

### 🛍️ [ecommerce-laptop-rag](https://github.com/atul-harsh33108/ecommerce-laptop-rag)
> RAG over **984 laptops** with sentiment-aware retrieval

DistilBERT sentiment filtering + **Gemini 2.5 Flash** generation + ChromaDB, wrapped in a Streamlit UI with charts, comparison tool & chat history.

`LangChain` `ChromaDB` `Gemini` `DistilBERT` `Streamlit`

### 🕸️ [RAG-Chatbot-on-web-scraped-data](https://github.com/atul-harsh33108/RAG-Chatbot-on-web-scraped-data)
> Chatbot grounded in **live web-scraped data**

Scrape → chunk → embed → retrieve → answer: a complete from-scratch RAG pipeline over dynamic web content.

`Web Scraping` `Embeddings` `Vector DB` `RAG`

### 🎬 [movie-sentiment-app](https://github.com/atul-harsh33108/movie-sentiment-app)
> **91.92% accuracy** on IMDB 50K — shipped like production software

LSTM + Logistic Regression + Naive Bayes, containerized with **Docker** and automated end-to-end with **Jenkins CI/CD**.

`TensorFlow` `LSTM` `Docker` `Jenkins` `CI/CD`

---

## Publications

Two peer-reviewed IEEE conference papers on offline multimodal retrieval, question answering, and document retrieval.

### 📑 [MORAG: A Multimodal Offline RAG System Using LLMs](https://ieeexplore.ieee.org/document/11613599)

**2026 18th International Conference on Electronics, Computers and Artificial Intelligence (ECAI)** · IEEE
📍 Bucharest, Romania · July 2026

A fully **offline multimodal RAG** system — text, image & audio — with zero cloud APIs:

- 🔌 **Local-first architecture:** encoding → retrieval → generation entirely on local hardware, for privacy-sensitive & resource-constrained environments
- 🧩 **Multimodal pipeline:** MiniLM (text) · Whisper (audio) · CLIP + Tesseract OCR (images), unified indexing in a local ChromaDB vector store with hybrid retrieval
- ⚡ **Efficient local inference:** Phi-3 Mini (3.8B) with 4-bit GGUF quantization + hybrid CPU-GPU offloading via Ollama
- 📊 **Results:** **0.86 Recall@5** overall (0.91 text · 0.82 audio · 0.76 image) · **42.1 tokens/s** · **120 ms time-to-first-token** on RTX 3050 4GB, peak VRAM 3.8 GB
- 🌍 **Impact:** privacy-preserving, explainable, low-latency multimodal assistants for offline / disconnected / low-bandwidth environments

[![DOI](https://img.shields.io/badge/DOI-10.1109%2FECAI69016.2026.11613599-36BCF7?style=flat-square)](https://doi.org/10.1109/ECAI69016.2026.11613599)
[![IEEE Xplore](https://img.shields.io/badge/IEEE_Xplore-00629B?style=flat-square)](https://ieeexplore.ieee.org/document/11613599)

### 📑 [Fine-Tuning T5 and BERT for QA & Document Retrieval](https://ieeexplore.ieee.org/document/11495641)

**2026 World Conference on Computational Science and Technology (WcCST)** · IEEE
📍 Gharuan, India · March 2026

A transfer-learning study for **Question Answering & Document Retrieval**:

- 🔄 **Transfer learning:** fine-tuning pre-trained language models for downstream NLP tasks
- 🤖 **Models studied:** T5 (Text-To-Text Transfer Transformer) & BERT (Bidirectional Encoder Representations from Transformers)
- 🎯 **Focus:** capturing semantics, extracting relevant information & answering questions with high precision
- 📈 **Evaluation:** architectures, training methodologies & performance across various datasets
- 🛠️ **Practical relevance:** challenges & insights for reliable, efficient, high-quality NLP systems in the real world

[![DOI](https://img.shields.io/badge/DOI-10.1109%2FWcCST67302.2026.11495641-8B5CF6?style=flat-square)](https://doi.org/10.1109/WcCST67302.2026.11495641)
[![IEEE Xplore](https://img.shields.io/badge/IEEE_Xplore-00629B?style=flat-square)](https://ieeexplore.ieee.org/document/11495641)

---

## Repository index

<details>
<summary><b>🤖 RAG & LLM Applications</b></summary>

| Repo | Description | Lang | ★ |
|------|-------------|:----:|:--:|
| [ecommerce-laptop-rag](https://github.com/atul-harsh33108/ecommerce-laptop-rag) | RAG over 984 laptops · DistilBERT + Gemini 2.5 Flash + ChromaDB + LangChain | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/ecommerce-laptop-rag?style=social) |
| [RAG-Chatbot-on-web-scraped-data](https://github.com/atul-harsh33108/RAG-Chatbot-on-web-scraped-data) | RAG chatbot grounded on scraped web data | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/RAG-Chatbot-on-web-scraped-data?style=social) |
| [Offline-MultiModal-RAG](https://github.com/atul-harsh33108/Offline-MultiModal-RAG) | Fully offline multi-modal RAG pipeline (published as MORAG, IEEE ECAI 2026) | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/Offline-MultiModal-RAG?style=social) |
| [rag-mlops-platform](https://github.com/atul-harsh33108/rag-mlops-platform) | MLOps platform around RAG serving | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/rag-mlops-platform?style=social) |
| [ChainChat](https://github.com/atul-harsh33108/ChainChat) | Visual team workspace for reusable, multi-step AI workflows | Python / TypeScript | ![](https://img.shields.io/github/stars/atul-harsh33108/ChainChat?style=social) |
| [MedBotAI-HealthBot](https://github.com/atul-harsh33108/MedBotAI-HealthBot) | LangGraph health-information assistant with evidence retrieval and a streaming React portal | Python / JavaScript | ![](https://img.shields.io/github/stars/atul-harsh33108/MedBotAI-HealthBot?style=social) |
| [langchain_mind](https://github.com/atul-harsh33108/langchain_mind) | LangChain revision notes & playground | HTML | ![](https://img.shields.io/github/stars/atul-harsh33108/langchain_mind?style=social) |

</details>

<details>
<summary><b>🧪 NLP, ML & Data Science</b></summary>

| Repo | Description | Lang | ★ |
|------|-------------|:----:|:--:|
| [movie-sentiment-app](https://github.com/atul-harsh33108/movie-sentiment-app) | 91.92% accuracy · LSTM+LR+NB · Docker+Jenkins CI/CD | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/movie-sentiment-app?style=social) |
| [Movie-Review-Sentiment-Analysis-](https://github.com/atul-harsh33108/Movie-Review-Sentiment-Analysis-) | LR vs NB vs LSTM, GloVe embeddings on IMDB 50K | Jupyter | ![](https://img.shields.io/github/stars/atul-harsh33108/Movie-Review-Sentiment-Analysis-?style=social) |
| [Scientific_Document_Clustering](https://github.com/atul-harsh33108/Scientific_Document_Clustering) | Dask-parallel ArXiv clustering · SciSpacy + K-Means + UMAP | Jupyter | ![](https://img.shields.io/github/stars/atul-harsh33108/Scientific_Document_Clustering?style=social) |
| [Stock_Price_prediction_Micro_Project](https://github.com/atul-harsh33108/Stock_Price_prediction_Micro_Project) | Stock price prediction micro project | Jupyter | ![](https://img.shields.io/github/stars/atul-harsh33108/Stock_Price_prediction_Micro_Project?style=social) |
| [Gaming_Leaderboard](https://github.com/atul-harsh33108/Gaming_Leaderboard) | Gaming leaderboard ranking system | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/Gaming_Leaderboard?style=social) |

</details>

<details>
<summary><b>☁️ DevOps & Deployment</b></summary>

| Repo | Description | Lang | ★ |
|------|-------------|:----:|:--:|
| [DevOps-Capstone-Project-IBM](https://github.com/atul-harsh33108/DevOps-Capstone-Project-IBM) | IBM DevOps capstone (Apache-2.0) | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/DevOps-Capstone-Project-IBM?style=social) |
| [Continuous-Integration-and-Continuous-Delivery-CI-CD-IBM](https://github.com/atul-harsh33108/Continuous-Integration-and-Continuous-Delivery-CI-CD-IBM) | IBM CI/CD pipeline project (Apache-2.0) | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/Continuous-Integration-and-Continuous-Delivery-CI-CD-IBM?style=social) |
| [Introduction-to-Test-and-Behavior-Driven-Development-IBM](https://github.com/atul-harsh33108/Introduction-to-Test-and-Behavior-Driven-Development-IBM) | IBM TDD/BDD intro course project | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/Introduction-to-Test-and-Behavior-Driven-Development-IBM?style=social) |
| [deploy-react-app-on-ec2](https://github.com/atul-harsh33108/deploy-react-app-on-ec2) | Deploy a React app on AWS EC2 | CSS | ![](https://img.shields.io/github/stars/atul-harsh33108/deploy-react-app-on-ec2?style=social) |
| [Full-Commit](https://github.com/atul-harsh33108/Full-Commit) | Git workflow practice repo | — | ![](https://img.shields.io/github/stars/atul-harsh33108/Full-Commit?style=social) |
| [Commerce-Intelligence](https://github.com/atul-harsh33108/Commerce-Intelligence) | Spring Boot storefront with change data capture and a natural-language analytics service | Java / Python | ![](https://img.shields.io/github/stars/atul-harsh33108/Commerce-Intelligence?style=social) |
| [Packet_analyzer_Agent](https://github.com/atul-harsh33108/Packet_analyzer_Agent) | Packet-capture classifier, filter, and reporting tool with differential tests | Python / C++ | ![](https://img.shields.io/github/stars/atul-harsh33108/Packet_analyzer_Agent?style=social) |

</details>

<details>
<summary><b>💬 Chatbots & Apps</b></summary>

| Repo | Description | Lang | ★ |
|------|-------------|:----:|:--:|
| [watson-speech-n-text-chatbot](https://github.com/atul-harsh33108/watson-speech-n-text-chatbot) | IBM Watson speech & text chatbot (Apache-2.0) | JavaScript | ![](https://img.shields.io/github/stars/atul-harsh33108/watson-speech-n-text-chatbot?style=social) |
| [just-simple-chatbot](https://github.com/atul-harsh33108/just-simple-chatbot) | Minimal chatbot skeleton | HCL | ![](https://img.shields.io/github/stars/atul-harsh33108/just-simple-chatbot?style=social) |
| [Chat-Flow](https://github.com/atul-harsh33108/Chat-Flow) | Flow-based chat prototype | — | ![](https://img.shields.io/github/stars/atul-harsh33108/Chat-Flow?style=social) |
| [file-parser-api](https://github.com/atul-harsh33108/file-parser-api) | API for parsing uploaded files | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/file-parser-api?style=social) |
| [Secret_sharing](https://github.com/atul-harsh33108/Secret_sharing) | HASHIRA Drive secret-sharing scheme | C++ | ![](https://img.shields.io/github/stars/atul-harsh33108/Secret_sharing?style=social) |

</details>

<details>
<summary><b>📱 App, Web & Misc</b></summary>

| Repo | Description | Lang | ★ |
|------|-------------|:----:|:--:|
| [flutter-to-do-basic](https://github.com/atul-harsh33108/flutter-to-do-basic) | Basic Flutter to-do app | Flutter | ![](https://img.shields.io/github/stars/atul-harsh33108/flutter-to-do-basic?style=social) |
| [Flood_mapper](https://github.com/atul-harsh33108/Flood_mapper) | Flood mapping project | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/Flood_mapper?style=social) |
| [My-Certificate](https://github.com/atul-harsh33108/My-Certificate) | My certificates collection | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/My-Certificate?style=social) |
| [My_work](https://github.com/atul-harsh33108/My_work) | Early school code | Python | ![](https://img.shields.io/github/stars/atul-harsh33108/My_work?style=social) |

</details>

<details>
<summary><b>🍴 Forks & Learning</b></summary>

| Repo | Forked from | Lang |
|------|-------------|:----:|
| [open-interpreter](https://github.com/atul-harsh33108/open-interpreter) | [openinterpreter/openinterpreter](https://github.com/openinterpreter/openinterpreter) — OpenAI's Code Interpreter in your terminal (MIT) | Python |
| [api-samples](https://github.com/atul-harsh33108/api-samples) | [youtube/api-samples](https://github.com/youtube/api-samples) — YouTube API code samples | Java |
| [Complete-Python-3-Bootcamp](https://github.com/atul-harsh33108/Complete-Python-3-Bootcamp) | [Pierian-Data/Complete-Python-3-Bootcamp](https://github.com/Pierian-Data/Complete-Python-3-Bootcamp) — Udemy course files | Jupyter |

</details>

---

## Tech stack

<div align="center">

<img src="https://skillicons.dev/icons?i=py,cpp,java,js,ts,bash&theme=dark" alt="Core Languages" />
<br/>
<img src="https://skillicons.dev/icons?i=tensorflow,pytorch,sklearn,opencv,pandas&theme=dark" alt="ML Stack" />
<br/>
<img src="https://skillicons.dev/icons?i=docker,kubernetes,githubactions,linux,git,aws&theme=dark" alt="DevOps Stack" />

</div>

<details>
<summary><b>💻 Languages</b></summary>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=c%2B%2B&logoColor=white)
![Java](https://img.shields.io/badge/Java-007396?style=for-the-badge&logo=openjdk&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

</details>

<details>
<summary><b>🤖 AI / ML / GenAI</b></summary>

![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

</details>

<details>
<summary><b>☁️ DevOps & Cloud</b></summary>

![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?style=for-the-badge&logo=helm&logoColor=white)
![Argo CD](https://img.shields.io/badge/Argo_CD-EF7B4D?style=for-the-badge&logo=argo&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![Maven](https://img.shields.io/badge/Maven-C71A36?style=for-the-badge&logo=apache-maven&logoColor=white)

</details>

<details>
<summary><b>🗄️ Data & AI Infrastructure</b></summary>

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-FF4438?style=for-the-badge&logo=redis&logoColor=white)
![ClickHouse](https://img.shields.io/badge/ClickHouse-FFCC01?style=for-the-badge&logo=clickhouse&logoColor=black)
![Apache Airflow](https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Dask](https://img.shields.io/badge/Dask-FC6E6B?style=for-the-badge&logo=dask&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white)
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-000000?style=for-the-badge&logo=opentelemetry&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6B6B?style=for-the-badge)
![Langfuse](https://img.shields.io/badge/Langfuse-0A60B6?style=for-the-badge)
![RAGAS](https://img.shields.io/badge/RAGAS_Evals-222222?style=for-the-badge)
![Vector Databases](https://img.shields.io/badge/Vector_Databases-8B5CF6?style=for-the-badge)
![RAG](https://img.shields.io/badge/RAG_Pipelines-00D4AA?style=for-the-badge)

</details>

<details>
<summary><b>🌐 Web & Apps</b></summary>

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)

</details>

<details>
<summary><b>📦 Recently used & exploring</b></summary>

- **LLM stack:** Gemini 2.5 Flash · LangChain · HuggingFace · DistilBERT · Phi-3 Mini · Whisper · CLIP · Watsonx
- **Data:** Pandas · Dask · PySpark · Plotly · UMAP · t-SNE
- **NLP:** SciSpacy · TF-IDF · GloVe · K-Means · PCA
- **Cloud:** AWS EC2 · S3 · EKS · IBM Cloud
- **Exploring:** Agentic AI · Multi-modal LLMs · Advanced RAG (hybrid search, re-ranking, graph-RAG) · MLOps

</details>

---

## GitHub activity

### GitHub stats

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=atul-harsh33108&theme=tokyonight" height="200" alt="GitHub Stats" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=atul-harsh33108&theme=tokyonight" height="200" alt="Top Languages by Repo" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=atul-harsh33108&theme=tokyonight" height="200" alt="Top Languages by Commit" />

<br/><br/>

<img src="https://streak-stats.demolab.com?user=atul-harsh33108&theme=tokyonight&hide_border=true&background=0d1117&stroke=36BCF7&ring=8B5CF6&fire=36BCF7&currStreakLabel=36BCF7" alt="GitHub Streak" />

</div>

### GitHub achievements

<div align="center">
<img src="https://github-profile-trophy-ochre.vercel.app/?username=atul-harsh33108&theme=tokyonight&no-frame=true&no-bg=true&margin-w=4&row=1&column=7" alt="GitHub Trophies" />
</div>

<div align="center">

### 🐍 The snake eats my contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/atul-harsh33108/atul-harsh33108/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/atul-harsh33108/atul-harsh33108/output/github-snake.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/atul-harsh33108/atul-harsh33108/output/github-snake.svg" />
</picture>

### 🏔️ My contributions as a 3-D pixel landscape

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-view.svg" />
  <img alt="3D contribution landscape" src="profile-3d-contrib/profile-green.svg" />
</picture>

### 📈 Contribution activity

<a href="https://github.com/atul-harsh33108"><img src="assets/contribution-activity.svg" alt="Daily GitHub contributions over the last 31 days" width="100%" /></a>

</div>

---

## Dev journey

<details>
<summary>📈 How I got here (click to expand)</summary>

| Year | Milestone |
|:----:|-----------|
| 2022 | Started Python — `My_work`, `Complete-Python-3-Bootcamp` fork, competitive-programming problems |
| 2023 | Broadened to open-source tooling — `open-interpreter`, `YouTube api-samples`; first Git workflows (`Full-Commit`) |
| 2024 | DevOps focus — IBM **CI/CD**, **TDD/BDD**, **DevOps Capstone**; built React-on-EC2 deploy guides |
| 2025 | Production NLP — `movie-sentiment-app` (91.92% acc · Docker · Jenkins), RAG systems (`RAG-Chatbot-on-web-scraped-data`, `ecommerce-laptop-rag`, `Offline-MultiModal-RAG`) |
| 2026 | **IEEE-published research** 📄 (ECAI · WcCST) + GenAI platform era — `rag-mlops-platform`, `ChainChat`, `langchain_mind` |

</details>

---

## Learning and fun facts

### 📚 Currently learning / exploring
- 🤖 **Agentic AI** & tool-calling LLMs
- 🧠 Multi-modal LLMs (vision + text + audio)
- 🏗️ Advanced **RAG** architectures (hybrid search, re-ranking, graph-RAG)
- 📦 **MLOps** end-to-end: model registry → drift → canary deploys
- ⚡ CUDA kernels & GPU-accelerated inference

### 🎯 Fun facts
- 🔬 Once clustered the **entire ArXiv** paper universe with Dask in one notebook
- 🛒 Built a laptop recommender so good it knows what you want before you do
- 🐍 My contribution graph literally plays Snake (scroll up ↑)
- 📄 My offline RAG system became a **published IEEE paper** — research from a side project!
- 🐳 Everything I ship goes through Docker — my `docker run` game is strong

---

## More about me

<details>
<summary>⚡ Quick facts</summary>

- 🔭 **Recent public work** includes [Commerce Intelligence](https://github.com/atul-harsh33108/Commerce-Intelligence), [Packet Analyzer Agent](https://github.com/atul-harsh33108/Packet_analyzer_Agent), [MedBotAI HealthBot](https://github.com/atul-harsh33108/MedBotAI-HealthBot), and [ChainChat](https://github.com/atul-harsh33108/ChainChat).
- 🏗️ I build the whole stack — model training → serving → Docker → K8s → Jenkins CI/CD
- 🌱 **Learning:** Agentic AI · Multi-modal LLMs · Advanced RAG Architectures
- 👯 **Open to collaborate on:** GenAI / RAG / MLOps / DevOps projects
- 💬 **Ask me about:** RAG pipelines · LLM serving · Vector DBs · Kubernetes · CI/CD
- 🎓 **Certificates:** all in [`My-Certificate`](https://github.com/atul-harsh33108/My-Certificate)
- ⚡ **Fun fact:** every project I build ships with Docker + a CI/CD pipeline 🐳🔄

</details>

<details>
<summary><b>Terminal and Python bio</b></summary>

```text
┌───( atul@gpu-rig )──────( ~/dev/atul-harsh33108 )──────────────┐
│                                                                │
│  $ whoami                                                      │
│    → Atul Harsh · AI/ML & GenAI Engineer                       │
│  $ cat focus.txt                                               │
│    → GenAI · RAG Pipelines · LLM Apps · Agentic AI             │
│  $ ls ./research                                               │
│    → 2× IEEE conference papers 📄                              │
│  $ systemctl status atul                                       │
│    → 🤩 active · innovating · open to work                     │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

```python
class AtulHarsh:
    """AI/ML engineer turning research into production systems."""

    def __init__(self):
        self.name         = "Atul Harsh"
        self.username     = "atul-harsh33108"
        self.location     = "Gurugram, India 🇮🇳"
        self.role         = "AI/ML Engineer · GenAI & RAG Specialist"
        self.focus        = ["GenAI", "RAG Pipelines", "LLM Applications", "Agentic AI"]
        self.devops       = "Docker · Kubernetes · Helm · Terraform · Jenkins · GitHub Actions"
        self.research     = ["NLP", "Computer Vision", "Deep Learning"]
        self.publications = 2  # IEEE ECAI 2026 · IEEE WcCST 2026
        self.flagship     = "rag-mlops-platform → multi-tenant RAG SaaS: traced · costed · evaluated"
        self.exploring    = "Agentic AI · Multi-modal LLMs · Advanced RAG Architectures"
        self.open_to      = "collaborations · internships · research · open source"

    def say_hi(self):
        return "Bridging AI research and production — one commit at a time 🚀"
```

</details>

<details>
<summary><b>Self-assessed competencies</b></summary>

```
🤖  GenAI & LLM App Engineering      ████████████████████  95%
🧠  ML Model Design & Training       ████████████████████  95%
🗣️  Natural Language Processing      █████████████████████ 92%
🧩  Data Structures & Algorithms     ██████████████████░░  90%
🔍  RAG & Vector Databases           █████████████████░░░  88%
👁️  Computer Vision                  ████████████████░░░░  82%
🔄  CI/CD Pipeline Engineering       ████████████████░░░░  80%
☁️  Cloud Computing (AWS)            ███████████████░░░░░  75%
```

</details>

---

## Let’s connect

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/atul-harsh-7-0000000ah/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/atul-harsh33108)
[![Public Repos](https://badges.pufler.dev/repos/atul-harsh33108?style=for-the-badge&color=36BCF7&label=Public%20Repos&logo=github)](https://github.com/atul-harsh33108?tab=repositories)
[![Followers](https://img.shields.io/github/followers/atul-harsh33108?style=for-the-badge&color=8B5CF6&label=Followers&logo=github)](https://github.com/atul-harsh33108)
[![Profile Views](https://komarev.com/ghpvc/?username=atul-harsh33108&style=for-the-badge&color=blueviolet&label=Profile+Views)](https://github.com/atul-harsh33108)

</div>

<div align="center">

**🤝 Open to collaborations · 💬 Always happy to connect · 🌟 Keep innovating**

*“Turning data into insights and solutions — one commit at a time”* 🚀

</div>
