
# AIMI 评估工具（Python 版）

这个小项目包含三部分：
1. `config.json`：模型参数配置（beta0 与各指标权重）。
2. `aimi_core.py`：核心计算逻辑（不依赖任何第三方库）。
3. `aimi_cli.py`：命令行版本，适合个人快速评估。
4. `app_streamlit.py`：基于 Streamlit 的 Web 界面版本，适合在局域网内给同事一起使用。

## 使用方式

### 1. 安装依赖

建议使用 Python 3.9+：

```bash
pip install -r requirements.txt
```

### 2. 使用命令行版本

```bash
python aimi_cli.py
```

按提示输入 0–1 之间的 7 个指标（直接回车使用默认值），会输出：
- Linear Score S
- P(High Performer)
- AIMI 指数 (0–100)

### 3. 使用 Web 版本（Streamlit）

```bash
streamlit run app_streamlit.py
```

启动后终端会给出一个本地地址，如：

```
Local URL: http://localhost:8501
```

在本机浏览器中打开该地址即可看到界面。
如果你在服务器上运行，可以将 `localhost` 替换为服务器 IP，在局域网内共享给其他同事使用。

### 4. 修改模型参数

所有模型参数都在 `config.json` 中，例如：

```json
{
  "beta0": -3.0,
  "betas": {
    "x1_scaling": 1.0,
    "x2_workflow": 1.5,
    "x3_objectives": 1.0,
    "x4_leadership": 1.2,
    "x5_best_practices": 1.0,
    "x6_budget_share": 0.8,
    "x7_functions_coverage": 0.7
  }
}
```

你可以根据企业实际情况调整 beta0 或各指标权重，命令行和 Web 版本都会自动读取最新配置。
