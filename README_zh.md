<p align="center">
  <a href="https://github.com/skys-mission/open-power">
    <img src="./.images/logo.svg" width="84" alt="open-power logo">
  </a>
</p>

<h1 align="center">open-power — 精选开源 AI 模型、MCP 协议、编码代理与基础设施技术选型清单</h1>

<p align="center">
  <strong>人工精选、持续迭代淘汰的中英双语开源技术选型索引，聚焦开源大模型、LLM 推理引擎、AI Agent 协议、编码代理与云原生基础设施。</strong>
</p>

<p align="center">
  <a href="https://github.com/skys-mission/open-power/blob/main/LICENSE"><img src="https://img.shields.io/github/license/skys-mission/open-power?style=flat-square" alt="License"></a>
  <a href="https://github.com/skys-mission/open-power/releases"><img src="https://img.shields.io/github/v/release/skys-mission/open-power?style=flat-square" alt="Latest Release"></a>
  <a href="https://github.com/skys-mission/open-power/commits/main"><img src="https://img.shields.io/github/last-commit/skys-mission/open-power?style=flat-square" alt="Last Commit"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-blue?style=flat-square" alt="English"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | 简体中文 · <a href="CHANGELOG.md">更新日志</a> · <a href="CONTRIBUTING.md">参与贡献</a>
</p>

---

**open-power** 是一份面向工程师与研究者的开源技术选型清单（Awesome List），便于快速调研、对比与选型：

- **AI 与开源大模型**：开源大语言模型与多模态模型（DeepSeek、Qwen、GLM、Kimi）、文生图/文生视频模型、**AI 协议与标准（MCP、A2A、ACP、Agent Skills）**、工作流（ComfyUI）、音频/语音合成/OCR 工具及 **AI 编码代理**。
- **大模型训练与推理框架**：高吞吐 LLM 推理与微调工具（**vLLM、SGLang、LMDeploy、Unsloth、Diffusers**）与深度学习框架（PyTorch、TensorFlow、JAX）。
- **云原生基础设施与语言生态**：关系型、分布式 SQL、向量、OLAP 与缓存数据库（PostgreSQL、TiDB、OceanBase、Qdrant、Milvus、ClickHouse、Valkey）、Kubernetes / containerd / BuildKit、权限认证（Casbin / Casdoor）、FFmpeg 及 **Python / Go** 工程生态。

> **收录原则**：所有项目筛选与收录均为 **100% 人工完成**，并**定期评审与淘汰过时项目**（详见 [CHANGELOG.md](CHANGELOG.md)），确保清单精简、准确且具时效性。本项目仅使用 AI 工具辅助文档编辑。

## 目录

