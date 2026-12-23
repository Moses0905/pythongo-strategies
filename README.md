# PythonGO 期货策略库

无限易程序化版（PythonGO v2）策略代码、回测结果与学习记录。

## 目录结构

```
strategies/          ← 策略代码（按品种/策略名命名）
results/             ← 回测结果日志
stubs/               ← 本地编辑器用 pythongo stub（类型声明）
bt-run.sh            ← 一键传阿里云跑回测
```

## 工作流

1. 本地写策略 → `strategies/xxx.py`
2. 跑回测 → `./bt-run.sh strategies/xxx.py`
3. 结果拉回 → `results/bt_*.txt`
4. 提交 → `git add & commit & push`

## 分支策略

- `main` — 稳定版本
- 实验性策略开分支，验证通过后合回 main

## 红线

- 本仓库代码仅用于回测研究，**不涉及实盘执行**
- 实盘下单 = 御道专属权限