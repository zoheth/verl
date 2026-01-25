"""
创建最小测试数据集 - 仅用于跑通流程
"""
import os
import random

import pandas as pd

# 创建输出目录
output_dir = os.path.expanduser("~/data/minimal_test")
os.makedirs(output_dir, exist_ok=True)


def generate_math_problems(num_problems: int, seed: int = 42) -> list[dict]:
    """生成简单数学题目"""
    random.seed(seed)
    problems = []

    operations = [
        ("addition", "+", lambda a, b: a + b),
        ("subtraction", "-", lambda a, b: a - b),
        ("multiplication", "*", lambda a, b: a * b),
        ("division", "/", lambda a, b: a // b),
    ]

    for i in range(num_problems):
        op_name, op_symbol, op_func = random.choice(operations)

        if op_name == "division":
            # 确保除法结果是整数
            b = random.randint(1, 12)
            result = random.randint(1, 12)
            a = b * result
        elif op_name == "subtraction":
            # 确保减法结果为正
            a = random.randint(5, 100)
            b = random.randint(1, a)
            result = op_func(a, b)
        elif op_name == "multiplication":
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            result = op_func(a, b)
        else:  # addition
            a = random.randint(1, 100)
            b = random.randint(1, 100)
            result = op_func(a, b)

        problem = {
            "data_source": "minimal_test",
            "prompt": [
                {
                    "role": "user",
                    "content": f'What is {a} {op_symbol} {b}? Let\'s think step by step and output the final answer after "####".',
                }
            ],
            "ability": "math",
            "reward_model": {"style": "rule", "ground_truth": str(result)},
            "extra_info": {"split": "train", "index": i},
        }
        problems.append(problem)

    return problems


# 生成数据集 - 训练集64条，测试集16条（都是8的倍数）
train_data = generate_math_problems(64, seed=42)
test_data = generate_math_problems(16, seed=123)

# 更新测试集的 split 和 index
for i, item in enumerate(test_data):
    item["extra_info"]["split"] = "test"
    item["extra_info"]["index"] = i

# 创建DataFrame并保存
train_df = pd.DataFrame(train_data)
test_df = pd.DataFrame(test_data)

train_df.to_parquet(os.path.join(output_dir, "train.parquet"))
test_df.to_parquet(os.path.join(output_dir, "test.parquet"))

print(f"数据已保存到 {output_dir}")
print(f"训练集: {len(train_df)} 条")
print(f"测试集: {len(test_df)} 条")
print("\n训练集示例:")
print(train_df.head(3).to_string())
