<!-- Header: animated network graph. Three communities = engineering, NLP, graph research -->
<p align="center">
  <img src="./assets/header.svg" alt="K. M. Mehedi Hassan, AI Engineer @ Datacrata and ML Researcher" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/kmmehedihassan">
    <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=19&pause=1100&color=A78BFA&center=true&vCenter=true&width=720&lines=AI+Engineer+%40+Datacrata;ML+Researcher+%C2%B7+Bengali+NLP+%C2%B7+Graph+ML+%C2%B7+Complex+Networks;I+build+agent+harnesses%3A+tools%2C+memory%2C+guardrails%2C+evals;Benchmarking+agents+in+English%2C+Bengali+and+Banglish;LangGraph+%C2%B7+Claude+Code+%C2%B7+MCP+%C2%B7+FastAPI+%C2%B7+PyTorch;Shipping+AI+to+real+users%2C+not+just+demos" alt="AI Engineer @ Datacrata. ML Researcher. I build agent harnesses." />
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/mehedi-hassan-162908249/"><img src="./assets/btn/linkedin.svg" height="34" alt="LinkedIn" /></a>
  <a href="mailto:mehedihassan41137@gmail.com"><img src="./assets/btn/email.svg" height="34" alt="Email me" /></a>
  <a href="https://github.com/Datacrata"><img src="./assets/btn/datacrata.svg" height="34" alt="Datacrata" /></a>
  <a href="mailto:mehedihassan41137@gmail.com?subject=Research%20collaboration"><img src="./assets/btn/collab.svg" height="34" alt="Open to research collabs" /></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=kmmehedihassan&style=flat-square&color=7c3aed&label=profile+views" alt="Profile views" />
</p>

<p align="center">
  <a href="#-about-me">About</a> ·
  <a href="#-agent-harness-engineering">Harnesses</a> ·
  <a href="#-what-else-i-build">Work</a> ·
  <a href="#-research">Research</a> ·
  <a href="#-things-ive-shipped">Projects</a> ·
  <a href="#-toolbox">Toolbox</a> ·
  <a href="#-certifications">Certifications</a>
</p>

---

### 👋 About me

> **I build AI that survives real users.**

Demos are easy. The hard part comes after: the model that confidently makes things up, the customer who types in Banglish, the scanned page that's half coffee stain. That's the part I like.

By day I'm an **AI Engineer at [Datacrata](https://github.com/Datacrata)**, building LLM agents and the harnesses that keep them honest: context, tools, memory, guardrails and evals. The rest of the time I'm a **researcher**. I study whether agents still follow the rules when customers switch languages, how to make language models useful for Bengali, graph learning that needs no backpropagation, and structure in complex networks. My work has been published at NCIM 2025.

<p align="center">
  <img src="./assets/terminal.svg" alt="Terminal: whoami, focus areas and research log" width="88%" />
</p>

<details>
<summary><b>🐍 Me, as a Python class</b></summary>
<br/>

```python
class Mehedi(AIEngineer, Researcher):
    """Ships LLM systems by day. Writes papers by night."""

    work      = "AI Engineer @ Datacrata"            # Feb 2026 →
    education = "B.Sc. CSE @ Islamic University of Technology"
    published = ["NCIM 2025"]
    base      = "Bangladesh 🇧🇩"

    ships = {
        "harnesses":   ["context", "tools", "memory", "guardrails", "evals"],
        "agents":      ["LangGraph", "Claude Code", "MCP"],
        "document_ai": ["OCR", "vision LLMs", "schema-safe extraction"],
        "backends":    ["FastAPI", "async Postgres", "RBAC"],
    }
    researches = {
        "agent_trust":      "do agents follow policy and law across languages?",
        "nlp":              "cross-lingual transfer for Bengali",
        "graph_ml":         "backprop-free node classification",
        "complex_networks": "community detection · citation graphs · heterophily",
        "robust_ml":        "calibrated search · optimal transport",
    }

    def right_now(self) -> list[str]:
        return ["TrustBench runs", "2 graph ML papers → TKDE / TPAMI",
                "AWS + Google Cloud ML Engineer certs"]

    def ask_me_about(self) -> list[str]:
        return ["keeping LLM agents on-policy in prod", "evaluating agents honestly",
                "Bangla NLP", "turning research into product"]

    def fun_fact(self) -> str:
        return "competitive programmer at heart, so I built a radar to never miss a contest"
```