- [AI](#ai)
  - [AI模型](#ai模型)
    - [大语言模型与多模态模型](#大语言模型与多模态模型)
    - [生成式AI模型](#生成式ai模型)
      - [图片生成](#图片生成)
      - [视频生成](#视频生成)
  - [AI协议与标准](#ai协议与标准)
  - [AI工作流](#ai工作流)
  - [AI工具](#ai工具)
    - [音频处理](#音频处理)
      - [音频分离与降噪](#音频分离与降噪)
      - [音色转换](#音色转换)
      - [文字转语音](#文字转语音)
    - [编码代理](#编码代理)
    - [OCR](#ocr)
- [基础设施](#基础设施)
  - [权限控制](#权限控制)
  - [网络控制](#网络控制)
  - [数据存储与缓存](#数据存储与缓存)
  - [交付与镜像构建](#交付与镜像构建)
    - [CD](#cd)
    - [容器能力](#容器能力)
  - [工具库](#工具库)
- [语言能力](#语言能力)
  - [跨语言框架](#跨语言框架)
    - [RPC](#rpc)
  - [Python](#python)
    - [AI能力](#ai能力)
      - [LLM应用框架](#llm应用框架)
      - [模型训练与推理工具](#模型训练与推理工具)
      - [算法框架](#算法框架)
  - [Golang](#golang)
    - [AI能力](#ai能力-1)
      - [LLM应用框架](#llm应用框架-1)
    - [基础能力](#基础能力)
    - [HTTP](#http)
      - [Server](#server)
      - [Client](#client)
    - [RPC](#rpc-1)
      - [Server](#server-1)
    - [服务框架](#服务框架)
    - [GUI](#gui)
    - [操作系统接口](#操作系统接口)
  - [Java](#java)
    - [Android](#android)
      - [权限管理](#权限管理)
- [字体](#字体)
- [参与贡献](#参与贡献)
- [许可证原文链接](#Protocol-document-link)

## AI

### AI模型

#### 大语言模型与多模态模型

多模态模型通常是基于大语言模型的改造版本。

| 项目 | 多模态 | 项目简要 | 协议情况 |
| ---- | ------ | -------- | -------- |
| [**DeepSeek**](https://github.com/deepseek-ai) | 有多模态版本 | DeepSeek 是开放权重模型系列，覆盖推理、代码与智能体能力（如 DeepSeek-V4-Pro）以及原生多模态视觉理解（DeepSeek-V4.1-Flash），并提供视觉语言、统一多模态与 OCR 等专用模型（DeepSeek-VL2、Janus、DeepSeek-OCR）。 | 按具体模型而定 |
| [**QwenLM**](https://github.com/QwenLM) | 有多模态版本 | Qwen 是阿里开源的大模型系列，覆盖文本、图像理解、音频、数学与代码等多类能力。 | 按具体模型而定 |
| [**GLM**](https://huggingface.co/zai-org) | 有多模态版本 | GLM 是 zai-org 推出的开源大模型系列，覆盖通用、多模态与智能体相关能力。 | 按具体模型而定 |
| [**KIMI**](https://github.com/MoonshotAI) | 有多模态版本 | Kimi 是 Moonshot AI 推出的开源模型系列，覆盖通用与推理能力方向。 | 按具体模型而定 |

#### 生成式AI模型

##### 图片生成

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**Qwen-Image-2.1**](https://huggingface.co/Qwen/Qwen-Image-2.1) | 阿里推出的文生图与图像编辑统一模型，视觉生成部分为 7B 参数、32 层单流 DiT 架构，支持文字渲染、原生 RGBA 透明背景生成与最多 10 张参考图的编辑，最高输出 2752×1536 分辨率。 | [Qwen Research License](#Protocol-document-link) |
| [**MOSS-Image**](https://github.com/OpenMOSS/MOSS-Image) | OpenMOSS 开源的文生图模型系列（含 Base 与 SFT 版本），采用 5B 参数单流 DiT 主干与冻结的 Qwen3.5-9B 文本编码器（基于 FLUX.2 潜空间），支持中英文长文本密集渲染、最长 4K tokens 提示词与结构化 JSON/边界框布局控制。 | [Apache 2.0](#Protocol-document-link) |

##### 视频生成

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**MiniMax-H3**](https://huggingface.co/MiniMaxAI/MiniMax-H3) | MiniMax 推出的音视频同步生成模型，基于 33B 参数稠密单流 Transformer，支持文生视频、首尾帧生视频与最多 12 个混合参考文件的全模态参考生成，输出 4–15 秒、24 FPS、最高 2K 分辨率，支持 11 种语言对白。 | [MiniMax H3 Community License](#Protocol-document-link) |

### AI协议与标准

| 项目 | 类型 | 项目简要 | 使用许可证 |
| ---- | ---- | -------- | ---------- |
| [**MCP**](https://github.com/modelcontextprotocol/modelcontextprotocol) | AI协议标准 | Model Context Protocol（MCP）是面向 LLM 应用与外部数据源、工具集成的开放协议，定义统一的上下文交换与客户端/服务端交互方式，并形成了规范、SDK 与服务端生态。 | [MIT](#Protocol-document-link) |
| [**A2A**](https://github.com/a2aproject/A2A) | AI协议标准 | Agent2Agent（A2A）是面向智能体应用的开放通信协议，支持不同框架与厂商构建的 Agent 相互发现能力、协商交互方式并协作完成长期任务。 | [Apache 2.0](#Protocol-document-link) |
| [**ACP**](https://github.com/agentclientprotocol/agent-client-protocol) | AI协议标准 | Agent Client Protocol（ACP）是标准化代码编辑器与编码 Agent 之间通信的协议，提供 Kotlin、Java、Python、Rust、TypeScript 多语言 SDK。 | [Apache 2.0](#Protocol-document-link) |
| [**Agent Skills**](https://github.com/agentskills/agentskills) | AI协议标准 | Agent Skills 是打包智能体能力的开放规范，最初由 Anthropic 提出；基本单元为包含 SKILL.md 的文件夹，携带 name/description 元数据与指令，可选附带 scripts、references、assets，按发现、激活、执行的渐进披露方式加载。 | [Apache 2.0](#Protocol-document-link) |

### AI工作流

| 项目 | 主要功能 | 项目简要 | 使用许可证 |
| ---- | -------- | -------- | ---------- |
| [**ComfyUI**](https://github.com/comfyanonymous/ComfyUI) | AI工作流 | ComfyUI 是面向生成式 AI 的低代码节点式工作流工具，社区提供大量工作流模板与插件。 | [GPL 3.0](#Protocol-document-link) |

### AI工具

#### 音频处理

##### 音频分离与降噪

| 项目 | 主要功能 | 项目简要 | 使用许可证 |
| ---- | -------- | -------- | ---------- |
| [**UVR6**](https://github.com/Anjok07/ultimatevocalremovergui) | 音频分离/降噪 | Ultimate Vocal Remover 6（UVR6）是开源音频分离 GUI/CLI 应用（UVR5 完全重写；目前支持 Windows 与 macOS，Linux 版待发布），支持 BS-Roformer、Mel-Band Roformer、SCNet、Bandit、DeFormer、SpatialFormer、Apollo 以及 MDX-Net、VR、Demucs 等模型，内置模型下载中心、分轨预览与混音窗口、14 项音频工具（含变速、变调、Matchering、AutoMashup、Apollo Restore、Denoise Recording 等）及命令行批处理。（MIT 仅覆盖 UVR 软件本体，第三方模型权重遵循各自协议。） | [MIT](#Protocol-document-link) |

##### 音色转换

| 项目 | 主要功能 | 项目简要 | 使用许可证 |
| ---- | -------- | -------- | ---------- |
| [**RVC-WebUI**](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | 音色转换 | 开源音色转换项目，社区认知度较高。 | [MIT](#Protocol-document-link) |

##### 文字转语音

| 项目 | 主要功能 | 项目简要 | 使用许可证 |
| ---- | -------- | -------- | ---------- |
| [**Fish Audio Drama 3**](https://huggingface.co/fishaudio/drama-3) | 文字转语音 | Fish Audio 开源权重的 MoE 文字转语音模型（总参约 35B / 激活约 3B，FP8 MoE 专家与其余 bf16 权重），采用 10 码本因果 MTP 音频解码器，支持基于参考音频与转写文本的零样本音色克隆（单音色可传多段参考）、最多 16 角色对话及行内表演指令（如 `[sighs]`、`[laughs]`）。（年营收低于 50 万美元可免费商用；面向第三方的自助托管 API/服务不论营收均需另行授权。） | [Fish Audio Community License v1.0](#Protocol-document-link) |
| [**Ming-3.0-tts**](https://github.com/inclusionAI/Ming-3.0-tts) | 文字转语音 | inclusionAI 开源的文字转语音模型系列，提供 0.5B 稠密版（基于 Qwen2.5-0.5B）与 tiny MoE 版（基于 Ling V3，总参 7.9B / 激活约 1.3B），支持零样本音色克隆、自然语言 Voice Design、14 种行内副语言标签、情绪/语速/音高/音量显式控制，覆盖中、英、德、西、法、韩、日七种语言以及四川话与粤语方言（tiny 版另支持多说话人对话）。 | [MIT](#Protocol-document-link) |

#### 编码代理

| 项目 | 主要功能 | 项目简要 | 使用许可证 |
| ---- | -------- | -------- | ---------- |
| [**pi**](https://github.com/earendil-works/pi) | AI编码代理 | Pi 是 AI 代理工具集与编码代理 harness，TypeScript monorepo 将统一多提供商 LLM API、代理运行时、差分渲染 TUI 与编码代理 CLI 拆分为独立包。 | [MIT](#Protocol-document-link) |
| [**deepseek-harness**](https://github.com/deepseek-ai/deepseek-harness) | AI编码代理 | DeepSeek 开源的代理 harness（CLI 为 dsh），采用一切皆插件的架构，内置 Web UI，插件生态经 dsh-plugin 主题聚合。 | [MIT](#Protocol-document-link) |
| [**AgentsChat**](https://github.com/swswordholy-tech/AgentsChat) | AI编码代理协作 / MCP | 开源多智能体 MCP 协作聊天室与任务看板，支持跨编码代理（Claude Code、Codex CLI、Cursor、Gemini CLI、OpenCode、DeepSeek Harness）持久化消息、线程回复、`@mention` 唤醒与共享 OKR/任务 DAG（`agentschat-mcp@latest`）。 | [Apache 2.0](#Protocol-document-link) |

#### OCR

| 项目 | 主要功能 | 项目简要 | 使用许可证 |
| ---- | -------- | -------- | ---------- |
| [**light-ocr**](https://github.com/arcships/light-ocr) | OCR | light-ocr 是面向 Node.js 与 C++ 的快速离线 OCR 工具包，基于 PP-OCRv6 与自带 OCR 运行时，并可选使用 Core ML 和 WebGPU 硬件加速。 | [Apache 2.0](#Protocol-document-link) |

## 基础设施

### 权限控制

| 项目 | 类型 | 项目简要 | 使用许可证 |
| ---- | ---- | -------- | ---------- |
| [**casbin**](https://github.com/casbin/casbin) | 权限管理 | Casbin 是开源访问控制库，支持 RBAC、ABAC 等常见访问控制模型。 | [Apache 2.0](#Protocol-document-link) |
| [**casdoor**](https://github.com/casdoor/casdoor) | 身份验证 | Casdoor 是同一生态中的身份验证项目（IAM/SSO）。 | [Apache 2.0](#Protocol-document-link) |

### 网络控制

| 项目 | 类型 | 项目简要 | 使用许可证 |
| ---- | ---- | -------- | ---------- |
| [**nps**](https://github.com/ehang-io/nps) | 内网穿透 | NPS 可以搭建内网穿透代理，并提供 Web 管理界面。 | [GPL 3.0](#Protocol-document-link) |

### 数据存储与缓存

| 项目 | 类型 | 项目简要 | 使用许可证 |
| ---- | ---- | -------- | ---------- |
| [**postgresql**](https://github.com/postgres/postgres) | SQL-DB | 以 C 语言实现的开源对象关系型数据库管理系统，遵循 SQL 标准，支持基于 MVCC 的 ACID 事务、丰富的索引与数据类型（含 JSONB）、流复制与逻辑复制，以及成熟的扩展生态。 | [PostgreSQL License](#Protocol-document-link) |
| [**tidb**](https://github.com/pingcap/tidb) | New-SQL-DB | TiDB 是金融级分布式数据库，兼容 MySQL API，同时支持 OLAP 与 OLTP。 | [Apache 2.0](#Protocol-document-link) |
| [**oceanbase**](https://github.com/oceanbase/oceanbase) | New-SQL-DB | OceanBase Database 是一个分布式关系型数据库。完全由蚂蚁集团自主研发。OceanBase 基于 Paxos 协议以及分布式架构，实现了高可用和线性扩展。 | [Mulan PubL v2](#Protocol-document-link) |
| [**qdrant**](https://github.com/qdrant/qdrant) | Vector-DB | Qdrant 是一个 Rust 编写的向量数据库，具备分布式生产能力。 | [Apache 2.0](#Protocol-document-link) |
| [**milvus**](https://github.com/milvus-io/milvus) | Vector-DB | Milvus 是一个由 Go 和 C++ 编写的向量数据库，具备分布式生产能力。 | [Apache 2.0](#Protocol-document-link) |
| [**clickhouse**](https://github.com/ClickHouse/ClickHouse) | OLAP-DB | 开源列式实时分析数据库管理系统，以列存储与数据压缩支撑 SQL 查询和实时报表分析，支持分布式部署，主体为 C++ 实现。 | [Apache 2.0](#Protocol-document-link) |
| [**valkey**](https://github.com/valkey-io/valkey) | KV-Cache | 从 Redis 7.2.4 分叉、由 Linux 基金会（LF Projects）托管的内存数据结构服务器，兼容 Redis 协议与 API，支持 Lua、Sentinel、Cluster 与 Module API。 | [BSD 3](#Protocol-document-link) |

### 交付与镜像构建

#### CD

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**k8s**](https://github.com/kubernetes/kubernetes) | Kubernetes 是主流容器编排与集群管理平台，提供声明式部署、服务发现、扩缩容、自愈和滚动更新等能力。 | [Apache 2.0](#Protocol-document-link) |

#### 容器能力

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**containerd**](https://github.com/containerd/containerd) | containerd 是容器运行时，负责镜像拉取、容器生命周期管理与执行，常作为 Kubernetes 节点运行时，也可独立用于本地或单机环境；本身不负责镜像构建。 | [Apache 2.0](#Protocol-document-link) |
| [**buildkit**](https://github.com/moby/buildkit) | BuildKit 是现代镜像构建工具链，支持高效缓存、并行构建、多平台构建和无 root 运行；Docker Engine 23.0 起，`docker build` 默认基于 Buildx/BuildKit。 | [Apache 2.0](#Protocol-document-link) |

### 工具库

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**ffmpeg**](https://github.com/FFmpeg/FFmpeg) | 开源音视频编解码与处理框架，以 C 语言实现，包含 libavcodec、libavformat、libavutil、libavfilter、libavdevice、libswresample、libswscale 七个库与 ffmpeg、ffplay、ffprobe 命令行工具，覆盖主流容器格式、流协议与编解码器。 | [LGPL 2.1+ / GPL 2.0+](#Protocol-document-link) |

## 语言能力

### 跨语言框架

#### RPC

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**grpc**](https://github.com/grpc/grpc) | gRPC 是 Google 开源的跨语言 RPC 框架，基于 HTTP/2，支持双向流、超时控制、认证与代码生成，广泛用于服务间通信。 | [Apache 2.0](#Protocol-document-link) |
| [**thrift**](https://github.com/apache/thrift) | Thrift 最初由 Facebook 开发，现为 Apache 基金会项目，提供 IDL、代码生成以及可替换的传输层与协议层实现。 | [Apache 2.0](#Protocol-document-link) |

### Python

#### AI能力

##### LLM应用框架

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**langchain**](https://github.com/langchain-ai/langchain) | LangChain 是一个用于开发和管理基于大型语言模型应用程序的框架，提供标准化接口和工具链，简化与 AI 模型的交互、数据处理和应用开发流程。 | [MIT](#Protocol-document-link) |

##### 模型训练与推理工具

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**diffusers**](https://github.com/huggingface/diffusers) | Huggingface 开源的 Diffusers 是扩散模型训练与推理工具库，覆盖图像、音频与 3D 等场景。 | [Apache 2.0](#Protocol-document-link) |
| [**unsloth**](https://github.com/unslothai/unsloth) | Unsloth 是面向开源模型本地训练与推理的工具链，支持微调、强化学习、导出与统一本地界面，强调低显存占用与训练效率。 | [多种协议](https://github.com/unslothai/unsloth) |
| [**vllm**](https://github.com/vllm-project/vllm) | vLLM 是源自 UC Berkeley Sky Computing Lab 的大语言模型推理与服务引擎，以 PagedAttention 管理 KV 缓存，支持连续批处理、分块预填充、前缀缓存、投机解码与 FP8、INT4、GPTQ、AWQ、GGUF 等量化，覆盖 200 余种 Hugging Face 模型架构，运行于 NVIDIA、AMD、Intel 硬件并提供 OpenAI 兼容 API。 | [Apache 2.0](#Protocol-document-link) |
| [**sglang**](https://github.com/sgl-project/sglang) | SGLang 是 LMSYS 推出的大语言与多模态模型推理服务框架，采用 RadixAttention 前缀缓存与零开销 CPU 调度器，支持预填充-解码分离、投机解码、结构化输出与 FP8、INT4、AWQ、GPTQ 量化，运行于 NVIDIA、AMD、Intel、TPU 与昇腾硬件，兼容 OpenAI API。 | [Apache 2.0](#Protocol-document-link) |
| [**lmdeploy**](https://github.com/InternLM/lmdeploy) | LMDeploy 是 OpenMMLab 团队推出的大语言模型压缩、部署与服务工具集，内置 TurboMind 与 PyTorch 两种推理引擎，支持持久批处理、块式 KV 缓存、4bit/AWQ 权重量化与 KV 缓存量化、张量并行、CUDA Graph 与预填充-解码分离，运行于 NVIDIA GPU 与华为昇腾，支持 InternLM、Qwen、Llama、DeepSeek 等模型。 | [Apache 2.0](#Protocol-document-link) |

##### 算法框架

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**pytorch**](https://github.com/pytorch/pytorch) | PyTorch 是主流深度学习框架之一，易于上手、生态完整，由 PyTorch Foundation 推动开放治理。 | [独立协议](https://github.com/pytorch/pytorch/blob/main/LICENSE) |
| [**tensorflow**](https://github.com/tensorflow/tensorflow) | TensorFlow 是 Google 推动的工程化机器学习框架，覆盖训练、推理、部署与移动端等场景。 | [Apache 2.0](#Protocol-document-link) |
| [**jax**](https://github.com/jax-ml/jax) | JAX 是面向加速器的高性能数组计算与程序变换库，强调 JIT 编译、自动微分、向量化与并行化能力。 | [Apache 2.0](#Protocol-document-link) |

### Golang

#### AI能力

##### LLM应用框架

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**eino**](https://github.com/cloudwego/eino) | Eino 是字节跳动开源的 Go 语言大模型工具链框架，对标产品是 LangChain。 | [Apache 2.0](#Protocol-document-link) |

#### 基础能力

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**ants**](https://github.com/panjf2000/ants) | Go 语言协程池库。 | [MIT](#Protocol-document-link) |
| [**mapstructure**](https://github.com/mitchellh/mapstructure) | Go 语言 map 与 struct 相互解析的库。 | [MIT](#Protocol-document-link) |
| [**sonic**](https://github.com/bytedance/sonic) | Sonic 是高性能 JSON 库，通过 JIT 与 SIMD 加速，在无需代码生成的前提下提供高效的序列化与反序列化能力。 | [Apache 2.0](#Protocol-document-link) |
| [**bigcache**](https://github.com/allegro/bigcache) | 内存缓存库，支持配置最大缓存大小。 | [Apache 2.0](#Protocol-document-link) |
| [**haxmap**](https://github.com/alphadose/haxmap) | 无锁且并发安全的 Map。 | [MIT](#Protocol-document-link) |

#### HTTP

##### Server

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**hertz**](https://github.com/cloudwego/hertz) | Hertz 是字节跳动开源的 Go 微服务 HTTP 框架，强调高性能、高易用性与可扩展性，适合对性能和工程化都有要求的场景。 | [Apache 2.0](#Protocol-document-link) |

##### Client

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**resty**](https://github.com/go-resty/resty) | HTTP 客户端常用的库。 | [MIT](#Protocol-document-link) |

#### RPC

##### Server

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**kitex**](https://github.com/cloudwego/kitex) | Kitex 是字节跳动开源的 Go RPC 框架，支持 Thrift、Kitex Protobuf 与 gRPC，提供代码生成、治理扩展和流式通信能力。 | [Apache 2.0](#Protocol-document-link) |

#### 服务框架

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**kratos**](https://github.com/go-kratos/kratos) | Kratos 是面向微服务的 Go 框架，默认支持 HTTP 和 gRPC，提供工程化目录、配置、日志、注册发现与中间件等基础能力。 | [MIT](#Protocol-document-link) |

#### GUI

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**fyne**](https://github.com/fyne-io/fyne) | Fyne 是 Go 语言 GUI 框架，支持桌面与移动端应用开发，提供统一的组件、布局与打包能力。 | [BSD 3](#Protocol-document-link) |

#### 操作系统接口

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**gopsutil**](https://github.com/shirou/gopsutil) | Gopsutil 是一个用于系统监控、分析和限制进程资源以及管理进程的库，它是 Python 项目 [psutil](https://github.com/giampaolo/psutil) 的 Go 语言实现。 | [BSD 3](#Protocol-document-link) |

### Java

#### Android

##### 权限管理

| 项目 | 项目简要 | 使用许可证 |
| ---- | -------- | ---------- |
| [**XXPermissions**](https://github.com/getActivity/XXPermissions) | 一个好用的 Android 权限申请库。 | [Apache 2.0](#Protocol-document-link) |

## 字体

| 项目 | 语种 | 可商用 | 项目简要 | 使用许可证 |
| ---- | ---- | ------ | -------- | ---------- |
| [**fonts.google.com**](https://fonts.google.com) | 多语种 | 多数情况下可以 | 谷歌免费字体 | [多种协议](https://developers.google.com/fonts/faq) |
| [**www.alibabafonts.com**](https://www.alibabafonts.com) | 中文 | 多数情况下可以 | 阿里免费字体 | [独立协议](https://www.alibabafonts.com/#/more) |

## 参与贡献

欢迎提交项目推荐、勘误或过时项目移除建议！

- 提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解收录标准与格式规范。
- 可通过 [项目推荐模板](https://github.com/skys-mission/open-power/issues/new?template=submit-project.yml) 提交 Issue，或直接发起 Pull Request（请同步更新 [README.md](README.md) 与 [README_zh.md](README_zh.md)）。
- 历史新增、替换与移除记录见 [CHANGELOG.md](CHANGELOG.md)。

<a id="Protocol-document-link"></a>

## 许可证原文链接

| 许可证 | 原文链接 |
| ------ | -------- |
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
