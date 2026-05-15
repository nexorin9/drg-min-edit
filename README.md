# DRG-MinEdit

DRG医嘱最小改动求解器。

## 项目说明

本工具用约束求解器(CSP)对给定患者当前医嘱集合，计算满足目标DRG分组条件的最小删/增医嘱，输出给主刀医生的改动建议清单。

## 核心功能

- 输入患者当前医嘱集合
- 输入目标DRG分组
- 输出最小改动建议（删除/新增医嘱）
- 彩色CLI输出

## 快速开始

```bash
pip install -r requirements.txt
python -m src.cli --help
python -m src.cli --demo
```

## 目录结构

```
drg-min-edit/
├── src/           # 核心代码
├── tests/         # 测试
├── data/          # 示例数据
└── scripts/       # 工具脚本
```

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |

## License

MIT

## 使用方法

### 演示模式
```bash
python -m src.cli --demo
```

### 单患者分析
```bash
python -m src.cli --patient-id P00001 --target-drg FR19
```

### 批量测试
```bash
python -m src.cli --batch 10 --target-drg FR19
```

### 可用DRG编码

| DRG编码 | 名称 | 权重 |
|---------|------|------|
| FR19 | 阑尾切除术伴严重并发症 | 4.8 |
| FR29 | 阑尾切除术不伴严重并发症 | 3.5 |
| FF11 | 心脏手术伴严重并发症 | 8.5 |
| FF19 | 心脏手术不伴严重并发症 | 6.5 |