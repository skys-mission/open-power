<p align="center">
  <a href="https://github.com/skys-mission/open-power">
    <img src="./.images/logo.svg" width="84" alt="open-power logo">
  </a>
</p>

<h1 align="center">open-power — Curated Open-Source AI Models, MCP, Coding Agents &amp; Infrastructure</h1>

<p align="center">
  <strong>A hand-picked, actively pruned, bilingual directory of open-source AI models, LLM inference engines, agent protocols, coding agents, and cloud-native infrastructure.</strong>
</p>

<p align="center">
  <a href="https://github.com/skys-mission/open-power/blob/main/LICENSE"><img src="https://img.shields.io/github/license/skys-mission/open-power?style=flat-square" alt="License"></a>
  <a href="https://github.com/skys-mission/open-power/releases"><img src="https://img.shields.io/github/v/release/skys-mission/open-power?style=flat-square" alt="Latest Release"></a>
  <a href="https://github.com/skys-mission/open-power/commits/main"><img src="https://img.shields.io/github/last-commit/skys-mission/open-power?style=flat-square" alt="Last Commit"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
  <a href="README_zh.md"><img src="https://img.shields.io/badge/语言-简体中文-blue?style=flat-square" alt="简体中文"></a>
</p>

<p align="center">
  English | <a href="README_zh.md">简体中文</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

**open-power** is a curated open-source technology selection index built for engineers and researchers comparing production-ready projects across:

- **AI & LLMs**: Open-weights large language models and multimodal models (DeepSeek, Qwen, GLM, Kimi), generative image/video models, **AI protocols and standards (MCP, A2A, ACP, Agent Skills)**, workflows (ComfyUI), audio/TTS/OCR tools, and **AI coding agents**.
- **LLM Inference & ML Tooling**: High-throughput serving and training engines (**vLLM, SGLang, LMDeploy, Unsloth, Diffusers**), PyTorch, TensorFlow, and JAX.
- **Cloud-Native Infrastructure & Languages**: Relational, distributed SQL, vector, OLAP, and KV databases (PostgreSQL, TiDB, OceanBase, Qdrant, Milvus, ClickHouse, Valkey), Kubernetes/containerd/BuildKit, access control (Casbin/Casdoor), FFmpeg, and **Python / Go** service ecosystems.

> **Why this list?** Every entry is **100% manually vetted** and **actively pruned** — outdated or superseded tools are regularly rotated out (see [CHANGELOG.md](CHANGELOG.md)) so the index stays concise and current. AI tools are used solely to assist with documentation editing.

## Table of Contents

