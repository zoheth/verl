# Mac 开发环境配置指南

本指南帮助你在 Mac 上配置 verl 的开发环境，以获得代码跳转、智能提示等 IDE 功能，而无需实际运行训练任务。

## 前提条件

- macOS（Apple Silicon 或 Intel）
- Python 3.10 或更高版本
- 推荐使用 VSCode 或 PyCharm

## 配置步骤

### 1. 创建虚拟环境

```bash
# 使用 Python 内置的 venv
python3 -m venv .venv

# 激活虚拟环境
source .venv/bin/activate

# 升级 pip
pip install --upgrade pip
```

### 2. 安装核心依赖（不含 CUDA）

由于 Mac 不支持 CUDA，我们需要安装一个精简版的依赖集合：

```bash
# 安装基础依赖（跳过 CUDA 特定的包）
pip install -e . --no-deps

# 安装核心 Python 包
pip install \
    torch \
    transformers \
    accelerate \
    peft \
    tensordict \
    'ray[default]>=2.41.0' \
    omegaconf \
    hydra-core \
    pyarrow \
    pandas \
    datasets \
    numpy \
    tqdm \
    deepspeed \
    wandb \
    tensorboard \
    jsonlines \
    sentencepiece \
    protobuf \
    modelscope

# 安装开发工具
pip install \
    pytest \
    pytest-asyncio \
    pre-commit \
    ruff \
    mypy
```

**注意：跳过以下 CUDA 特定的包：**
- `flash-attn`
- `liger-kernel`
- `vllm`（依赖 CUDA）
- `tensorrt-llm`

### 3. 配置 IDE

#### VSCode 配置

项目已包含 `.vscode/settings.json`，会自动配置：
- Python 解释器
- Ruff 作为代码格式化工具
- 行长度限制为 120

**推荐安装的 VSCode 插件：**
- Python (Microsoft)
- Pylance (Microsoft) - 提供类型检查和智能提示
- Ruff - 代码格式化和 linting
- GitLens - Git 增强

**配置 Python 解释器：**
1. 按 `Cmd+Shift+P` 打开命令面板
2. 输入 "Python: Select Interpreter"
3. 选择你创建的 `.venv` 环境

#### PyCharm 配置

1. **设置 Python 解释器：**
   - Preferences → Project → Python Interpreter
   - 选择你创建的 `.venv` 环境

2. **配置代码风格：**
   - Preferences → Editor → Code Style → Python
   - 设置最大行长度为 120

3. **启用类型检查：**
   - Preferences → Editor → Inspections → Python
   - 启用 "Type checker"

### 4. 处理缺失依赖的类型提示

某些 CUDA 特定的模块无法在 Mac 上安装，会导致 import 错误。可以创建 stub 文件来提供类型提示：

```bash
# 在项目根目录创建 stubs 目录
mkdir -p .stubs
```

创建 `.stubs/vllm.pyi` 文件（示例）：

```python
# Stub file for vllm module
from typing import Any, Optional, List, Dict

class LLM:
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def generate(self, *args: Any, **kwargs: Any) -> Any: ...

class SamplingParams:
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
```

在 `pyproject.toml` 或 IDE 配置中添加 stub 路径。

### 5. 配置 Pre-commit Hooks（可选）

```bash
# 安装 pre-commit
pip install pre-commit

# 安装 hooks
pre-commit install

# 测试运行（可能会因缺少某些依赖而失败，但 ruff 应该能工作）
pre-commit run --all-files ruff
```

### 6. 配置 MyPy（可选）

在项目根目录创建或修改 `mypy.ini`：

```ini
[mypy]
python_version = 3.10
warn_return_any = True
warn_unused_configs = True
disallow_untyped_defs = False
ignore_missing_imports = True

# 忽略无法安装的模块
[mypy-vllm.*]
ignore_missing_imports = True

[mypy-flash_attn.*]
ignore_missing_imports = True

[mypy-liger_kernel.*]
ignore_missing_imports = True

[mypy-tensorrt_llm.*]
ignore_missing_imports = True
```

## 常见问题

### Q: Import 错误怎么办？

A: 如果遇到 `ModuleNotFoundError`，检查：
1. 虚拟环境是否激活
2. IDE 是否使用了正确的 Python 解释器
3. 对于 CUDA 特定的模块（如 `vllm`, `flash_attn`），配置 `ignore_missing_imports = True`

### Q: 代码跳转不工作？

A: 确保：
1. 使用 `pip install -e .` 以可编辑模式安装了 verl
2. IDE 的索引已完成（可能需要几分钟）
3. Pylance/PyCharm 的类型检查已启用

### Q: 如何测试代码更改？

A: 运行 CPU 测试：
```bash
# 查找可在 CPU 上运行的测试
find tests -name "*test*on_cpu.py"

# 运行特定测试
pytest tests/path/to/test_on_cpu.py -v
```

大部分测试需要 GPU，所以你需要：
- 使用远程开发环境（SSH 到 Linux GPU 机器）
- 或通过 CI/CD 验证更改

### Q: 如何查看文档？

A: 构建本地文档：
```bash
cd docs
pip install -r requirements-docs.txt
make clean && make html
python -m http.server -d _build/html/
# 访问 http://localhost:8000
```

## 推荐工作流程

1. **本地开发：** 在 Mac 上编写代码，利用 IDE 的智能提示和类型检查
2. **代码审查：** 使用 `ruff` 进行格式化和 linting
3. **远程测试：** 通过 SSH 连接到 Linux GPU 机器进行实际测试
4. **或使用 CI：** 提交代码后，让 CI 系统运行完整测试

## 远程开发（可选）

如果需要实际运行和调试，推荐使用 VSCode Remote SSH：

1. 安装 "Remote - SSH" 插件
2. 连接到具有 GPU 的 Linux 服务器
3. 在远程环境中打开 verl 项目
4. 按照标准流程安装完整依赖：
   ```bash
   pip install -e .[test,vllm]
   ```

## 项目结构概览

```
verl/
├── verl/
│   ├── trainer/          # 训练器（PPO, GRPO 等）
│   ├── workers/          # 分布式 worker
│   │   ├── actor/        # Actor 模型
│   │   ├── rollout/      # 推理引擎（vLLM, SGLang）
│   │   ├── critic/       # Critic 模型
│   │   └── reward_manager/ # 奖励计算
│   ├── models/           # 模型实现
│   ├── utils/            # 工具函数
│   └── protocol.py       # 数据协议
├── examples/             # 示例训练脚本
├── tests/                # 测试
└── docs/                 # 文档

```

## 资源链接

- [官方文档](https://verl.readthedocs.io/)
- [贡献指南](../CONTRIBUTING.md)
- [安装指南](https://verl.readthedocs.io/en/latest/start/install.html)

---

**总结：** 虽然无法在 Mac 上实际运行训练，但通过正确配置开发环境，你可以获得良好的代码编辑体验，包括自动补全、类型检查、代码跳转等功能。对于实际测试，建议使用远程 GPU 服务器或 CI 系统。
