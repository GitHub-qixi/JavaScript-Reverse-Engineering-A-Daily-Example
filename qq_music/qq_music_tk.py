import subprocess
import json
import execjs
from functools import partial
import os
import requests
import base64
import time
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from threading import Thread
from datetime import datetime
import calendar

from pprint import pprint
from prettytable import PrettyTable

os_path = os.getcwd() + '/QQ音乐歌曲/'
if not os.path.exists(os_path):
    os.mkdir(os_path)

subprocess.Popen = partial(subprocess.Popen, encoding="utf-8")

headers = {
    "accept": "application/octet-stream",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "cache-control": "no-cache",
    "content-type": "text/plain",
    "origin": "https://y.qq.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://y.qq.com/",
    "sec-ch-ua": "\"Microsoft Edge\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0"
}

def get_lunar_date():
    """简单的农历计算函数"""
    # 这里使用一个简化的农历计算方法
    # 实际应用中可以使用更精确的农历库如lunarcalendar
    current_date = datetime.now()

    # 农历月份和日期的简化计算（仅作为示例）
    # 这里使用一个近似算法，实际农历计算更复杂
    lunar_info = [
        0x04bd8, 0x04ae0, 0x0a570, 0x054d5, 0x0d260, 0x0d950, 0x16554, 0x056a0, 0x09ad0, 0x055d2,
        0x04ae0, 0x0a5b6, 0x0a4d0, 0x0d250, 0x1d255, 0x0b540, 0x0d6a0, 0x0ada2, 0x095b0, 0x14977,
        0x04970, 0x0a4b0, 0x0b4b5, 0x06a50, 0x06d40, 0x1ab54, 0x02b60, 0x09570, 0x052f2, 0x04970,
        0x06566, 0x0d4a0, 0x0ea50, 0x06e95, 0x05ad0, 0x02b60, 0x186e3, 0x092e0, 0x1c8d7, 0x0c950,
        0x0d4a0, 0x1d8a6, 0x0b550, 0x056a0, 0x1a5b4, 0x025d0, 0x092d0, 0x0d2b2, 0x0a950, 0x0b557
    ]

    lunar_months = ["正", "二", "三", "四", "五", "六", "七", "八", "九", "十", "冬", "腊"]
    lunar_days = ["初一", "初二", "初三", "初四", "初五", "初六", "初七", "初八", "初九", "初十",
                  "十一", "十二", "十三", "十四", "十五", "十六", "十七", "十八", "十九", "二十",
                  "廿一", "廿二", "廿三", "廿四", "廿五", "廿六", "廿七", "廿八", "廿九", "三十"]

    # 简化的农历计算，仅作为示例
    year = current_date.year
    month = current_date.month
    day = current_date.day

    # 这里使用一个简单的映射，实际农历计算更复杂
    # 为了演示，我们使用一个简化的方法
    offset = (year - 2000) % 50
    lunar_month = lunar_months[(month + offset) % 12]
    lunar_day = lunar_days[(day + offset) % 30]

    # 判断是否为闰月（简化处理）
    is_leap = (offset % 3 == 0) and (month > 6)
    leap_str = "闰" if is_leap else ""

    return f"农历{leap_str}{lunar_month}月{lunar_day}"

def getsign(form):
    form = json.dumps(form)
    cmd = ["node", "qq_music/qq.js", form]
    text = subprocess.check_output(cmd).strip()
    sign = text.split('\n')[0]
    key = text.split('\n')[1]
    return sign, key