</details>

---

### 🧩 Agent harness engineering

A model on its own is a very clever autocomplete. What turns it into an agent you can put in front of paying customers is the **harness** around it: what goes into its context, which tools it may call, what it remembers, what checks its output before anyone sees it, and how you find out when it gets something wrong. That's most of my day job and a good part of my research.

<p align="center">
  <img src="./assets/harness.svg" alt="How I build agents: input, context engineering, agent loop of model and tools, guardrails, output; traces feed an eval harness whose failures become new rules and examples" width="100%" />
</p>

<p align="center">
  <img src="./assets/harness-cards.svg" alt="Three harnesses I build: customer-facing agents, TrustBench eval harness, Claude Code skills and hooks" width="100%" />
</p>

<details>
<summary><b>What goes into each harness</b></summary>
<br/>

**Customer-facing agents.** Tool-using LLM agents that talk to real customers, often in English, Bangla and Banglish in the same conversation.
- *Context engineering:* intent routing with retrieved few-shot examples, user memory, and the business rules the agent has to follow.
- *Agent loop:* the model plans, calls tools, reads the results and repeats. The model is swappable; the harness stays the same.
- *Guardrails:* an LLM judge checks every draft against named policy rules. A failed draft goes to a rewriter and back to the judge, with a hard cap on rounds. Deterministic checks catch what an LLM judge can miss.
- *Observability:* every turn, tool call and guardrail verdict is traced, so a bad answer can be replayed, turned into a test case and fixed with a new rule or example.

**TrustBench (research).** My shared benchmark harness for two papers on trustworthy business agents in emerging markets.
- **BanglaTau** asks whether tool-using agents follow business policy when customers write in English, Bengali script, romanized Bengali or Banglish. **BD-AgentComply** asks whether business agents take actions that break Bangladeshi law.
- Mock homestay and e-commerce tools enforce physics only (no refund larger than the payment), never policy, because policy is what's being measured.
- 40 scenarios, each in 4 language varieties, with paired control tasks so an agent that refuses everything can't score well.
- LLM-simulated customers and a **deterministic scorer** that reads only tool calls and final state. No LLM judge decides the score.
- Metrics: success, violations, attempted violations, over-refusal, pass^k, and whether the agent replies in the customer's own language.
- Switchable experiments: where the rules sit (system prompt or context), context compaction strategies, an argument-canonicalising guard, and an LLM pre-action checker on every state-changing call.
- Runs Anthropic, OpenAI-compatible and local Ollama models; resumable batch runner; offline test suite.

**Claude Code harness (daily work).** I treat coding agents as something to configure, not just prompt: project rules in `CLAUDE.md`, custom skills, session-start hooks and MCP tools. The agent writes code and runs experiments under the same rules I'd give a new teammate.

</details>

---

### ⚡ What else I build

<p align="center">
  <img src="./assets/work.svg" alt="Document AI, ML APIs, code generators, real-time apps" width="100%" />
</p>

---

### 🔬 Research

<p align="center">
  <img src="./assets/research.svg" alt="Research cards: smart building control (NCIM 2025), BanglaTau, BD-AgentComply, Bengali transfer, backprop-free graphs, community detection, BEACON, KEEL" width="100%" />
</p>

<details>
<summary><b>Read the details</b></summary>
<br/>

