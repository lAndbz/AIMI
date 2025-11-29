
    """
    简单命令行版本：在终端里输入 7 个指标，输出 AIMI 结果。
    用法示例：
        python aimi_cli.py
    """
    from aimi_core import load_params, calc_aimi

    def ask_float(prompt: str, default: float) -> float:
        s = input(f"{prompt} [{default}]: ").strip()
        if not s:
            return default
        try:
            return float(s)
        except ValueError:
            print("输入无效，使用默认值。")
            return default

    def main():
        params = load_params()
        print("=== AI 成熟度指数（AIMI）命令行评估工具 ===")
        print("直接回车使用默认值。")

        x1 = ask_float("x1 规模化程度 (0-1)", 0.5)
        x2 = ask_float("x2 流程重构程度 (0-1)", 0.5)
        x3 = ask_float("x3 目标结构 (0-1)", 0.5)
        x4 = ask_float("x4 领导承诺 (0-1)", 0.6)
        x5 = ask_float("x5 最佳实践程度 (0-1)", 0.5)
        x6 = ask_float("x6 AI 预算占比归一化 (0-1)", 0.4)
        x7 = ask_float("x7 覆盖职能比例 (0-1)", 0.5)

        S, P, AIMI = calc_aimi(load_params(), x1, x2, x3, x4, x5, x6, x7)
        print("\n--- 结果 ---")
        print(f"Linear Score S = {S:.4f}")
        print(f"P(High Performer) = {P:.4%}")
        print(f"AIMI 指数 = {AIMI:.2f}")

    if __name__ == "__main__":
        main()