def search(keyword, pagenum=1, use_cookies=None):
    # 使用传入的cookies，默认为空字典
    cookies_to_use = use_cookies if use_cookies is not None else {}

    form = {
        "comm": {"cv": 4747474, "ct": 24, "format": "json", "inCharset": "utf-8", "outCharset": "utf-8", "notice": 0,
                 "platform": "yqq.json", "needNewCode": 1, "uin": "1152921505341343322", "g_tk_new_20200303": 814268477,
                 "g_tk": 814268477},
        "req_1": {"method": "DoSearchForQQMusicDesktop", "module": "music.search.SearchCgiService",
                  "param": {"remoteplace": "txt.yqq.center", "search_type": 0,
                            "query": keyword, "page_num": pagenum, "num_per_page": 10}}}
    sign, key = getsign(form)
    params = {
        "_": str(int(time.time() * 1000)),
        "encoding": "ag-1",
        "sign": sign
    }
    url = "https://u6.y.qq.com/cgi-bin/musics.fcg"
    response = requests.post(url, headers=headers, cookies=cookies_to_use, params=params, data=key)

    # 检查响应状态
    if response.status_code != 200:
        raise Exception(f"API请求失败，状态码: {response.status_code}")

    # 检查响应内容
    if not response.content:
        raise Exception("API返回空响应")

    content = list(response.content)
    with open('qq_music/jiemi.js', 'r', encoding='utf-8') as f:
        js_code = f.read()
    ctx = execjs.compile(js_code)
    result = ctx.call('encrypt', content)

    # 检查解密后结果
    if not result:
        raise Exception("解密结果为空")

    # 检查API返回错误信息
    if 'code' in result and result['code'] != 0:
        error_msg = result.get('code', '未知错误')
        raise Exception(f"API返回错误: {error_msg}")

    # 检查响应结构
    if 'req_1' not in result:
        raise Exception("API响应格式异常: 缺少req_1字段")

    if 'data' not in result['req_1'] or 'body' not in result['req_1']['data']:
        raise Exception("API响应格式异常: 缺少data或body字段")

    if 'song' not in result['req_1']['data']['body']:
        raise Exception("API响应格式异常: 缺少song字段")

    song_info = result['req_1']['data']['body']['song']

    # 检查是否有搜索结果
    if 'list' not in song_info or not song_info['list']:
        return [], 0  # 没有搜索结果，返回空列表和0页数

    # 获取总页数信息
    total_pages = 0
    total_songs = 0
    num_per_page = 10  # 默认值

    # 尝试从响应中获取总歌曲数和每页数量
    if 'totalnum' in song_info:
        total_songs = song_info['totalnum']
    if 'num_per_page' in song_info:
        num_per_page = song_info['num_per_page']

    # 如果能获取到total_songs和num_per_page，则计算总页数
    if total_songs > 0 and num_per_page > 0:
        total_pages = (total_songs + num_per_page - 1) // num_per_page
    else:
        # 如果无法获取到总数，我们可以尝试通过测试下一页来估算总页数
        # 但为了性能考虑，我们先设置为1页，让搜索函数更快
        total_pages = 1

    song_list = song_info['list']
    info = []
    # 遍历所有歌曲，不只是从索引1开始，以确保获取所有结果
    for index in song_list:
        # 检查必要字段是否存在
        if 'mid' not in index or 'id' not in index or 'title' not in index or 'singer' not in index or not index['singer']:
            continue  # 跳过不完整的歌曲信息

        songMID = index['mid']
        songID = index['id']
        albumMid = index.get('album', {}).get('mid', '')
        title = index['title']
        name = index['singer'][0]['name']

        dit = {"songMID": songMID, "songID": songID, "albumMid": albumMid, "title": title, "name": name}
        info.append(dit)

    return info, total_pages

def get_audio(songMID, songID, albumMid, use_cookies=None):
    # 使用传入的cookies，默认为空字典
    cookies_to_use = use_cookies if use_cookies is not None else {}

    audio_data = {
        "comm": {"cv": 4747474, "ct": 24, "format": "json", "inCharset": "utf-8", "outCharset": "utf-8", "notice": 0,
                 "platform": "yqq.json", "needNewCode": 1, "uin": "1152921505341343322", "g_tk_new_20200303": 814268477,
                 "g_tk": 814268477},
        "req_1": {"module": "music.musichallSong.PlayLyricInfo", "method": "GetPlayLyricInfo",
                  "param": {"songMID": songMID, "songID": songID}},
        "req_2": {"method": "GetCommentCount", "module": "music.globalComment.GlobalCommentRead",
                  "param": {"request_list": [{"biz_type": 1, "biz_id": f"{songID}", "biz_sub_type": 0}]}},
        "req_3": {"module": "music.musichallAlbum.AlbumInfoServer", "method": "GetAlbumDetail",
                  "param": {"albumMid": albumMid}}, "req_4": {"module": "music.vkey.GetEVkey", "method": "GetUrl",
                                                              "param": {"guid": "225418138", "songmid": [songMID],
                                                                        "songtype": [0], "uin": "1152921505341343322",
                                                                        "loginflag": 1, "platform": "20", "xcdn": 1,
                                                                        "qdesc": "lq96kOgg"}}}
    linksign, linkkey = getsign(audio_data)
    link = "https://u6.y.qq.com/cgi-bin/musics.fcg"
    link_params = {
        "_": str(int(time.time() * 1000)),
        "encoding": "ag-1",
        "sign": linksign
    }
    response = requests.post(link, headers=headers, cookies=cookies_to_use, params=link_params, data=linkkey)
    content = list(response.content)
    with open('qq_music/jiemi.js', 'r', encoding='utf-8') as f:
        js_code = f.read()
    ctx = execjs.compile(js_code)
    result = ctx.call('encrypt', content)
    audio_url = result['req_4']['data']['midurlinfo'][0]['xcdnurl']
    return audio_url

