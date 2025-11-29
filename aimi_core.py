
import json
import math
from dataclasses import dataclass
from typing import Dict, Tuple

@dataclass
class AIMIParams:
    beta0: float
    betas: Dict[str, float]

def load_params(path: str = "config.json") -> AIMIParams:
    """
    从 JSON 配置文件加载参数。
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return AIMIParams(beta0=data["beta0"], betas=data["betas"])

def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))

def calc_aimi(params: AIMIParams,
              x1: float,
              x2: float,
              x3: float,
              x4: float,
              x5: float,
              x6: float,
              x7: float) -> Tuple[float, float, float]:
    """
    根据 7 个输入指标计算：
    - 线性得分 S
    - 成为高绩效 AI 项目的概率 P
    - AI 成熟度指数 AIMI (0-100)
    """
    xs = {
        "x1_scaling": x1,
        "x2_workflow": x2,
        "x3_objectives": x3,
        "x4_leadership": x4,
        "x5_best_practices": x5,
        "x6_budget_share": x6,
        "x7_functions_coverage": x7,
    }

    S = params.beta0
    for k, v in xs.items():
        S += params.betas.get(k, 0.0) * v

    P = sigmoid(S)
    AIMI = 100.0 * P
    return S, P, AIMI
