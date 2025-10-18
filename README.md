# 问候程序 (Greeting Program)

这是一个简单的中文问候程序。

## 功能特性

- 提供中文问候功能
- 支持带名字的个性化问候

## 使用方法

```python
from greeting import greet_zh_cn, greet_with_name_zh_cn

# 简单问候
print(greet_zh_cn())  # 输出: 你好

# 带名字的问候
print(greet_with_name_zh_cn("世界"))  # 输出: 你好，世界！
```

## 运行示例

```bash
python3 greeting.py
```
