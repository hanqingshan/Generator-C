<div align="center">

# 📖 AI Novel Generator

**An intelligent novel generation tool powered by Large Language Models**

[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[中文文档](./README_zh-CN.md) | English

*Create logically coherent and well-structured long-form stories with AI assistance*

</div>

---

## 🌟 Overview

**AI Novel Generator** is a comprehensive tool designed for writers who want to leverage the power of Large Language Models to create engaging, consistent, and well-structured novels. Whether you're writing fantasy, sci-fi, romance, or any other genre, this tool helps maintain plot coherence, character consistency, and narrative flow across hundreds of chapters.

### Why Choose This Tool?

- 🎯 **Consistency First**: Advanced vector-based semantic retrieval ensures your story remains consistent across long narratives
- 🧠 **Smart Context Management**: Automatically tracks character states, plot arcs, and foreshadowing elements
- 🔄 **Multi-Stage Generation**: Draft → Review → Finalize workflow ensures quality output
- 🎨 **Flexible Integration**: Support for multiple LLM providers (OpenAI, DeepSeek, Gemini, Ollama)
- 💡 **Knowledge Base Support**: Import reference materials to guide your story's world-building
- 🖥️ **User-Friendly GUI**: Complete visual interface for all operations

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🎨 Novel Settings Workshop
- **World-building**: Generate comprehensive world settings
- **Character Design**: Create detailed character profiles
- **Plot Blueprint**: Outline your entire story arc
- **Genre Templates**: Pre-configured templates for various genres

</td>
<td width="50%">

### 📖 Smart Chapter Generation
- **Multi-stage Pipeline**: Draft → Outline → Generate → Review
- **Context-Aware**: Automatically references previous chapters
- **Customizable Guidance**: Provide chapter-specific instructions
- **Batch Processing**: Generate multiple chapters efficiently

</td>
</tr>
<tr>
<td width="50%">

### 🧠 State Tracking System
- **Character Development**: Track character arcs and relationships
- **Plot Management**: Monitor ongoing storylines and conflicts
- **Foreshadowing**: Keep track of planted story elements
- **Global Summary**: Maintain high-level story overview

</td>
<td width="50%">

### 🔍 Semantic Retrieval Engine
- **Vector Database**: ChromaDB-powered semantic search
- **Long-Context Memory**: Retrieve relevant information from any chapter
- **Consistency Checks**: Detect contradictions and plot holes
- **Smart Filtering**: Context-aware information retrieval

</td>
</tr>
</table>

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.9+** (Python 3.10-3.12 recommended)
- **pip** package manager
- **API Key** from one of the supported providers:
  - ☁️ Cloud: OpenAI, DeepSeek, Gemini
  - 🏠 Local: Ollama or any OpenAI-compatible API

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/NovelGenerator-C.git
cd NovelGenerator-C

# 2. Create virtual environment (recommended)
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API keys
cp config.example.json config.json
# Edit config.json with your API credentials

# 5. Launch the application
python main.py
```

### First-Time Setup

1. **Configure API Settings**
   - Open the "Config" tab in the GUI
   - Add your API key and base URL
   - Test the connection

2. **Set Novel Parameters**
   - Define your story topic and genre
   - Set target chapter count and word count per chapter
   - Choose output directory

3. **Start Creating**
   - **Step 1**: Generate novel settings (world, characters, plot)
   - **Step 2**: Generate chapter directory (outline all chapters)
   - **Step 3**: Generate chapter drafts (one at a time or batch)
   - **Step 4**: Finalize chapters (update tracking systems)

---

## 📚 Usage Guide

### Basic Workflow

```mermaid
graph LR
    A[Novel Settings] --> B[Chapter Directory]
    B --> C[Chapter Draft]
    C --> D[Review & Edit]
    D --> E[Finalize Chapter]
    E --> F{More Chapters?}
    F -->|Yes| C
    F -->|No| G[Complete Novel]
```

### Advanced Features

#### 📖 Knowledge Base Integration
Import reference documents to guide your story:
```python
# Supported formats: .txt, .md, .pdf
# The system will automatically index and retrieve relevant information
```

#### 🔍 Consistency Checking
Automatically detect plot holes and contradictions:
- Character state inconsistencies
- Timeline conflicts
- Setting contradictions
- Unresolved plot threads

#### 🎯 Custom Prompts
Provide chapter-specific guidance:
- "Focus on character development"
- "Include a major plot twist"
- "Introduce new character: [name]"

---

## 🗂️ Project Structure

```
NovelGenerator-C/
├── 📄 main.py                      # Application entry point
│
├── 📁 core/                        # Core generation logic
│   ├── architecture.py             # Novel architecture generation
│   ├── blueprint.py                # Chapter blueprint generation
│   ├── chapter.py                  # Chapter content generation
│   ├── finalization.py             # Chapter finalization & state updates
│   ├── knowledge.py                # Knowledge base management
│   ├── vectorstore.py              # Vector database operations
│   └── common.py                   # Shared utilities
│
├── 📁 adapters/                    # LLM & Embedding adapters
│   ├── llm_adapters.py             # LLM provider integrations
│   └── embedding_adapters.py       # Embedding model integrations
│
├── 📁 config/                      # Configuration management
│   └── config_manager.py           # Config loading/saving/validation
│
├── 📁 prompts/                     # Prompt templates
│   ├── prompt_definitions.py       # Chinese prompts
│   └── prompt_definitions_en.py    # English prompts
│
├── 📁 ui/                          # GUI components
│   ├── main_window.py              # Main application window
│   ├── generation_handlers.py     # Generation event handlers
│   └── ...                         # Other UI components
│
├── 📄 utils.py                     # Utility functions
├── 📄 consistency_checker.py       # Consistency validation
├── 📄 chapter_directory_parser.py  # Directory parsing
│
├── 📄 requirements.txt             # Python dependencies
├── 📄 config.example.json          # Configuration template
│
└── 📄 README.md                    # This file
```

---

## ⚙️ Configuration

### Basic Configuration

Edit `config.json` to configure your LLM providers:

```json
{
  "llm_configs": {
    "DeepSeek V3": {
      "api_key": "sk-your-api-key-here",
      "base_url": "https://api.deepseek.com/v1",
      "model_name": "deepseek-chat",
      "temperature": 0.7,
      "max_tokens": 8192,
      "timeout": 600,
      "interface_format": "OpenAI"
    },
    "GPT-4": {
      "api_key": "sk-your-openai-key",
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
      "api_key": "sk-your-api-key",
      "base_url": "https://api.openai.com/v1",
      "model_name": "text-embedding-ada-002",
      "retrieval_k": 4,
      "interface_format": "OpenAI"
    }
  }
}
```

### Supported Providers

| Provider | Interface Format | Notes |
|----------|-----------------|-------|
| OpenAI | `OpenAI` | GPT-3.5, GPT-4, GPT-4 Turbo |
| DeepSeek | `OpenAI` | DeepSeek-V3, DeepSeek-Chat |
| Gemini | `Gemini` | Gemini Pro, Gemini Flash |
| Ollama | `OpenAI` | Local models (Llama, Mistral, etc.) |
| Azure OpenAI | `OpenAI` | Azure-hosted OpenAI models |

---

## 🎯 Use Cases

### 📚 Novel Writing
- Fantasy epics with complex world-building
- Sci-fi series with consistent technology rules
- Romance novels with character development arcs
- Mystery novels with intricate plot threads

### ✍️ Content Creation
- Web novel serialization
- Fan fiction with canon consistency
- Interactive fiction with branching narratives
- Story outlines and plot development

### 🎓 Creative Writing
- Writing practice and experimentation
- Plot structure learning
- Character development exercises
- World-building workshops

---

## 🛠️ Advanced Topics

### Custom LLM Integration

Add your own LLM provider by extending the adapter:

```python
# adapters/llm_adapters.py
def create_llm_adapter(interface_format, api_key, base_url, model_name, ...):
    if interface_format == "YourProvider":
        return YourCustomAdapter(...)
```

### Prompt Customization

Modify prompts in `prompts/prompt_definitions.py` to match your writing style:

```python
CHAPTER_GENERATION_PROMPT = """
Your custom prompt template here...
"""
```

### Vector Store Optimization

Adjust retrieval parameters for better context matching:

```json
{
  "embedding_configs": {
    "OpenAI": {
      "retrieval_k": 4,  // Number of relevant chunks to retrieve
      ...
    }
  }
}
```

---

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute

- 🐛 Report bugs and issues
- 💡 Suggest new features
- 📝 Improve documentation
- 🔧 Submit pull requests
- ⭐ Star the project

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built with [LangChain](https://github.com/langchain-ai/langchain) for LLM orchestration
- Powered by [ChromaDB](https://github.com/chroma-core/chroma) for vector storage
- UI built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)

---

## 📞 Support

- 📖 [Documentation](https://github.com/yourusername/NovelGenerator-Clean/wiki)
- 🐛 [Issue Tracker](https://github.com/yourusername/NovelGenerator-Clean/issues)
- 💬 [Discussions](https://github.com/yourusername/NovelGenerator-Clean/discussions)

---

<div align="center">

**If you find this project helpful, please consider giving it a ⭐!**

Made with ❤️ by the AI Novel Generator community

</div>
