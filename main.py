# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：main.py
@Author  ：lgx
@Date    ：2025/9/16 10:21 
@Desc    ：
"""

from Crypto.PublicKey import RSA
from Crypto.Util.number import long_to_bytes
import binascii

# Step 1: 提供你的 n 和 e
n_hex = 'd3bcef1f00424f3261c89323fa8cdfa12bbac400d9fe8bb627e8d27a44bd5d59dce559135d678a8143beb5b8d7056c4e1f89c4e1f152470625b7b41944a97f02da6f605a49a93ec6eb9cbaf2e7ac2b26a354ce69eb265953d2c29e395d6d8c1cdb688978551aa0f7521f290035fad381178da0bea8f9e6adce39020f513133fb'

e_hex = '10001'  # 这是 65537 的十六进制

# Step 2: 转换为整数
n = int(n_hex, 16)
e = int(e_hex, 16)

# Step 3: 使用 PyCryptodome 构造 RSA 密钥对象
key = RSA.construct((n, e))

# Step 4: 导出为 PEM 格式
pem_public_key = key.export_key('PEM').decode('utf-8')

print(pem_public_key)
