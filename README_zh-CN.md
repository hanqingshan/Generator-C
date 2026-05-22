<div align="center">

# 📖 AI 小说生成器

**基于大语言模型的智能小说创作工具**

[![Python 版本](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![许可证](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![欢迎 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

中文文档 | [English](./README.md)

*借助 AI 的力量，创作逻辑严谨、结构完整的长篇小说*

</div>

---

## 🌟 项目简介

**AI 小说生成器**是一款专为作家设计的综合性创作工具，利用大语言模型的强大能力帮助您创作引人入胜、前后连贯、结构完整的小说。无论您是在写玄幻、科幻、言情还是其他类型的小说，本工具都能帮助您在数百章的长篇创作中保持剧情连贯、角色一致和叙事流畅。

### 为什么选择这个工具？

- 🎯 **一致性优先**：基于向量的语义检索技术确保长篇故事的前后一致性
- 🧠 **智能上下文管理**：自动追踪角色状态、剧情线索和伏笔元素
- 🔄 **多阶段生成**：草稿 → 审阅 → 定稿的工作流程确保输出质量
- 🎨 **灵活集成**：支持多种 LLM 提供商（OpenAI、DeepSeek、Gemini、Ollama）
- 💡 **知识库支持**：导入参考资料指导故事的世界观构建
- 🖥️ **友好界面**：完整的可视化操作界面

---

## ✨ 核心功能

<table>
<tr>
<td width="50%">

### 🎨 小说设定工坊
- **世界观构建**：生成完整的世界设定
- **角色设计**：创建详细的角色档案
- **剧情蓝图**：规划整体故事走向
- **类型模板**：预配置的各类型模板

</td>
<td width="50%">

### 📖 智能章节生成
- **多阶段流程**：草稿 → 大纲 → 生成 → 审阅
- **上下文感知**：自动引用前文章节
- **自定义指导**：提供章节特定的创作指引
- **批量处理**：高效生成多个章节

</td>
</tr>
<tr>
<td width="50%">

### 🧠 状态追踪系统
- **角色发展**：追踪角色成长和关系变化
- **剧情管理**：监控进行中的故事线和冲突
- **伏笔管理**：记录埋下的故事元素
- **全局摘要**：维护高层次的故事概览

</td>
<td width="50%">

### 🔍 语义检索引擎
- **向量数据库**：基于 ChromaDB 的语义搜索
- **长文本记忆**：从任意章节检索相关信息
- **一致性检查**：检测矛盾和剧情漏洞
- **智能过滤**：上下文感知的信息检索

</td>
</tr>
</table>

---

## 🚀 快速开始

### 环境要求

- **Python 3.9+**（推荐 Python 3.10-3.12）
- **pip** 包管理工具
- **API 密钥**，来自以下任一提供商：
  - ☁️ 云端：OpenAI、DeepSeek、Gemini
  - 🏠 本地：Ollama 或其他兼容 OpenAI 的 API

### 安装步骤

```bash
# 1. 克隆仓库
git clone https://github.com/yourusername/NovelGenerator-C.git
cd NovelGenerator-C

# 2. 创建虚拟环境（推荐）
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置 API 密钥
cp config.example.json config.json
# 编辑 config.json 填入你的 API 凭证

# 5. 启动应用
python main.py
```

### 首次使用

1. **配置 API 设置**
   - 打开 GUI 中的"配置"标签页
   - 添加你的 API 密钥和基础 URL
   - 测试连接

2. **设置小说参数**
   - 定义故事主题和类型
   - 设置目标章节数和每章字数
   - 选择输出目录

3. **开始创作**
   - **步骤 1**：生成小说设定（世界观、角色、剧情）
   - **步骤 2**：生成章节目录（规划所有章节）
   - **步骤 3**：生成章节草稿（逐章或批量生成）
   - **步骤 4**：定稿章节（更新追踪系统）

---

## 📚 使用指南

### 基本工作流程

```mermaid
graph LR
    A[小说设定] --> B[章节目录]
    B --> C[章节草稿]
    C --> D[审阅编辑]
    D --> E[定稿章节]
    E --> F{还有章节?}
    F -->|是| C
    F -->|否| G[完成小说]
```

### 高级功能

#### 📖 知识库集成
导入参考文档指导你的故事：
```python
# 支持格式：.txt, .md, .pdf
# 系统会自动索引并检索相关信息
```

#### 🔍 一致性检查
自动检测剧情漏洞和矛盾：
- 角色状态不一致
- 时间线冲突
- 设定矛盾
- 未解决的剧情线

#### 🎯 自定义提示
提供章节特定的创作指导：
- "重点刻画角色发展"
- "加入重大剧情转折"
- "引入新角色：[姓名]"

---

## 🗂️ 项目结构

```
NovelGenerator-C/
├── 📄 main.py                      # 应用程序入口
│
├── 📁 core/                        # 核心生成逻辑
│   ├── architecture.py             # 小说架构生成
│   ├── blueprint.py                # 章节蓝图生成
│   ├── chapter.py                  # 章节内容生成
│   ├── finalization.py             # 章节定稿与状态更新
│   ├── knowledge.py                # 知识库管理
│   ├── vectorstore.py              # 向量数据库操作
│   └── common.py                   # 共享工具
│
├── 📁 adapters/                    # LLM 和 Embedding 适配器
│   ├── llm_adapters.py             # LLM 提供商集成
│   └── embedding_adapters.py       # Embedding 模型集成
│
├── 📁 config/                      # 配置管理
│   └── config_manager.py           # 配置加载/保存/验证
│
├── 📁 prompts/                     # 提示词模板
│   ├── prompt_definitions.py       # 中文提示词
│   └── prompt_definitions_en.py    # 英文提示词
│
├── 📁 ui/                          # GUI 组件
│   ├── main_window.py              # 主应用窗口
│   ├── generation_handlers.py     # 生成事件处理器
│   └── ...                         # 其他 UI 组件
│
├── 📄 utils.py                     # 工具函数
├── 📄 consistency_checker.py       # 一致性验证
├── 📄 chapter_directory_parser.py  # 目录解析
│
├── 📄 requirements.txt             # Python 依赖
├── 📄 config.example.json          # 配置模板
│
└── 📄 README.md                    # 本文件
```

---

## ⚙️ 配置说明

### 基础配置

编辑 `config.json` 配置你的 LLM 提供商：

```json
{
  "llm_configs": {
    "DeepSeek V3": {
      "api_key": "sk-你的API密钥",
      "base_url": "https://api.deepseek.com/v1",
      "model_name": "deepseek-chat",
      "temperature": 0.7,
      "max_tokens": 8192,
      "timeout": 600,
      "interface_format": "OpenAI"
    },
    "GPT-4": {
      "api_key": "sk-你的OpenAI密钥",
      "base_url": "https://api.openai.com/v1",
      "model_name": "gpt-4",
      "temperature": 0.7,
      "max_tokens": 8192,
      "timeout": 600,
      "interface_format": "OpenAI"
    }
  },
  "embedding_configs": {
    "OpenAI": {
      "api_key": "sk-你的API密钥",
      "base_url": "https://api.openai.com/v1",
      "model_name": "text-embedding-ada-002",
      "retrieval_k": 4,
      "interface_format": "OpenAI"
    }
  }
}
```

### 支持的提供商

| 提供商 | 接口格式 | 说明 |
|--------|---------|------|
| OpenAI | `OpenAI` | GPT-3.5、GPT-4、GPT-4 Turbo |
| DeepSeek | `OpenAI` | DeepSeek-V3、DeepSeek-Chat |
| Gemini | `Gemini` | Gemini Pro、Gemini Flash |
| Ollama | `OpenAI` | 本地模型（Llama、Mistral 等）|
| Azure OpenAI | `OpenAI` | Azure 托管的 OpenAI 模型 |

---

## 🎯 使用场景

### 📚 小说创作
- 复杂世界观的玄幻史诗
- 技术设定一致的科幻系列
- 角色发展弧完整的言情小说
- 剧情线错综复杂的悬疑小说

### ✍️ 内容创作
- 网络小说连载
- 保持原著一致性的同人创作
- 分支叙事的互动小说
- 故事大纲和剧情开发

### 🎓 创意写作
- 写作练习和实验
- 剧情结构学习
- 角色发展练习
- 世界观构建工作坊

---

## 🛠️ 进阶主题

### 自定义 LLM 集成

通过扩展适配器添加你自己的 LLM 提供商：

```python
# adapters/llm_adapters.py
def create_llm_adapter(interface_format, api_key, base_url, model_name, ...):
    if interface_format == "你的提供商":
        return 你的自定义适配器(...)
```

### 提示词自定义

修改 `prompts/prompt_definitions.py` 中的提示词以匹配你的写作风格：

```python
CHAPTER_GENERATION_PROMPT = """
你的自定义提示词模板...
"""
```

### 向量存储优化

调整检索参数以获得更好的上下文匹配：

```json
{
  "embedding_configs": {
    "OpenAI": {
      "retrieval_k": 4,  // 检索的相关片段数量
      ...
    }
  }
}
```

---

## 🤝 贡献

我们欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

### 贡献方式

- 🐛 报告 bug 和问题
- 💡 提出新功能建议
- 📝 改进文档
- 🔧 提交 pull request
- ⭐ 给项目加星

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

---

## 🙏 致谢

- 使用 [LangChain](https://github.com/langchain-ai/langchain) 进行 LLM 编排
- 使用 [ChromaDB](https://github.com/chroma-core/chroma) 进行向量存储
- 使用 [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) 构建 UI

---

## 📞 支持

- 📖 [文档](https://github.com/yourusername/NovelGenerator-Clean/wiki)
- 🐛 [问题追踪](https://github.com/yourusername/NovelGenerator-Clean/issues)
- 💬 [讨论区](https://github.com/yourusername/NovelGenerator-Clean/discussions)

---

## 📸 界面预览

<div align="center">

*即将添加界面截图*

</div>

---

## 🗺️ 开发路线图

- [ ] 支持更多 LLM 提供商
- [ ] 添加多语言界面支持
- [ ] 实现协作写作功能
- [ ] 添加导出为 EPUB/PDF 功能
- [ ] 集成语法和风格检查
- [ ] 开发 Web 版本

---

## ❓ 常见问题

<details>
<summary><b>Q: 支持哪些 LLM 模型？</b></summary>

A: 支持所有兼容 OpenAI API 格式的模型，包括 GPT-3.5、GPT-4、DeepSeek、Gemini、以及通过 Ollama 运行的本地模型。
</details>

<details>
<summary><b>Q: 生成的内容版权归谁？</b></summary>

A: 使用本工具生成的所有内容版权归用户所有。请注意遵守所使用 LLM 服务的使用条款。
</details>

<details>
<summary><b>Q: 可以离线使用吗？</b></summary>

A: 如果使用 Ollama 等本地 LLM 和本地 Embedding 模型，可以完全离线使用。
</details>

<details>
<summary><b>Q: 如何保证生成内容的一致性？</b></summary>

A: 工具使用向量数据库存储所有章节内容，在生成新章节时会自动检索相关上下文，并维护角色状态、剧情线索等追踪系统。
</details>

---

<div align="center">

**如果这个项目对你有帮助，请考虑给它一个 ⭐！**

由 AI 小说生成器社区用 ❤️ 制作

</div>
