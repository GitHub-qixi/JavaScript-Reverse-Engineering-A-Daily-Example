# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20260425_西安理工大学.py
@Author  ：lgx
@Date    ：2026/04/25 10:00 
@Desc    ：西安理工大学教务系统登录，包含加密编码和登录流程
"""
import json
import requests
from loguru import logger
from urllib.parse import urlencode


class XAUTLoginSpider:
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
            'Accept': 'text/plain, */*; q=0.01',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Cache-Control': 'no-cache',
            'Pragma': 'no-cache',
            'Origin': 'https://jwgl.xaut.edu.cn',
            'Referer': 'https://jwgl.xaut.edu.cn/Logon.do?method=logon',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'X-Requested-With': 'XMLHttpRequest',
            'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
        }
    
    def get_scode_sxh(self):
        """
        第一步：获取加密所需的 scode 和 sxh
        :return: scode 和 sxh 字符串
        """
        url = 'https://jwgl.xaut.edu.cn/Logon.do?method=logon&flag=sess'
        
        try:
            response = self.session.get(url, headers=self.headers)
            data_str = response.text
            logger.info(f"获取到的原始数据: {data_str}")
            
            # 解析 scode 和 sxh
            parts = data_str.split("#")
            if len(parts) != 2:
                raise ValueError(f"数据格式错误，期望格式: scode#sxh，实际: {data_str}")
            
            scode = parts[0]
            sxh = parts[1]
            
            logger.info(f"scode: {scode}")
            logger.info(f"sxh: {sxh}")
            
            return scode, sxh
        except Exception as e:
            logger.error(f"获取 scode 和 sxh 失败: {e}")
            raise
    
    def encode_credentials(self, user_account, user_password, scode, sxh):
        """
        第二步：调用 Node.js 服务进行加密编码
        :param user_account: 用户账号
        :param user_password: 用户密码
        :param scode: 从服务器获取的 scode
        :param sxh: 从服务器获取的 sxh
        :return: 加密后的 encoded 字符串
        """
        params = {
            'userAccount': user_account,
            'userPassword': user_password,
            'scode': scode,
            'sxh': sxh
        }
        
        try:
            # 调用本地 Node.js 服务
            response = requests.post(
                url="http://localhost:3000/xaut",
                json=params
            )
            
            if response.status_code == 200:
                encoded = response.text
                logger.info(f"成功获取加密结果: {encoded}")
                return encoded
            else:
                logger.error(f"Node.js 服务返回错误: {response.status_code}, {response.text}")
                return None
        except Exception as e:
            logger.error(f"调用 JS 服务失败: {e}")
            return None
    
    def login(self, user_account, user_password):
        """
        第三步：执行登录流程
        :param user_account: 用户账号
        :param user_password: 用户密码
        :return: 登录结果
        """
        try:
            # 1. 获取 scode 和 sxh
            scode, sxh = self.get_scode_sxh()
            
            # 2. 调用加密服务生成 encoded
            encoded = self.encode_credentials(user_account, user_password, scode, sxh)
            
            if not encoded:
                logger.error("加密失败，无法继续登录")
                return False
            
            # 3. 构造登录请求
            login_url = 'https://jwgl.xaut.edu.cn/Logon.do?method=logon'
            
            # 更新请求头
            login_headers = self.headers.copy()
            login_headers.update({
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'Content-Type': 'application/x-www-form-urlencoded',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Upgrade-Insecure-Requests': '1',
            })
            
            # 构造表单数据
            form_data = {
                'userAccount': user_account,
                'userPassword': '',  # 密码字段为空，使用 encoded
                'encoded': encoded
            }
            
            logger.info(f"发送登录请求，账号: {user_account}")
            
            # 4. 发送登录请求
            response = self.session.post(login_url, headers=login_headers, data=form_data)
            login_result = response.text
            
            logger.info(f"登录响应: {login_result[:500]}...")  # 只打印前500字符
            
            # 5. 检查登录是否成功（根据实际情况调整判断逻辑）
            if 'success' in login_result.lower() or len(login_result) > 100:
                logger.success("✅ 登录成功！")
                return True
            else:
                logger.warning("⚠️ 登录可能失败，请检查响应内容")
                return False
                
        except Exception as e:
            logger.error(f"登录过程出错: {e}")
            return False
    
    def run(self, user_account, user_password):
        """
        运行爬虫主流程
        :param user_account: 用户账号
        :param user_password: 用户密码
        """
        logger.info("=" * 50)
        logger.info("开始西安理工大学教务系统登录流程")
        logger.info("=" * 50)
        
        success = self.login(user_account, user_password)
        
        if success:
            logger.info("登录流程完成，可以继续进行后续操作")
            # 在这里可以继续抓取其他页面数据
        else:
            logger.error("登录失败，请检查账号密码或网络连接")


if __name__ == '__main__':
    # 配置日志
    logger.add("logs/xaut_login_{time}.log", rotation="1 MB", encoding="utf-8")
    
    # 创建爬虫实例
    spider = XAUTLoginSpider()
    
    # 设置账号密码（请替换为真实账号密码）
    USER_ACCOUNT = "12345"
    USER_PASSWORD = "12345"
    
    # 运行登录流程
    spider.run(USER_ACCOUNT, USER_PASSWORD)
