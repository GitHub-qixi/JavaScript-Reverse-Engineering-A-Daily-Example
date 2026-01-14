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
from sympy.physics.quantum.qasm import get_index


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
        self.co.set_argument('--disable-blink-features=AutomationControlled')

        # 2. 禁用WebDriver标志
        self.co.set_argument('--disable-web-security')
        self.co.set_argument('--disable-features=IsolateOrigins,site-per-process')

        # 3. 启用图片加载（验证码必须）
        self.co.set_argument('--blink-settings=imagesEnabled=true')
        self.co.set_argument('--disable-images=false')
        self.co.new_env(True)  # 创建新的浏览器环境
        self.co.headless(on_off=is_headless)  # 是否开启无头模式
        self.browser = Chromium(self.co)
        self.page = self.browser.latest_tab  # 获取最新标签页
        self.cookies = {}

    def predict_base64(b64_image,username='yexiaoxuan', password='Jfb38709672', typeid='16' , imageback_path=None, timeout=60, retries=3):
        """
        使用 JSON + Base64 提交识别请求。
        - 当类型需要两张图时（如：18 缺口识别、1029/2029 背景匹配旋转、1033 拖动拼图），传入 imageback_path。
        - 注意：HTTP 超时时间建议设置为 60 秒（见文档要求）。
        """
        API_URL = "http://api.ttshitu.com"
        data = {"username": username, "password": password, "typeid": str(typeid), "image": b64_image}

        if imageback_path:
            with open(imageback_path, "rb") as fb:
                data["imageback"] = base64.b64encode(fb.read()).decode()

        for attempt in range(retries):
            resp = requests.post(f"{API_URL}/predict", json=data, timeout=timeout)
            result = resp.json()
            if result.get("success"):
                # 返回示例：{"result": "AXSZ", "id": "..."}
                return result["data"]
            msg = str(result.get("message", ""))
            # 人工不足/超时等情况重试，避免脚本卡死
            if any(x in msg for x in ["人工不足", "超时", "timeout", "请延长超时时间"]):
                time.sleep(2)
                continue
            return {"error": msg}
        return {"error": "重试仍失败"}

    def _9gong_slide(self):
        try:
            logger.info("开始处理 9 宫格滑动验证码...")

            # 2. 获取 Canvas 元素
            canvas = self.page.ele('x://canvas[@id="connect-canvas-circle"]', timeout=10)
            if not canvas:
                logger.error("未找到 Canvas")
                return

            # 获取 Canvas 视口绝对坐标和尺寸
            base_x, base_y = canvas.rect.viewport_location
            w, h = canvas.rect.size

            # 3. 计算 3x3 九宫格的中心点坐标
            grid_w = w / 3
            grid_h = h / 3
            points = []
            for row in range(3):
                for col in range(3):
                    # 相对坐标 (加入微小偏移模拟真人)
                    rel_x = grid_w * col + grid_w / 2 + random.uniform(-2, 2)
                    rel_y = grid_h * row + grid_h / 2 + random.uniform(-2, 2)
                    # 转换为视口绝对坐标 (x, y)
                    points.append((base_x + rel_x, base_y + rel_y))

            # 4. 设定路径索引 (这里需要根据实际验证码要求来，此处 0-8 代表九个位置)
            div_img = self.page.ele('x://div[@id="nocaptcha"]', timeout=10)
            img_base64 = div_img.get_screenshot(as_base64=True)
            print(f"data:image/png;base64,{img_base64}")  # 可直接用于 HTML <img> 标签
            indices = self.predict_base64(img_base64)
            print(indices)

            selected_points = [points[i] for i in indices]

            # 5. 使用 Actions 执行动作
            ac = self.page.actions

            # 步骤 A: 移动到起点坐标
            ac.move_to(selected_points[0])

            # 步骤 B: 按下鼠标不释放 (DrissionPage 中是 hold 而不是 click_and_hold)
            ac.hold()

            # 步骤 C: 依次滑过后续路径点
            for p in selected_points[1:]:
                # duration 控制滑动速度，增加仿真度
                ac.move_to(p, duration=random.uniform(0.15, 0.3))

            # 步骤 D: 松开鼠标
            ac.release()

            logger.info("9 宫格连线动作已发送")

        except Exception as e:
            logger.error(f"滑动验证码处理异常: {e}")

    def _shuiguo_slide(self,data):
        """处理滑动验证码"""
        try:
            logger.info("尝试处理滑动验证码...")
            slider = self.page.ele("#scratch-captcha-btn-icon")  # 滑块
            slider.hover()
            self.page.actions.hold(slider)  # 按住滑块

            tracks = self.get_tracks(150)  # 获取滑块轨迹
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
            logger.info(f"滑动结束")
            time.sleep(1)

        except Exception as e:
            logger.error(f"滑动验证码处理失败: {e}")

    def _zhihua_slide(self):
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

                time.sleep(random.uniform(0.3, 1.1))  # 模拟用户操作间隔
                self.page.actions.release()  # 释放滑块

                # 额外的细微抖动
                self.page.actions.move(
                    offset_x=random.randint(-2, 2),
                    offset_y=random.randint(-2, 2),
                    duration=0.05,
                )

                time.sleep(2)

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
                self.page.listen.start('/_____tmd_____/newslidecaptcha')  # 只监听URL包含'api/data'的请求
                self.page.get(url)  # 打开页面
                time.sleep(random.uniform(2, 4))  # 随机等待，避免被检测
                # 等待并获取匹配的请求
                packet = self.page.listen.wait()
                if packet:
                    print(f"响应体: {packet.response.body}")

                # 判断验证码类型执行滑动逻辑
                ele = self.page.wait.eles_loaded("x://span[contains(@id,'nc_1_n1z')]", timeout=10)
                # 直滑
                if ele:
                    logger.info("直滑滑块：...")
                    self._zhihua_slide()  # 处理滑块验证码
                ele_9gong = self.page.wait.eles_loaded(
                    "x://div[contains(@id,'nocaptcha')]//p[text()='请依次连出——']", timeout=10
                )
                # 9宫
                if ele_9gong:
                    logger.info("9宫滑块：...")
                    self._9gong_slide()  # 处理滑块验证码

                ele_shuigguogong = self.page.wait.eles_loaded(
                    "x://div[contains(@id,'nocaptcha')]//div[text()='亲，请按照说明进行验证哦']", timeout=10
                )
                # 水果
                if ele_shuigguogong:
                    logger.info("水果滑块：...")
                    self._shuiguo_slide(packet.response.body)  # 处理滑块验证码

                if self._detect_captcha():
                    logger.warning(
                        f"第 {attempt + 1} 次滑动验证失败，页面标题: {self.page.title}"
                    )

                    # 刷新页面后重试
                    if attempt < self.max_retries - 1:
                        logger.info("尝试刷新页面...")
                        self.page.refresh()
                        time.sleep(random.uniform(1, 3))
                else:
                    self.cookies = self.page.cookies().as_dict()
                    cookies_str = self.page.cookies().as_str()
                    if self.cookies['x5sec']:
                        logger.info(f"成功获取 Cookies的x5sec:{self.cookies['x5sec']}")
                        self.close()  # 关闭浏览器
                        return cookies_str
                    else:
                        logger.warning(
                            f"第 {attempt + 1} 次滑动验证失败，页面标题: {self.page.title}"
                        )

                        # 刷新页面后重试
                        if attempt < self.max_retries - 1:
                            logger.info("尝试刷新页面...")
                            self.page.refresh()
                            time.sleep(random.uniform(1, 3))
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
    print(cookies)
