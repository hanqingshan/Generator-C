# 项目重构说明

## 重构内容

本项目是从原始 AI_NovelGenerator 项目重构而来，主要改进包括：

### 1. 目录结构优化

```
原始结构:
AI_NovelGenerator-main/
├── novel_generator/          # 核心生成逻辑
├── ui/                       # UI组件
├── llm_adapters.py          # LLM适配器
├── embedding_adapters.py    # Embedding适配器
├── config_manager.py        # 配置管理
├── prompt_definitions.py    # 提示词定义
└── ...

重构后结构:
NovelGenerator-Clean/
├── core/                    # 核心生成逻辑（原 novel_generator）
├── ui/                      # UI组件
├── adapters/                # 适配器模块
│   ├── llm_adapters.py
│   └── embedding_adapters.py
├── config/                  # 配置管理模块
│   └── config_manager.py
├── prompts/                 # 提示词模块
│   ├── prompt_definitions.py
│   └── prompt_definitions_en.py
└── ...
```

### 2. 模块重命名

- `novel_generator/` → `core/`
- `vectorstore_utils.py` → `vectorstore.py`

### 3. 导入路径更新

所有模块的导入路径已更新为新的结构：

```python
# 旧导入
from novel_generator import xxx
from llm_adapters import xxx
import prompt_definitions

# 新导入
from core import xxx
from adapters.llm_adapters import xxx
from prompts import prompt_definitions
```

### 4. 删除的冗余文件

- 多语言 README（保留中英文，删除法语、日语、壮语版本）
- `.github/` 目录（Issue 模板等）
- `tests/` 目录
- `main.spec`（PyInstaller 配置）

### 5. 新增文件

- `.gitignore` - Git 忽略规则
- `LICENSE` - MIT 许可证
- `README.md` - 英文文档
- `README_zh-CN.md` - 中文文档
- 各模块的 `__init__.py` 文件

### 6. 代码质量改进

- 添加模块级文档字符串
- 优化导入语句
- 统一代码注释风格
- 添加类型提示（部分）

## 使用说明

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 配置 API：
   ```bash
   cp config.example.json config.json
   # 编辑 config.json 填入你的 API 密钥
   ```

3. 运行程序：
   ```bash
   python main.py
   ```

## 注意事项

- 本项目需要 Python 3.9+ 环境
- 需要有效的 LLM API 密钥（OpenAI、DeepSeek、Gemini 等）
- 首次运行可能需要下载 NLTK 数据包

## 贡献指南

欢迎提交 Pull Request 或 Issue！

## 许可证

MIT License