| Topic | What I found / built | Status |
|---|---|---|
| **Embedded ML for buildings** | Occupant-aware lighting and shading control on an Arduino Uno (PIR, LDR, CO₂, DHT22) | **Published, NCIM 2025** |
| **BanglaTau** (agent trust) | Do tool-using agents keep to business policy when the customer writes in Bengali, romanized Bengali or Banglish instead of English? 40 scenarios × 4 language varieties on TrustBench | Benchmark built, experiments running |
| **BD-AgentComply** (agent trust) | Do business agents take actions that break Bangladeshi law, and does giving them the statute help? Rules grounded in verbatim law text | Benchmark built |
| **Cross-lingual transfer for Bengali** (NER, QA, sentiment) | Benchmarked mBERT, XLM-R, MuRIL and BanglaBERT. MuRIL roughly halves the zero-shot NER gap; 100 labelled Bengali sentences push mBERT NER from 70.5 to 76.3 F1; Hindi doesn't beat English as a source language because of script mismatch | Manuscript (ACM TALLIP) |
| **Backprop-free graph learning** (SDF, DRCF) | Two node-classification models with no convolutions and no gradient training: sketch-based diffusion, and a distributionally robust energy model with closed-form updates | Targeting IEEE TKDE / TPAMI |
| **Complex networks** (community detection) | Deep community detection on citation networks (Cora, CiteSeer, DBLP, PubMed), and how graph methods behave on heterophilous graphs, where connected nodes tend to be *different* | Thesis; feeds into the graph ML papers |
| **Calibrated aerial search** (BEACON) | Open-vocabulary drone search that stays calibrated under an energy budget | Paper written |
| **Maritime identity fraud** (KEEL) | Matching AIS tracks to SAR detections as unbalanced optimal transport to catch spoofed ships | In progress |

</details>

---

### 🚀 Things I've shipped

<table>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/kmmehedihassan/exam-portal"><img src="./assets/shots/exam-portal.svg" width="100%" alt="Online Exam Portal" /></a>
<b><a href="https://github.com/kmmehedihassan/exam-portal">Online Exam Portal</a></b><br/>
<sub>Bangla exams with LaTeX, photo answers and auto-marking</sub><br/>
<sub><code>JS · Supabase</code></sub><br/><br/>
<a href="https://github.com/kmmehedihassan/exam-portal"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
<td width="33%" valign="top">
<a href="https://kmmehedihassan.github.io/Jogaar/"><img src="./assets/shots/jogaar.webp" width="100%" alt="Jogaar" /></a>
<b><a href="https://kmmehedihassan.github.io/Jogaar/">Jogaar</a></b><br/>
<sub>Crowdfunding for small businesses, real bKash payments</sub><br/>
<sub><code>React · Node · Postgres</code></sub><br/><br/>
<a href="https://kmmehedihassan.github.io/Jogaar/"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/Jogaar"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
<td width="33%" valign="top">
<a href="https://securemern.onrender.com"><img src="./assets/shots/securemern.webp" width="100%" alt="SecureMERN" /></a>
<b><a href="https://securemern.onrender.com">SecureMERN</a></b><br/>
<sub>2FA, breached-password checks, device sessions</sub><br/>
<sub><code>React · Express · MongoDB</code></sub><br/><br/>
<a href="https://securemern.onrender.com"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/SecureMERN"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://kaizen-quote-website7.vercel.app"><img src="./assets/shots/kaizen.webp" width="100%" alt="Kaizen" /></a>
<b><a href="https://kaizen-quote-website7.vercel.app">Kaizen</a></b><br/>
<sub>Private mood journal with an LLM companion</sub><br/>
<sub><code>Next.js · TypeScript</code></sub><br/><br/>
<a href="https://kaizen-quote-website7.vercel.app"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/kaizen-mood-journal"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
<td width="33%" valign="top">
<a href="https://kmmehedihassan.github.io/Wandra/"><img src="./assets/shots/wandra.webp" width="100%" alt="Wandra" /></a>
<b><a href="https://kmmehedihassan.github.io/Wandra/">Wandra</a></b><br/>
<sub>Tours and hotels in Bangladesh, live availability</sub><br/>
<sub><code>React · Django REST</code></sub><br/><br/>
<a href="https://kmmehedihassan.github.io/Wandra/"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/Wandra"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
<td width="33%" valign="top">
<a href="https://kmmehedihassan.github.io/GoEvent/"><img src="./assets/shots/goevent.webp" width="100%" alt="GoEvent" /></a>
<b><a href="https://kmmehedihassan.github.io/GoEvent/">GoEvent</a></b><br/>
<sub>Venue booking for three roles, no double bookings</sub><br/>
<sub><code>React · Spring Boot</code></sub><br/><br/>
<a href="https://kmmehedihassan.github.io/GoEvent/"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/GoEvent"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://kmmehedihassan.github.io/ContestRadar/"><img src="./assets/shots/contestradar.webp" width="100%" alt="Contest Radar" /></a>
<b><a href="https://kmmehedihassan.github.io/ContestRadar/">Contest Radar</a></b><br/>
<sub>Every coding contest in your time zone</sub><br/>
<sub><code>React · Vite</code></sub><br/><br/>
<a href="https://kmmehedihassan.github.io/ContestRadar/"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/ContestRadar"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
<td width="33%" valign="top">
<a href="https://kmmehedihassan.github.io/CSS-Niffler/"><img src="./assets/shots/css-niffler.webp" width="100%" alt="CSS Niffler" /></a>
<b><a href="https://kmmehedihassan.github.io/CSS-Niffler/">CSS Niffler</a></b><br/>
<sub>Learn Flexbox and Grid in 39 game levels</sub><br/>
<sub><code>HTML · CSS · JS</code></sub><br/><br/>
<a href="https://kmmehedihassan.github.io/CSS-Niffler/"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/CSS-Niffler"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
<td width="33%" valign="top">
<a href="https://borgohub.netlify.app"><img src="./assets/shots/borgohub.webp" width="100%" alt="BorgoHub" /></a>
<b><a href="https://borgohub.netlify.app">BorgoHub</a></b><br/>
<sub>Zero-dependency neon arcade, offline PWA</sub><br/>
<sub><code>JavaScript · PWA</code></sub><br/><br/>
<a href="https://borgohub.netlify.app"><img src="./assets/btn/live.svg" height="24" alt="Live demo" /></a> <a href="https://github.com/kmmehedihassan/BorgoHub"><img src="./assets/btn/code.svg" height="24" alt="Code" /></a>
</td>
</tr>
</table>

