# Kotaemon 项目整体架构分析

## 📋 项目概述

**Kotaemon 是一个开源的 RAG（检索增强生成）问答系统 UI 框架**，面向两类用户：
- **终端用户**：开箱即用的 RAG 应用
- **开发者**：可扩展的 RAG 管道构建框架

采用 **monorepo** 结构，包含两个核心模块：

```
kotaemon/
├── libs/kotaemon/    # 核心 AI 组件库
└── libs/ktem/        # 应用框架层
```

---

## 🏗️ 核心架构

### 1. libs/kotaemon - AI 组件库

**职责**：提供构建 RAG 管道的基础组件

| 目录 | 职责 |
|------|------|
| `agents/` | ReAct / ReWOO Agent 实现 |
| `base/` | 核心基类（BaseComponent / Document / Message） |
| `chatbot/` | 聊天机器人组件 |
| `embeddings/` | Embedding 模型（OpenAI / Ollama / Cohere） |
| `indices/` | 索引与检索（QA管道 / 检索器 / 分割器） |
| `llms/` | LLM 组件（聊天模型 / 补全模型 / 提示模板） |
| `loaders/` | 文件加载器（PDF / OCR 等） |
| `parsers/` | 解析器 |
| `rerankings/` | 重排序组件 |
| `storages/` | 存储层（LanceDB / Chroma / Milvus） |

**设计模式**：
- 所有组件继承 `BaseComponent`（提供缓存 / 日志 / 部署支持）
- 单一输出原则：输入容忍多类型，输出统一为 `Document`
- Node 装饰器定义组件依赖关系

### 2. libs/ktem - 应用框架层

**职责**：构建完整的 RAG Web 应用（Gradio UI）

| 目录 | 职责 |
|------|------|
| `app.py` / `main.py` | 应用入口（App 类） |
| `pages/` | Web 页面（聊天 / 资源管理 / 设置） |
| `index/` | 索引管理（文件 / 图索引 / GraphRAG） |
| `reasoning/` | 推理管道（Simple / ReAct / ReWOO） |
| `llms/` / `embeddings/` | LLM / Embedding 管理器 |
| `db/` | 数据库层（SQLModel / SQLite） |

---

## 🔄 核心数据流

### QA 管道流程
```
用户问题 → 查询重写 → 检索器 → 证据准备 → LLM 答案生成 → 引用可视化
          (Rewrite)   (Retriever)  (Prepare)    (LLM)      (Citation)
```

### 文件索引流程
```
上传文件 → 加载器 → 分割器 → Embedding → VectorStore + DocumentStore
```

---

## 🔌 关键特性

### 1. 多推理策略
- 基础 QA 管道
- 查询重写/分解问答
- Agent 基础推理（ReAct / ReWOO）

### 2. 灵活的存储替换
- **DocStore**：LanceDB / Elasticsearch / SimpleFile
- **VectorStore**：Chroma / Milvus / Qdrant / LanceDB

### 3. GraphRAG 支持
- Microsoft GraphRAG
- NanoGraphRAG
- LightRAG

### 4. 插件系统
通过 `pluggy` 实现动态扩展，支持：
- 自定义 Reasoning 管道
- 自定义 Index 类型

---

## 🛠️ 技术栈

| 层级 | 技术 |
|------|------|
| UI | Gradio / PDF.js / Markmap |
| 后端 | Python 3.10+ / SQLModel / SQLite |
| AI 框架 | LangChain / LlamaIndex |
| LLM | OpenAI / Azure / Ollama / Claude / Groq |
| Embedding | OpenAI / VoyageAI / Ollama / Cohere |
| DevOps | Docker / UV / pre-commit |

---

## 🎯 使用场景

**终端用户**：
1. Docker 启动 Web UI (`http://localhost:7860`)
2. 上传文档 → 创建集合
3. 选择模型 → 开始问答

**开发者**：
1. 继承 `BaseComponent` 创建自定义组件
2. 注册新推理管道到 `KH_REASONINGS`
3. 通过插件系统扩展功能

这种分层架构使得 Kotaemon 既是开箱即用的 RAG 应用，又是灵活的 RAG 构建框架。