def sanitize_filename(filename):
    # 替换Windows不支持的字符
    illegal_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    for char in illegal_chars:
        filename = filename.replace(char, '_')
    return filename.strip()

def save_song(url, name, title):
    safe_name = sanitize_filename(name)
    safe_title = sanitize_filename(title)

    # 创建歌手文件夹
    singer_folder = os_path + safe_name
    if not os.path.exists(singer_folder):
        os.makedirs(singer_folder)

    # 在歌手文件夹中保存歌曲
    file_path = os.path.join(singer_folder, f"{safe_name}--{safe_title}.mp3")
    data = requests.get(url, headers=headers).content
    with open(file_path, 'wb') as f:
        f.write(data)
    return f"歌曲 ：{safe_name} -{safe_title} - - 下载完成"

class QQMusicDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("QQ音乐下载器")  # 设置固定标题
        self.root.geometry("850x750")
        # 初始化变量
        self.current_keyword = ""
        self.total_pages = 0
        self.search_results = {}

        # 创建界面
        self.create_widgets()

        # 设置定时器，每秒更新一次时间显示
        self.update_time_timer()

    def update_time_display(self):
        """更新时间显示，包含当前时间、星期和农历信息"""
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 获取星期几
        weekday = datetime.now().weekday()
        weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
        weekday_str = weekdays[weekday]

        # 获取农历信息
        lunar_date = get_lunar_date()

        # 更新时间标签
        self.time_label.config(text=f"{current_time} {weekday_str} {lunar_date}")

    def update_time_timer(self):
        """定时更新时间显示"""
        self.update_time_display()
        # 每秒更新一次
        self.root.after(1000, self.update_time_timer)

    def create_widgets(self):
        # 创建顶部框架，用于显示时间信息
        top_frame = ttk.Frame(self.root)
        top_frame.pack(fill="x", padx=10, pady=5)

        # 创建时间标签，靠右显示
        self.time_label = ttk.Label(top_frame, text="", font=("Arial", 12))
        self.time_label.pack(side="right", padx=5)

        # 初始更新时间显示
        self.update_time_display()

        # Cookies输入区域
        cookies_frame = ttk.LabelFrame(self.root, text="Cookies设置-浏览器登录QQ音乐F12点击network刷新下页面，点击第一个页面，找到cookies双击复制下，点击文本框自动粘帖")
        cookies_frame.pack(fill="x", padx=10, pady=5)

        self.cookies_text = scrolledtext.ScrolledText(cookies_frame, width=100, height=2)
        self.cookies_text.pack(fill="x", padx=5, pady=5)
        # 设置默认cookies文本
        default_cookies = "ts_uid=885560536; RK=BOnZhaf75v; ptcz=504c023335c8bddd3c2a9b1afb43584bb8b2380b558ae34a8974c5ba8c4c87cc; pgv_pvid=781480164; yyb_muid=2EF66898AFD462E120A47B58AEFA63AC; fqm_pvqid=235cd264-b12b-4977-a9fb-256434e665ac; fqm_sessionid=da6ea88c-9aa6-46a9-a2f9-f21eb98e845d; pgv_info=ssid=s8015072296; login_type=2; music_ignore_pskey=202306271436Hn@vBj; ts_refer=i.y.qq.com/; qqmusic_key=W_X_63B0ataXp5fBXoD_L_6Bc67Bv4swfAXauZmHy5s3lKKovvPL8Usl0cYJcZHTJ3VAe-uZ0tg_bqgjHJ2sUKl_zFs7yvvqBkw; tmeLoginType=1; wxunionid=oqFLxstqDWJrzmvDXtoNyeziQ-Cg; qm_keyst=W_X_63B0ataXp5fBXoD_L_6Bc67Bv4swfAXauZmHy5s3lKKovvPL8Usl0cYJcZHTJ3VAe-uZ0tg_bqgjHJ2sUKl_zFs7yvvqBkw; psrf_qqrefresh_token=; psrf_qqopenid=; wxuin=1152921505341343322; euin=oK6kowEAoK4z7KoPoKoPoioAoc**; psrf_qqunionid=; wxopenid=opCFJw1cF6gdt60nT66JAN_22bgI; wxrefresh_token=99_HJzShyRDu4JZqjz-gBmv1gW8OtWBSEKM3cHAw3RI3tiRKGTlWzcJtropNRv3tMZMpC5oE5ROgq-hy11R6kxhK0xAOovWx0dH9V9cAv-ASXI; psrf_qqaccess_token=; ts_last=y.qq.com/n/ryqq_v2/search"
        self.cookies_text.insert(1.0, default_cookies)

        # 绑定鼠标点击事件
        self.cookies_text.bind("<Button-1>", self.paste_cookies)

        # 搜索区域
        search_frame = ttk.LabelFrame(self.root, text="搜索")
        search_frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(search_frame, text="歌手名称:").pack(side="left", padx=5)
        self.keyword_entry = ttk.Entry(search_frame, width=20)
        self.keyword_entry.pack(side="left", padx=5)

        ttk.Label(search_frame, text="最大搜索页数:").pack(side="left", padx=5)
        self.max_pages_entry = ttk.Entry(search_frame, width=10)
        self.max_pages_entry.pack(side="left", padx=5)
        self.max_pages_entry.insert(0, "5")  # 默认值为5

        self.search_btn = ttk.Button(search_frame, text="搜索", command=self.search_music, style="Search.TButton")
        self.search_btn.pack(side="left", padx=5)

        # 搜索结果信息
        info_frame = ttk.Frame(self.root)
        info_frame.pack(fill="x", padx=10)

        ttk.Label(info_frame, text="总页数:").pack(side="left", padx=5)
        self.total_pages_label = ttk.Label(info_frame, text="0")
        self.total_pages_label.pack(side="left", padx=5)

        ttk.Label(info_frame, text="当前页:").pack(side="left", padx=5)
        self.page_combobox = ttk.Combobox(info_frame, width=10)
        self.page_combobox.pack(side="left", padx=5)
        self.page_combobox.bind("<<ComboboxSelected>>", self.show_page_songs)

        # 歌曲列表区域
        list_frame = ttk.LabelFrame(self.root, text="歌曲列表")
        list_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.songs_text = scrolledtext.ScrolledText(list_frame, width=100, height=13)
        self.songs_text.pack(fill="both", expand=True, padx=5, pady=5)

        # 下载区域
        download_frame = ttk.LabelFrame(self.root, text="下载")
        download_frame.pack(fill="x", padx=10, pady=10)

        # 批量下载
        batch_frame = ttk.Frame(download_frame)
        batch_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(batch_frame, text="批量下载(页码，用逗号分隔):").pack(side="left", padx=5)
        self.batch_entry = ttk.Entry(batch_frame, width=30)
        self.batch_entry.pack(side="left", padx=5)

        self.batch_download_btn = ttk.Button(batch_frame, text="批量下载", command=self.batch_download, style="Batch.TButton")
        self.batch_download_btn.pack(side="left", padx=5)

        # 全部下载
        self.all_download_btn = ttk.Button(download_frame, text="全部下载", command=self.all_download, style="All.TButton")
        # self.all_download_btn.pack(padx=5, pady=5)
        self.all_download_btn.pack( side='left', padx=5)

        # 下载日志
        log_frame = ttk.LabelFrame(self.root, text="下载日志")
        log_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.log_text = scrolledtext.ScrolledText(log_frame, width=100, height=10)
        self.log_text.pack(fill="both", expand=True, padx=5, pady=5)

    def paste_cookies(self, event):
        try:
            # 获取剪贴板内容
            clipboard_content = self.root.clipboard_get()
            if clipboard_content:
                # 清空当前内容并插入剪贴板内容
                self.cookies_text.delete(1.0, tk.END)
                self.cookies_text.insert(1.0, clipboard_content)
            else:
                messagebox.showwarning("警告", "剪贴板为空，请先在浏览器中复制cookies")
        except tk.TclError:
            messagebox.showwarning("警告", "剪贴板为空，请先在浏览器中复制cookies")

    def parse_cookies(self, cookies_str):
        """
        解析cookies字符串，支持多种格式
        """
        cookies_dict = {}

        # 按分号分割
        pairs = cookies_str.split(';')

        for pair in pairs:
            pair = pair.strip()
            if '=' in pair:
                key, value = pair.split('=', 1)
                cookies_dict[key.strip()] = value.strip()

        return cookies_dict

    def search_music(self):
        # 解析cookies
        cookies_str = self.cookies_text.get(1.0, tk.END).strip()
        use_cookies = self.parse_cookies(cookies_str) if cookies_str else {}

        keyword = self.keyword_entry.get().strip()
        if not keyword:
            messagebox.showwarning("警告", "请输入歌手名称")
            return

        # 获取用户设置的最大搜索页数
        max_pages_str = self.max_pages_entry.get().strip()
        if not max_pages_str or not max_pages_str.isdigit():
            max_pages = 10  # 默认值
        else:
            max_pages = min(int(max_pages_str), 100)  # 限制最大值不超过100，防止过度请求

        self.current_keyword = keyword
        self.search_btn.config(state="disabled")
        self.log_text.insert(tk.END, f"正在搜索歌手: {keyword}...\n")
        self.log_text.see(tk.END)

        # 使用线程进行搜索，避免界面卡顿
        def search_thread():
            try:
                # 先获取第一页结果以获取总页数
                songs, total_pages = search(keyword, 1, use_cookies=use_cookies)

                # 如果API返回的总页数是1，我们尝试检查是否还有更多页
                if total_pages == 1:
                    self.log_text.insert(tk.END, f"正在检查是否有更多搜索结果，最大搜索 {max_pages} 页...\n")
                    # 尝试获取第2页，看是否有结果
                    try:
                        next_page_songs, _ = search(keyword, 2, use_cookies=use_cookies)
                        if next_page_songs:  # 如果第2页有结果
                            # 继续检查第3页到用户设定的最大页数
                            additional_pages = 1
                            for page in range(3, max_pages + 1):  # 检查第3到最大页数
                                try:
                                    more_songs, _ = search(keyword, page, use_cookies=use_cookies)
                                    if more_songs:
                                        additional_pages += 1
                                    else:
                                        break  # 如果某页没有结果，就停止检查
                                except:
                                    break  # 如果请求失败，停止检查
                            total_pages = 1 + additional_pages
                    except:
                        pass  # 如果检查失败，保持原来的页数

                self.total_pages = total_pages
                self.total_pages_label.config(text=str(total_pages))

                # 更新页面选择下拉框
                self.page_combobox['values'] = [str(i) for i in range(1, total_pages + 1)]
                if total_pages > 0:
                    self.page_combobox.current(0)
                    self.search_results[1] = songs  # 缓存第一页结果
                    self.show_page_songs(None)

                self.log_text.insert(tk.END, f"搜索完成，共找到 {total_pages} 页结果，{len(songs)} 首歌曲\n")
            except Exception as e:
                messagebox.showerror("错误", f"搜索失败: {str(e)}")
                self.log_text.insert(tk.END, f"搜索失败: {str(e)}\n")
                # 打印详细错误信息以便调试
                import traceback
                traceback.print_exc()
            finally:
                self.search_btn.config(state="normal")
                self.log_text.see(tk.END)

        Thread(target=search_thread).start()

    def show_page_songs(self, event):
        # 解析cookies
        cookies_str = self.cookies_text.get(1.0, tk.END).strip()
        use_cookies = self.parse_cookies(cookies_str) if cookies_str else {}

        page_str = self.page_combobox.get()
        if not page_str:
            return

        page = int(page_str)

        # 检查是否已经缓存了该页的结果
        if page not in self.search_results:
            self.log_text.insert(tk.END, f"正在加载第 {page} 页歌曲...\n")
            self.log_text.see(tk.END)

            try:
                songs, _ = search(self.current_keyword, page, use_cookies=use_cookies)
                self.search_results[page] = songs
            except Exception as e:
                messagebox.showerror("错误", f"加载页面失败: {str(e)}")
                self.log_text.insert(tk.END, f"加载页面失败: {str(e)}\n")
                # 打印详细错误信息以便调试
                import traceback
                traceback.print_exc()
                return

        songs = self.search_results[page]

        # 显示歌曲列表
        self.songs_text.delete(1.0, tk.END)
        self.songs_text.insert(tk.END, f"第 {page} 页歌曲列表 (共{len(songs)}首):\n\n")
        if songs:
            for i, song in enumerate(songs):
                self.songs_text.insert(tk.END, f"{i + 1}. {song['title']} - {song['name']}\n")
        else:
            self.songs_text.insert(tk.END, "没有找到相关歌曲\n")

    def batch_download(self):
        # 解析cookies
        cookies_str = self.cookies_text.get(1.0, tk.END).strip()
        use_cookies = self.parse_cookies(cookies_str) if cookies_str else {}

        pages_str = self.batch_entry.get().strip()
        if not pages_str:
            messagebox.showwarning("警告", "请输入要下载的页码")
            return

        # 解析页码，支持中文逗号和英文逗号
        pages = []
        # 将中文逗号替换为英文逗号，然后分割
        pages_str = pages_str.replace('，', ',')
        for page_str in pages_str.split(","):
            page_str = page_str.strip()
            if page_str.isdigit():
                page = int(page_str)
                if 1 <= page <= self.total_pages:
                    pages.append(page)

        if not pages:
            messagebox.showwarning("警告", "请输入有效的页码")
            return

        self.batch_download_btn.config(state="disabled")
        self.all_download_btn.config(state="disabled")

        def download_thread():
            try:
                for page in pages:
                    # 检查是否已经缓存了该页的结果
                    if page not in self.search_results:
                        self.log_text.insert(tk.END, f"正在加载第 {page} 页歌曲...\n")
                        self.log_text.see(tk.END)
                        songs, _ = search(self.current_keyword, page, use_cookies=use_cookies)
                        self.search_results[page] = songs
                    else:
                        songs = self.search_results[page]

                    # 下载该页的所有歌曲
                    for song in songs:
                        self.log_text.insert(tk.END, f"正在下载: {song['title']} - {song['name']}...\n")
                        self.log_text.see(tk.END)

                        try:
                            audio_url = get_audio(song['songMID'], song['songID'], song['albumMid'], use_cookies=use_cookies)
                            result = save_song(audio_url, song['name'], song['title'])
                            self.log_text.insert(tk.END, f"{result}\n")
                        except Exception as e:
                            self.log_text.insert(tk.END, f"下载失败: {str(e)}\n")

                        self.log_text.see(tk.END)
                        time.sleep(1)  # 避免请求过快
            except Exception as e:
                messagebox.showerror("错误", f"批量下载失败: {str(e)}")
                self.log_text.insert(tk.END, f"批量下载失败: {str(e)}\n")
            finally:
                self.batch_download_btn.config(state="normal")
                self.all_download_btn.config(state="normal")
                self.log_text.see(tk.END)

        Thread(target=download_thread).start()

    def all_download(self):
        # 解析cookies
        cookies_str = self.cookies_text.get(1.0, tk.END).strip()
        use_cookies = self.parse_cookies(cookies_str) if cookies_str else {}

        if self.total_pages == 0:
            messagebox.showwarning("警告", "请先搜索歌曲")
            return

        self.batch_download_btn.config(state="disabled")
        self.all_download_btn.config(state="disabled")

        def download_thread():
            try:
                for page in range(1, self.total_pages + 1):
                    # 检查是否已经缓存了该页的结果
                    if page not in self.search_results:
                        self.log_text.insert(tk.END, f"正在加载第 {page} 页歌曲...\n")
                        self.log_text.see(tk.END)
                        songs, _ = search(self.current_keyword, page, use_cookies=use_cookies)
                        self.search_results[page] = songs
                    else:
                        songs = self.search_results[page]

                    # 下载该页的所有歌曲
                    for song in songs:
                        self.log_text.insert(tk.END, f"正在下载: {song['title']} - {song['name']}...\n")
                        self.log_text.see(tk.END)

                        try:
                            audio_url = get_audio(song['songMID'], song['songID'], song['albumMid'], use_cookies=use_cookies)
                            result = save_song(audio_url, song['name'], song['title'])
                            self.log_text.insert(tk.END, f"{result}\n")
                        except Exception as e:
                            self.log_text.insert(tk.END, f"下载失败: {str(e)}\n")

                        self.log_text.see(tk.END)
                        time.sleep(1)  # 避免请求过快
            except Exception as e:
                messagebox.showerror("错误", f"全部下载失败: {str(e)}")
                self.log_text.insert(tk.END, f"全部下载失败: {str(e)}\n")
            finally:
                self.batch_download_btn.config(state="normal")
                self.all_download_btn.config(state="normal")
                self.log_text.see(tk.END)

        Thread(target=download_thread).start()
if __name__ == "__main__":
    root = tk.Tk()
    app = QQMusicDownloader(root)
    root.mainloop()