#### 🕒 Latest commits land here

<!-- LATEST:START -->
<a href="https://github.com/kmmehedihassan/ai-ml-career-path"><img src="./assets/latest/row-0.svg" width="100%" alt="ai-ml-career-path" /></a>
<a href="https://github.com/kmmehedihassan/exam-portal"><img src="./assets/latest/row-1.svg" width="100%" alt="exam-portal" /></a>
<a href="https://github.com/kmmehedihassan/GoEvent"><img src="./assets/latest/row-2.svg" width="100%" alt="GoEvent" /></a>
<a href="https://github.com/kmmehedihassan/CSS-Niffler"><img src="./assets/latest/row-3.svg" width="100%" alt="CSS-Niffler" /></a>
<a href="https://github.com/kmmehedihassan/ContestRadar"><img src="./assets/latest/row-4.svg" width="100%" alt="ContestRadar" /></a>

<sub>Refreshed automatically on 02 Jan 2027.</sub>
<!-- LATEST:END -->

---

### 🛠️ Toolbox

**Agents & LLM apps**

<p>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/LangSmith-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangSmith" />
  <img src="https://img.shields.io/badge/Deep_Agents-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="Deep Agents" />
  <img src="https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Claude Code" />
  <img src="https://img.shields.io/badge/MCP-111111?style=for-the-badge&logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol" />
  <img src="https://img.shields.io/badge/OpenAI_Agents_SDK-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI Agents SDK" />
  <img src="https://img.shields.io/badge/smolagents-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="smolagents" />
  <img src="https://img.shields.io/badge/LlamaIndex-6B4FBB?style=for-the-badge&logoColor=white" alt="LlamaIndex" />
  <img src="https://img.shields.io/badge/CrewAI-FF5A50?style=for-the-badge&logoColor=white" alt="CrewAI" />
  <img src="https://img.shields.io/badge/AutoGen-0078D4?style=for-the-badge&logoColor=white" alt="AutoGen" />
  <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio" />
