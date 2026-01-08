# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20260108_自动化过231验证码.py
@Author  ：lgx
@Date    ：2026/1/8 14:56 
@Desc    ：
"""
# -*- coding: utf-8 -*-
import time
import random
from loguru import logger
from DrissionPage import Chromium, ChromiumOptions


class DrissionHandler:
    def __init__(
            self, max_retries: int = 3, is_headless: bool = True,
    ):
        """
        初始化 Drission 浏览器
        :param max_retries: 最大重试次数
        :param is_headless:是否开启无头浏览器
        """
        self.max_retries = max_retries  # 失败时的最大重试次数
        self.co = ChromiumOptions()
        self.co.set_browser_path(
            "/usr/bin/chromium-browser"
        )  # 这里填你的 Chromium 路径
        self.co.set_argument("--no-sandbox")  # 运行无沙盒
        self.co.new_env(True)  # 创建新的浏览器环境
        self.co.no_imgs(True)  # 禁用图片加载
        self.co.headless(on_off=is_headless)  # 是否开启无头模式
        self.browser = Chromium(self.co)
        self.page = self.browser.latest_tab  # 获取最新标签页
        self.cookies = {}

    def _slide(self):
        """处理滑动验证码"""
        try:
            logger.info("尝试处理滑动验证码...")
            ele = self.page.wait.eles_loaded(
                "x://span[contains(@id,'nc_1_n1z')]", timeout=10
            )
            if ele:
                slider = self.page.ele("#nc_1_n1z")  # 滑块
                time.sleep(2)
                slider.hover()
                self.page.actions.hold(slider)  # 按住滑块

                tracks = self.get_tracks(300)  # 获取滑块轨迹
                logger.info(f"滑块轨迹: {tracks}")

                for i, x in enumerate(tracks[:-3]):  # 模拟滑动，留出3个点进行微调
                    self.page.actions.move(
                        offset_x=x if i == 0 else x - tracks[i - 1],
                        duration=random.uniform(0.05, 0.15),
                    )

                time.sleep(random.uniform(0.5, 1.2))  # 模拟用户操作间隔
                self.page.actions.release()  # 释放滑块

                # 额外的细微抖动
                self.page.actions.move(
                    offset_x=random.randint(-2, 2),
                    offset_y=random.randint(-2, 2),
                    duration=0.05,
                )

        except Exception as e:
            logger.error(f"滑动验证码处理失败: {e}")

    def ease_out_expo(self, t):
        """缓动函数，使滑动轨迹更自然"""
        return 1 - pow(2, -10 * t) if t != 1 else 1

    def get_tracks(self, distance):
        """
        生成滑动轨迹，模拟人类操作
        :param distance: 目标距离
        :return: 轨迹列表
        """
        tracks = []
        steps = int(distance / 4)
        for i in range(steps):
            tracks.append(round(self.ease_out_expo(i / steps) * distance))
        return tracks

    def get_cookies(self, url):
        """
        获取页面 cookies，增加重试机制
        :param url: 目标页面 URL
        :return: cookies 字典
        """
        for attempt in range(self.max_retries):
            try:
                logger.info(f"第 {attempt + 1} 次尝试获取 {url} 的 Cookies")
                self.page.get(url)  # 打开页面
                time.sleep(random.uniform(1, 3))  # 随机等待，避免被检测

                self._slide()  # 处理滑块验证码

                if not self._detect_captcha():
                    self.cookies = self.page.cookies().as_dict()
                    logger.info(f"成功获取 Cookies:{self.cookies}")
                    self.close()  # 关闭浏览器
                    return self.cookies
                else:
                    logger.warning(
                        f"第 {attempt + 1} 次滑动验证失败，页面标题: {self.page.title}"
                    )

                    # 刷新页面后重试
                    if attempt < self.max_retries - 1:
                        logger.info("尝试刷新页面...")
                        self.page.refresh()
                        time.sleep(random.uniform(2, 4))

            except Exception as e:
                logger.error(f"获取 Cookies 失败（第 {attempt + 1} 次）: {e}")

        raise Exception("滑动验证失败，超过最大重试次数")

    def _detect_captcha(self):
        """检测页面是否被拦截"""
        return self.page.title == "验证码拦截"

    def close(self):
        """关闭浏览器"""
        logger.info("关闭浏览器")
        self.browser.quit()


if __name__ == "__main__":
    url = "https://detail.1688.com/offer/702805077772.html"
    drission = DrissionHandler(is_headless=False)
    cookies = drission.get_cookies(url)