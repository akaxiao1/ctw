#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def greet_zh_cn():
    return "你好"

def greet_with_name_zh_cn(name):
    return f"你好，{name}！"

if __name__ == "__main__":
    print(greet_zh_cn())
    print(greet_with_name_zh_cn("朋友"))