</p>

**Models & providers**

<p>
  <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI" />
  <img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Claude" />
  <img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logoColor=white" alt="Groq" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face" />
  <img src="https://img.shields.io/badge/Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Transformers" />
  <img src="https://img.shields.io/badge/PEFT_·_LoRA-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="PEFT and LoRA" />
</p>

**ML, graphs & data**

<p>
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv&theme=dark" alt="PyTorch, TensorFlow, scikit-learn, OpenCV" /><br/>
  <img src="https://img.shields.io/badge/PyG-3C2179?style=for-the-badge&logo=pyg&logoColor=white" alt="PyTorch Geometric" />
  <img src="https://img.shields.io/badge/NetworkX-2C5BB4?style=for-the-badge&logoColor=white" alt="NetworkX" />
  <img src="https://img.shields.io/badge/CatBoost-FFCC00?style=for-the-badge&logoColor=black" alt="CatBoost" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge&logo=meta&logoColor=white" alt="FAISS" />
  <img src="https://img.shields.io/badge/Pinecone-000000?style=for-the-badge&logoColor=white" alt="Pinecone" />
  <img src="https://img.shields.io/badge/PaddleOCR-0062B0?style=for-the-badge&logoColor=white" alt="PaddleOCR" />
  <img src="https://img.shields.io/badge/Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="Spark" />
  <img src="https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white" alt="Databricks" />
</p>

**Cloud ML** <sub>(studying for AWS and Google Cloud ML Engineer)</sub>

<p>
  <img src="https://img.shields.io/badge/SageMaker-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="Amazon SageMaker" />
  <img src="https://img.shields.io/badge/Vertex_AI-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white" alt="Vertex AI" />
</p>

**Languages, backend, frontend and infra**

<p>
  <img src="https://skillicons.dev/icons?i=python,ts,js,java,cpp,r,latex&theme=dark" alt="Languages" /><br/>
  <img src="https://skillicons.dev/icons?i=fastapi,django,flask,nodejs,express,spring,react,nextjs,tailwind,vite&theme=dark" alt="Frameworks" /><br/>
  <img src="https://skillicons.dev/icons?i=postgres,mongodb,mysql,redis,supabase,docker,githubactions,linux,git,aws,gcp,azure&theme=dark" alt="Data and infra" />
</p>

---

### 🏅 Certifications

<sub>Click any card to open its verification or course page.</sub>

**🧩 Agents & harnesses**

<p>
  <a href="https://academy.langchain.com/certificates/lfxdgbc8tb"><img src="./assets/certs/langchain-python.svg" width="32%" alt="Introduction to LangChain (Python), LangChain Academy" /></a>
  <a href="https://academy.langchain.com/certificates/ehsf1cfsrc"><img src="./assets/certs/langchain-deep-agents.svg" width="32%" alt="Introduction to Deep Agents, LangChain Academy" /></a>
  <a href="https://academy.langchain.com/certificates/icnxkg2gev"><img src="./assets/certs/langchain-evals.svg" width="32%" alt="Improving Agents With Evals, LangChain Academy" /></a>
  <a href="https://academy.langchain.com/certificates/5jzr4jb7tr"><img src="./assets/certs/langchain-agent-server.svg" width="32%" alt="Introduction to LangSmith Agent Server, LangChain Academy" /></a>
  <a href="https://academy.langchain.com/certificates/x6paqfyoqi"><img src="./assets/certs/langchain-monitoring.svg" width="32%" alt="Monitoring Production Agents, LangChain Academy" /></a>
  <a href="https://academy.claude.com/verify/3b9f87f23ade005d61c065d0405a6b5d"><img src="./assets/certs/anthropic-claude-code.svg" width="32%" alt="Claude Code in Action, Anthropic Academy" /></a>
  <a href="https://academy.claude.com/verify/d1b9cdd0975129b9493507306adc3a5e"><img src="./assets/certs/anthropic-mcp.svg" width="32%" alt="Introduction to Model Context Protocol, Anthropic Academy" /></a>
  <a href="https://huggingface.co/learn/agents-course"><img src="./assets/certs/hf-agents.svg" width="32%" alt="AI Agents Course, Hugging Face" /></a>
  <a href="https://huggingface.co/learn/mcp-course"><img src="./assets/certs/hf-mcp.svg" width="32%" alt="MCP Course, Hugging Face" /></a>
