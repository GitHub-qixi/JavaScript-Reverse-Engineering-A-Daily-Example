# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250911_58同城登录.py
@Author  ：lgx
@Date    ：2025/9/11 9:43 
@Desc    ：登录接口类型为document，找到点击登录位置发现绑定click事件，断点js发现立刻停止，由于长连接导致的只要断点就会停，无法定位到发登录包时的数据流，极验验证码
"""
