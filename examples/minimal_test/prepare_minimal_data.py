"""
创建最小测试数据集 - 仅用于跑通流程
"""
import os
import pandas as pd

# 创建输出目录
output_dir = os.path.expanduser("~/data/minimal_test")
os.makedirs(output_dir, exist_ok=True)

# 最小数据集 - 只有4条简单数学题
minimal_data = [
    {
        "data_source": "minimal_test",
        "prompt": [{"role": "user", "content": "What is 2 + 3? Let's think step by step and output the final answer after \"####\"."}],
        "ability": "math",
        "reward_model": {"style": "rule", "ground_truth": "5"},
        "extra_info": {"split": "train", "index": 0}
    },
    {
        "data_source": "minimal_test",
        "prompt": [{"role": "user", "content": "What is 7 - 4? Let's think step by step and output the final answer after \"####\"."}],
        "ability": "math",
        "reward_model": {"style": "rule", "ground_truth": "3"},
        "extra_info": {"split": "train", "index": 1}
    },
    {
        "data_source": "minimal_test",
        "prompt": [{"role": "user", "content": "What is 3 * 4? Let's think step by step and output the final answer after \"####\"."}],
        "ability": "math",
        "reward_model": {"style": "rule", "ground_truth": "12"},
        "extra_info": {"split": "train", "index": 2}
    },
    {
        "data_source": "minimal_test",
        "prompt": [{"role": "user", "content": "What is 10 / 2? Let's think step by step and output the final answer after \"####\"."}],
        "ability": "math",
        "reward_model": {"style": "rule", "ground_truth": "5"},
        "extra_info": {"split": "train", "index": 3}
    },
]

# 创建DataFrame并保存
train_df = pd.DataFrame(minimal_data)
test_df = pd.DataFrame(minimal_data[:2])  # 测试集用2条

train_df.to_parquet(os.path.join(output_dir, "train.parquet"))
test_df.to_parquet(os.path.join(output_dir, "test.parquet"))

print(f"数据已保存到 {output_dir}")
print(f"训练集: {len(train_df)} 条")
print(f"测试集: {len(test_df)} 条")