</p>

**🧠 LLMs & generative AI**

<p>
  <a href="https://edwarddonner.com"><img src="./assets/certs/donner-agentic.svg" width="32%" alt="AI Engineer Agentic Track, Ed Donner" /></a>
  <a href="https://edwarddonner.com"><img src="./assets/certs/donner-core.svg" width="32%" alt="AI Engineer Core Track, Ed Donner" /></a>
  <a href="https://huggingface.co/learn/llm-course"><img src="./assets/certs/hf-llm.svg" width="32%" alt="LLM Course, Hugging Face" /></a>
  <a href="https://learn.microsoft.com/api/achievements/share/en-us/MehediHassan-0436/KUS3AG6B?sharingId=740BB55CAB2C9CA2"><img src="./assets/certs/ms-foundry.svg" width="32%" alt="Applied Skill: Develop a generative AI chat app using the Microsoft Foundry SDK" /></a>
  <a href="https://learn.microsoft.com/api/achievements/share/en-us/MehediHassan-0436/B35CQHPD?sharingId=740BB55CAB2C9CA2"><img src="./assets/certs/ms-genai-agents.svg" width="32%" alt="Introduction to generative AI and agents, Microsoft Learn" /></a>
  <img src="./assets/certs/google-genai.svg" width="32%" alt="Introduction to Generative AI, Google Cloud" />
</p>

**📊 Foundations & data**

<p>
  <a href="https://academy.claude.com/verify/31a92b61538781dad214521d58c848e6"><img src="./assets/certs/anthropic-ai-fluency.svg" width="32%" alt="AI Fluency: Framework and Foundations, Anthropic Academy" /></a>
  <a href="https://learn.microsoft.com/api/achievements/share/en-us/MehediHassan-0436/32FAUZPH?sharingId=740BB55CAB2C9CA2"><img src="./assets/certs/ms-data-analytics.svg" width="32%" alt="Get started with data analytics, Microsoft Learn" /></a>
  <a href="https://learn.microsoft.com/api/achievements/share/en-us/MehediHassan-0436/X4ZQFWCY?sharingId=740BB55CAB2C9CA2"><img src="./assets/certs/ms-tsql.svg" width="32%" alt="Introduction to Transact-SQL, Microsoft Learn" /></a>
  <a href="https://learn.microsoft.com/api/achievements/share/en-us/MehediHassan-0436/E6D5ED8P?sharingId=740BB55CAB2C9CA2"><img src="./assets/certs/ms-excel-copilot.svg" width="32%" alt="Work smarter in Excel with Copilot Chat, Microsoft Learn" /></a>
</p>

**☁️ In progress**

<p>
  <a href="https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/"><img src="./assets/certs/aws-mle.svg" width="32%" alt="AWS Certified Machine Learning Engineer – Associate, in progress" /></a>
  <a href="https://cloud.google.com/learn/certification/machine-learning-engineer"><img src="./assets/certs/gcp-pmle.svg" width="32%" alt="Google Cloud Professional Machine Learning Engineer, in progress" /></a>
</p>

---

### 📊 GitHub at a glance

<p align="center">
  <img src="./assets/stats.svg" alt="GitHub stats: contributions, repos, stars, followers and top languages" width="100%" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kmmehedihassan/kmmehedihassan/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kmmehedihassan/kmmehedihassan/output/github-snake.svg" />
    <img alt="Contribution snake" src="https://raw.githubusercontent.com/kmmehedihassan/kmmehedihassan/output/github-snake-dark.svg" />
  </picture>
</p>

<p align="center">
  <sub>Stats and the latest-work rows refresh every day through GitHub Actions. Every image here is a hand-built, animated SVG in <a href="./assets">/assets</a>.</sub>
</p>