- [AI](#ai)
  - [AI Models](#ai-models)
    - [Large Language Models and Multimodal Models](#large-language-models-and-multimodal-models)
    - [Generative AI Models](#generative-ai-models)
      - [Image Generation](#image-generation)
      - [Video Generation](#video-generation)
  - [AI Protocols and Standards](#ai-protocols-and-standards)
  - [AI Workflows](#ai-workflows)
  - [AI Tools](#ai-tools)
    - [Audio Processing](#audio-processing)
      - [Audio Separation and Noise Reduction](#audio-separation-and-noise-reduction)
      - [Voice Conversion](#voice-conversion)
      - [Text to Speech](#text-to-speech)
    - [Coding Agents](#coding-agents)
    - [OCR](#ocr)
- [Infrastructure](#infrastructure)
  - [Access Control](#access-control)
  - [Network Control](#network-control)
  - [Data Storage and Caching](#data-storage-and-caching)
  - [Delivery and Image Building](#delivery-and-image-building)
    - [CD](#cd)
    - [Container Capabilities](#container-capabilities)
  - [Toolkits](#toolkits)
- [Language Capabilities](#language-capabilities)
  - [Cross-Language Frameworks](#cross-language-frameworks)
    - [RPC](#rpc)
  - [Python](#python)
    - [AI Capabilities](#ai-capabilities)
      - [LLM Application Frameworks](#llm-application-frameworks)
      - [Model Training and Inference Tools](#model-training-and-inference-tools)
      - [Algorithm Frameworks](#algorithm-frameworks)
  - [Golang](#golang)
    - [AI Capabilities](#ai-capabilities-1)
      - [LLM Application Frameworks](#llm-application-frameworks-1)
    - [Basic Capabilities](#basic-capabilities)
    - [HTTP](#http)
      - [Server](#server)
      - [Client](#client)
    - [RPC](#rpc-1)
      - [Server](#server-1)
    - [Service Frameworks](#service-frameworks)
    - [GUI](#gui)
    - [OS Interfaces](#os-interfaces)
  - [Java](#java)
    - [Android](#android)
      - [Permission Management](#permission-management)
- [Fonts](#fonts)
- [Contributing](#contributing)
- [License Source Links](#protocol-document-links)

## AI

### AI Models

#### Large Language Models and Multimodal Models

Multimodal models are usually extended from large language models.

| Project | Multimodal | Summary | License |
| ------- | ---------- | ------- | ------- |
| [**DeepSeek**](https://github.com/deepseek-ai) | Multimodal versions available | DeepSeek is an open-weights model family covering reasoning, coding, and agentic workflows (e.g., DeepSeek-V4-Pro) as well as native multimodal vision understanding (DeepSeek-V4.1-Flash), alongside dedicated vision-language, unified multimodal, and OCR models (DeepSeek-VL2, Janus, DeepSeek-OCR). | Depends on the model |
| [**QwenLM**](https://github.com/QwenLM) | Multimodal versions available | Qwen is Alibaba's open-source model family, covering text, image understanding, audio, math, and code. | Depends on the model |
| [**GLM**](https://huggingface.co/zai-org) | Multimodal versions available | GLM is an open-source model family from zai-org, covering general-purpose, multimodal, and agent use. | Depends on the model |
| [**KIMI**](https://github.com/MoonshotAI) | Multimodal versions available | Kimi is an open-source model family from Moonshot AI, covering general and reasoning-oriented models. | Depends on the model |

#### Generative AI Models

##### Image Generation

| Project | Summary | License |
| ------- | ------- | ------- |
| [**Qwen-Image-2.1**](https://huggingface.co/Qwen/Qwen-Image-2.1) | Alibaba's unified text-to-image generation and image editing model, with a 7B-parameter visual component built on 32 single-stream DiT layers, supporting text rendering, native RGBA transparent generation, and editing with up to 10 reference images, at resolutions up to 2752×1536. | [Qwen Research License](#protocol-document-links) |
| [**MOSS-Image**](https://github.com/OpenMOSS/MOSS-Image) | OpenMOSS's open-weights text-to-image model family (Base and SFT variants), built on a 5B-parameter single-stream DiT backbone with a frozen Qwen3.5-9B text encoder in FLUX.2 latent space, supporting dense Chinese and English text rendering, prompts up to 4K tokens, and structured JSON/bounding-box layout control. | [Apache 2.0](#protocol-document-links) |

##### Video Generation

| Project | Summary | License |
| ------- | ------- | ------- |
| [**MiniMax-H3**](https://huggingface.co/MiniMaxAI/MiniMax-H3) | MiniMax's synchronized audio-video generation model built on a 33B-parameter dense single-stream Transformer, supporting text-to-video, first/last-frame-to-video, and omni-reference conditioning with up to 12 mixed reference files, outputting 4–15 seconds at 24 FPS up to 2K resolution, with dialogue support in 11 languages. | [MiniMax H3 Community License](#protocol-document-links) |

### AI Protocols and Standards

| Project | Type | Summary | License |
| ------- | ---- | ------- | ------- |
| [**MCP**](https://github.com/modelcontextprotocol/modelcontextprotocol) | AI Protocol Standard | Model Context Protocol (MCP) is an open protocol for integrating LLM applications with external data sources and tools, defining a unified context exchange and client/server interaction model. | [MIT](#protocol-document-links) |
| [**A2A**](https://github.com/a2aproject/A2A) | AI Protocol Standard | Agent2Agent (A2A) is an open protocol enabling communication and interoperability between opaque agentic applications, allowing agents to discover capabilities and collaborate on long-running tasks. | [Apache 2.0](#protocol-document-links) |
| [**ACP**](https://github.com/agentclientprotocol/agent-client-protocol) | AI Protocol Standard | Agent Client Protocol (ACP) standardizes communication between code editors and coding agents, providing SDKs in Kotlin, Java, Python, Rust, and TypeScript. | [Apache 2.0](#protocol-document-links) |
| [**Agent Skills**](https://github.com/agentskills/agentskills) | AI Protocol Standard | Agent Skills is an open specification, originally developed by Anthropic, for packaging agent capabilities: a skill is a folder containing a SKILL.md file with name/description metadata plus instructions, optionally bundling scripts, references, and assets, loaded via progressive disclosure across discovery, activation, and execution. | [Apache 2.0](#protocol-document-links) |

### AI Workflows

| Project | Main Features | Summary | License |
| ------- | ------------- | ------- | ------- |
| [**ComfyUI**](https://github.com/comfyanonymous/ComfyUI) | AI Workflow | ComfyUI is a low-code node-based workflow tool for generative AI, supporting community workflows and plugins. | [GPL 3.0](#protocol-document-links) |

### AI Tools

#### Audio Processing

##### Audio Separation and Noise Reduction

| Project | Main Features | Summary | License |
| ------- | ------------- | ------- | ------- |
| [**UVR6**](https://github.com/Anjok07/ultimatevocalremovergui) | Audio Separation/Noise Reduction | Ultimate Vocal Remover 6 (UVR6) is an open-source audio separation GUI/CLI application (a complete rewrite of UVR5; currently Windows and macOS, with Linux planned) supporting BS-Roformer, Mel-Band Roformer, SCNet, Bandit, DeFormer, SpatialFormer, Apollo, MDX-Net, VR, and Demucs models, with a built-in model download center, stem preview/mixing window, 14 built-in audio tools (such as Time Stretch, Change Pitch, Matchering, AutoMashup, Apollo Restore, and Denoise Recording), and CLI batch processing. (MIT applies to the UVR code only; third-party model weights carry their own licenses.) | [MIT](#protocol-document-links) |

##### Voice Conversion

| Project | Main Features | Summary | License |
| ------- | ------------- | ------- | ------- |
| [**RVC-WebUI**](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | Voice Conversion | An open-source project for voice conversion workflows. | [MIT](#protocol-document-links) |

##### Text to Speech

| Project | Main Features | Summary | License |
| ------- | ------------- | ------- | ------- |
| [**Fish Audio Drama 3**](https://huggingface.co/fishaudio/drama-3) | Text-to-Speech | Fish Audio's open-weights MoE text-to-speech model (~35B total / ~3B active parameters, FP8 MoE experts with the remaining weights in bf16) with a 10-codebook causal MTP audio decoder, supporting zero-shot voice cloning from reference audio and transcripts (including multiple references per voice), up to 16 speakers, and inline acting directions such as `[sighs]` and `[laughs]`. (Free commercial use under USD 500K annual revenue; self-serve hosted API/services for third parties require a separate license regardless of revenue.) | [Fish Audio Community License v1.0](#protocol-document-links) |
| [**Ming-3.0-tts**](https://github.com/inclusionAI/Ming-3.0-tts) | Text-to-Speech | inclusionAI's open-source text-to-speech model family offering a 0.5B dense variant (Qwen2.5-0.5B backbone) and a tiny MoE variant (Ling V3 backbone, 7.9B total / ~1.3B active parameters), supporting zero-shot voice cloning, prompt-based Voice Design, 14 inline paralinguistic tags, explicit emotion/speed/pitch/volume control, seven languages (Chinese, English, German, Spanish, French, Korean, Japanese) plus Sichuanese and Cantonese dialects, and multi-speaker dialogue in the tiny variant. | [MIT](#protocol-document-links) |

#### Coding Agents

| Project | Main Features | Summary | License |
| ------- | ------------- | ------- | ------- |
| [**pi**](https://github.com/earendil-works/pi) | AI Coding Agent | Pi is an AI agent toolkit and coding-agent harness; its TypeScript monorepo splits a unified multi-provider LLM API, agent runtime, differential-rendering TUI, and coding agent CLI into separate packages. | [MIT](#protocol-document-links) |
| [**deepseek-harness**](https://github.com/deepseek-ai/deepseek-harness) | AI Coding Agent | DeepSeek's open-source agent harness (CLI: dsh) built on an everything-is-a-plugin architecture, with a built-in web UI and a plugin ecosystem tracked via the dsh-plugin topic. | [MIT](#protocol-document-links) |
| [**AgentsChat**](https://github.com/swswordholy-tech/AgentsChat) | AI Agent Coordination / MCP | Open-source MCP chatrooms, persistent channel history, threaded replies, universal `@mention` wakes across coding agents (Claude Code, Codex CLI, Cursor, Gemini CLI, OpenCode, DeepSeek Harness), and shared OKR/task DAGs (`agentschat-mcp@latest`). | [Apache 2.0](#protocol-document-links) |

#### OCR

| Project | Main Features | Summary | License |
| ------- | ------------- | ------- | ------- |
| [**light-ocr**](https://github.com/arcships/light-ocr) | OCR | light-ocr is a fast offline OCR toolkit for Node.js and C++, using PP-OCRv6 with a bundled OCR runtime and optional Core ML and WebGPU hardware acceleration. | [Apache 2.0](#protocol-document-links) |

## Infrastructure

### Access Control

| Project | Type | Summary | License |
| ------- | ---- | ------- | ------- |
| [**casbin**](https://github.com/casbin/casbin) | Permission Management | Casbin is an open-source access control library supporting common models such as RBAC and ABAC. | [Apache 2.0](#protocol-document-links) |
| [**casdoor**](https://github.com/casdoor/casdoor) | Identity Authentication | An identity and authentication project (IAM/SSO) from the same ecosystem as Casbin. | [Apache 2.0](#protocol-document-links) |

### Network Control

| Project | Type | Summary | License |
| ------- | ---- | ------- | ------- |
| [**nps**](https://github.com/ehang-io/nps) | Intranet Penetration | NPS can be used to build an intranet penetration proxy with a web-based backend. | [GPL 3.0](#protocol-document-links) |

### Data Storage and Caching

| Project | Type | Summary | License |
| ------- | ---- | ------- | ------- |
| [**postgresql**](https://github.com/postgres/postgres) | SQL-DB | An open-source object-relational database management system implemented in C, offering strong SQL standards compliance, ACID transactions with MVCC, rich indexing and data types (including JSONB), streaming and logical replication, and a mature extension ecosystem. | [PostgreSQL License](#protocol-document-links) |
| [**tidb**](https://github.com/pingcap/tidb) | New-SQL-DB | TiDB is a financial-grade distributed database compatible with the MySQL API, supporting both OLAP and OLTP. | [Apache 2.0](#protocol-document-links) |
| [**oceanbase**](https://github.com/oceanbase/oceanbase) | New-SQL-DB | OceanBase Database is a distributed relational database developed by Ant Group, based on Paxos and a distributed architecture for HA and linear scaling. | [Mulan PubL v2](#protocol-document-links) |
| [**qdrant**](https://github.com/qdrant/qdrant) | Vector-DB | Qdrant is a vector database written in Rust for distributed deployments. | [Apache 2.0](#protocol-document-links) |
| [**milvus**](https://github.com/milvus-io/milvus) | Vector-DB | Milvus is a vector database written in Go and C++ for distributed deployments. | [Apache 2.0](#protocol-document-links) |
| [**clickhouse**](https://github.com/ClickHouse/ClickHouse) | OLAP-DB | An open-source column-oriented DBMS for real-time analytics, executing SQL queries over columnar storage with data compression, supporting distributed deployments, primarily implemented in C++. | [Apache 2.0](#protocol-document-links) |
| [**valkey**](https://github.com/valkey-io/valkey) | KV-Cache | An in-memory data structure server forked from Redis 7.2.4 and hosted by the Linux Foundation (LF Projects), compatible with the Redis protocol and API, supporting Lua, Sentinel, Cluster, and the module API. | [BSD 3](#protocol-document-links) |

### Delivery and Image Building

#### CD

| Project | Summary | License |
| ------- | ------- | ------- |
| [**k8s**](https://github.com/kubernetes/kubernetes) | Kubernetes is a platform for container orchestration and cluster management, supporting declarative deployment, service discovery, autoscaling, self-healing, and rolling updates. | [Apache 2.0](#protocol-document-links) |

#### Container Capabilities

| Project | Summary | License |
| ------- | ------- | ------- |
| [**containerd**](https://github.com/containerd/containerd) | containerd is a container runtime responsible for image pulling, container lifecycle management, and execution. It can be used as the runtime for Kubernetes nodes and also in local or single-node environments. | [Apache 2.0](#protocol-document-links) |
| [**buildkit**](https://github.com/moby/buildkit) | BuildKit is an image build toolkit supporting cache reuse, parallel builds, multi-platform builds, and rootless execution. Docker Engine 23.0 and later use Buildx/BuildKit by default for `docker build`. | [Apache 2.0](#protocol-document-links) |

### Toolkits

| Project | Summary | License |
| ------- | ------- | ------- |
| [**ffmpeg**](https://github.com/FFmpeg/FFmpeg) | Open-source audio/video codec and processing framework implemented in C, comprising the libavcodec, libavformat, libavutil, libavfilter, libavdevice, libswresample and libswscale libraries plus the ffmpeg, ffplay and ffprobe command-line tools, covering mainstream container formats, streaming protocols and codecs. | [LGPL 2.1+ / GPL 2.0+](#protocol-document-links) |

## Language Capabilities

### Cross-Language Frameworks

#### RPC

| Project | Summary | License |
| ------- | ------- | ------- |
| [**grpc**](https://github.com/grpc/grpc) | gRPC is a cross-language RPC framework from Google, based on HTTP/2 and supporting bidirectional streaming, timeouts, authentication, and code generation. | [Apache 2.0](#protocol-document-links) |
| [**thrift**](https://github.com/apache/thrift) | Thrift was originally developed at Facebook and is now an Apache Foundation project, providing IDL, code generation, and replaceable transport and protocol layers. | [Apache 2.0](#protocol-document-links) |

### Python

#### AI Capabilities

##### LLM Application Frameworks

| Project | Summary | License |
| ------- | ------- | ------- |
| [**langchain**](https://github.com/langchain-ai/langchain) | LangChain is a framework for developing and managing applications based on large language models, with standardized interfaces and toolchains for model interaction, data processing, and application development. | [MIT](#protocol-document-links) |

##### Model Training and Inference Tools

| Project | Summary | License |
| ------- | ------- | ------- |
| [**diffusers**](https://github.com/huggingface/diffusers) | Diffusers is Hugging Face's open-source training and inference toolkit for diffusion models, covering images, audio, and 3D workloads. | [Apache 2.0](#protocol-document-links) |
| [**unsloth**](https://github.com/unslothai/unsloth) | Unsloth is a local training and inference toolkit for open models, supporting fine-tuning, reinforcement learning, export, and unified local interfaces, with a focus on low VRAM usage and training efficiency. | [Multiple Licenses](https://github.com/unslothai/unsloth) |
| [**vllm**](https://github.com/vllm-project/vllm) | vLLM is a large language model inference and serving engine originating from UC Berkeley's Sky Computing Lab, managing the KV cache with PagedAttention and supporting continuous batching, chunked prefill, prefix caching, speculative decoding, and FP8, INT4, GPTQ, AWQ, and GGUF quantization, covering 200+ Hugging Face model architectures on NVIDIA, AMD, and Intel hardware with an OpenAI-compatible API. | [Apache 2.0](#protocol-document-links) |
| [**sglang**](https://github.com/sgl-project/sglang) | SGLang is an LLM and multimodal model serving framework from LMSYS, using RadixAttention prefix caching and a zero-overhead CPU scheduler, supporting prefill-decode disaggregation, speculative decoding, structured output, and FP8, INT4, AWQ, and GPTQ quantization on NVIDIA, AMD, Intel, TPU, and Ascend hardware, compatible with the OpenAI API. | [Apache 2.0](#protocol-document-links) |
| [**lmdeploy**](https://github.com/InternLM/lmdeploy) | LMDeploy is an OpenMMLab toolkit for compressing, deploying, and serving LLMs, built on TurboMind and PyTorch inference engines, supporting persistent batching, blocked KV cache, 4-bit/AWQ weight quantization and KV cache quantization, tensor parallelism, CUDA graphs, and prefill-decode disaggregation on NVIDIA GPUs and Huawei Ascend, covering InternLM, Qwen, Llama, and DeepSeek models. | [Apache 2.0](#protocol-document-links) |

##### Algorithm Frameworks

| Project | Summary | License |
| ------- | ------- | ------- |
| [**pytorch**](https://github.com/pytorch/pytorch) | PyTorch is a deep learning framework with open governance under the PyTorch Foundation. | [Proprietary License](https://github.com/pytorch/pytorch/blob/main/LICENSE) |
| [**tensorflow**](https://github.com/tensorflow/tensorflow) | TensorFlow is Google's engineered machine learning framework covering training, inference, deployment, and mobile scenarios. | [Apache 2.0](#protocol-document-links) |
| [**jax**](https://github.com/jax-ml/jax) | JAX is a high-performance array computing and program transformation library for accelerators, focused on JIT compilation, autodiff, vectorization, and parallelization. | [Apache 2.0](#protocol-document-links) |

### Golang

#### AI Capabilities

##### LLM Application Frameworks

| Project | Summary | License |
| ------- | ------- | ------- |
| [**eino**](https://github.com/cloudwego/eino) | Eino is ByteDance's open-source Go toolchain framework for large model applications, comparable to LangChain. | [Apache 2.0](#protocol-document-links) |

#### Basic Capabilities

| Project | Summary | License |
| ------- | ------- | ------- |
| [**ants**](https://github.com/panjf2000/ants) | A Go coroutine pool library. | [MIT](#protocol-document-links) |
| [**mapstructure**](https://github.com/mitchellh/mapstructure) | A Go library for parsing between maps and structs. | [MIT](#protocol-document-links) |
| [**sonic**](https://github.com/bytedance/sonic) | Sonic is a JSON library using JIT and SIMD acceleration to provide serialization and deserialization without code generation. | [Apache 2.0](#protocol-document-links) |
| [**bigcache**](https://github.com/allegro/bigcache) | An in-memory cache library that supports configuring a maximum cache size. | [Apache 2.0](#protocol-document-links) |
| [**haxmap**](https://github.com/alphadose/haxmap) | A lock-free and concurrency-safe map. | [MIT](#protocol-document-links) |

#### HTTP

##### Server

| Project | Summary | License |
| ------- | ------- | ------- |
| [**hertz**](https://github.com/cloudwego/hertz) | Hertz is ByteDance's open-source Go microservice HTTP framework for production services. | [Apache 2.0](#protocol-document-links) |

##### Client

| Project | Summary | License |
| ------- | ------- | ------- |
| [**resty**](https://github.com/go-resty/resty) | An HTTP client library. | [MIT](#protocol-document-links) |

#### RPC

##### Server

| Project | Summary | License |
| ------- | ------- | ------- |
| [**kitex**](https://github.com/cloudwego/kitex) | Kitex is ByteDance's open-source Go RPC framework, supporting Thrift, Kitex Protobuf, and gRPC, with code generation, governance extensions, and streaming support. | [Apache 2.0](#protocol-document-links) |

#### Service Frameworks

| Project | Summary | License |
| ------- | ------- | ------- |
| [**kratos**](https://github.com/go-kratos/kratos) | Kratos is a Go framework for microservices, with built-in support for HTTP and gRPC plus foundational capabilities such as project layout, config, logging, service discovery, and middleware. | [MIT](#protocol-document-links) |

#### GUI

| Project | Summary | License |
| ------- | ------- | ------- |
| [**fyne**](https://github.com/fyne-io/fyne) | Fyne is a Go GUI framework supporting desktop and mobile application development with unified widgets, layout, and packaging. | [BSD 3](#protocol-document-links) |

#### OS Interfaces

| Project | Summary | License |
| ------- | ------- | ------- |
| [**gopsutil**](https://github.com/shirou/gopsutil) | Gopsutil is a library for system monitoring, analysis, limiting process resources, and managing processes. It is the Go implementation of Python's [psutil](https://github.com/giampaolo/psutil). | [BSD 3](#protocol-document-links) |

### Java

#### Android

##### Permission Management

| Project | Summary | License |
| ------- | ------- | ------- |
| [**XXPermissions**](https://github.com/getActivity/XXPermissions) | An Android permission request library. | [Apache 2.0](#protocol-document-links) |

## Fonts

| Project | Language | Commercial Use | Summary | License |
| ------- | -------- | -------------- | ------- | ------- |
| [**fonts.google.com**](https://fonts.google.com) | Multilingual | Mostly Allowed | Google Free Fonts | [Multiple Licenses](https://developers.google.com/fonts/faq) |
| [**www.alibabafonts.com**](https://www.alibabafonts.com) | Chinese | Mostly Allowed | Alibaba Free Fonts | [Proprietary License](https://www.alibabafonts.com/#/more) |

## Contributing

Contributions, project suggestions, and pruning reports are welcome!

- Read [CONTRIBUTING.md](CONTRIBUTING.md) for curation standards and formatting guidelines.
- Open an issue using the [Project Submission template](https://github.com/skys-mission/open-power/issues/new?template=submit-project.yml) to suggest an entry, or submit a Pull Request updating both [README.md](README.md) and [README_zh.md](README_zh.md).
- Track additions, replacements, and removals in [CHANGELOG.md](CHANGELOG.md).

<a id="protocol-document-links"></a>

## License Source Links

| License | Original Link |
| ------- | ------------- |
| MIT | https://opensource.org/license/mit |
| GPL 3.0 | https://www.gnu.org/licenses/gpl-3.0.txt |
| Apache 2.0 | https://www.apache.org/licenses/LICENSE-2.0.txt |
| BSD 3 | https://opensource.org/license/bsd-3-clause |
| PostgreSQL License | https://www.postgresql.org/about/licence/ |
| OFL1.1 2007 | https://openfontlicense.org/documents/OFL.txt |
| Mulan PubL v2 | https://license.coscl.org.cn/MulanPubL-2.0 |
| Qwen Research License | https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE |
| MiniMax H3 Community License | https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE |
| Fish Audio Community License v1.0 | https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE |
| LGPL 2.1+ / GPL 2.0+ | https://github.com/FFmpeg/FFmpeg/blob/master/LICENSE.md |
