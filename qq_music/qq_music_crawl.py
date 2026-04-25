import subprocess
import json
import execjs
from functools import  partial
import os
import requests
import base64
import time
import sys

from pprint import pprint
from prettytable import PrettyTable

os_path= os.getcwd() + '/QQ音乐歌曲/'
if not os.path.exists(os_path):
    os.mkdir(os_path)

# 修复Windows下的编码问题
if sys.platform == 'win32':
    import subprocess
    original_popen = subprocess.Popen

    class FixedPopen(original_popen):
        def __init__(self, *args, **kwargs):
            # 移除encoding参数，使用universal_newlines
            kwargs.pop('encoding', None)
            kwargs['universal_newlines'] = True
            kwargs['errors'] = 'ignore'
            super().__init__(*args, **kwargs)

    subprocess.Popen = FixedPopen
    subprocess.Popen = partial(subprocess.Popen, encoding="utf-8", errors='ignore')
 
 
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
# cookies = {
#     "ts_uid": "885560536",
#     "RK": "BOnZhaf75v",
#     "ptcz": "504c023335c8bddd3c2a9b1afb43584bb8b2380b558ae34a8974c5ba8c4c87cc",
#     "pgv_pvid": "781480164",
#     "yyb_muid": "2EF66898AFD462E120A47B58AEFA63AC",
#     "fqm_pvqid": "235cd264-b12b-4977-a9fb-256434e665ac",
#     "fqm_sessionid": "da6ea88c-9aa6-46a9-a2f9-f21eb98e845d",
#     "pgv_info": "ssid=s8015072296",
#     "_qpsvr_localtk": "0.15622241581133678",
#     "login_type": "2",
#     "music_ignore_pskey": "202306271436Hn@vBj",
#     "ts_refer": "i.y.qq.com/",
#     "qqmusic_key": "W_X_63B0ataXp5fBXoD_L_6Bc67Bv4swfAXauZmHy5s3lKKovvPL8Usl0cYJcZHTJ3VAe-uZ0tg_bqgjHJ2sUKl_zFs7yvvqBkw",
#     "tmeLoginType": "1",
#     "wxunionid": "oqFLxstqDWJrzmvDXtoNyeziQ-Cg",
#     "qm_keyst": "W_X_63B0ataXp5fBXoD_L_6Bc67Bv4swfAXauZmHy5s3lKKovvPL8Usl0cYJcZHTJ3VAe-uZ0tg_bqgjHJ2sUKl_zFs7yvvqBkw",
#     "psrf_qqrefresh_token": "",
#     "psrf_qqopenid": "",
#     "wxuin": "1152921505341343322",
#     "euin": "oK6kowEAoK4z7KoPoKoPoioAoc**",
#     "psrf_qqunionid": "",
#     "wxopenid": "opCFJw1cF6gdt60nT66JAN_22bgI",
#     "wxrefresh_token": "99_HJzShyRDu4JZqjz-gBmv1gW8OtWBSEKM3cHAw3RI3tiRKGTlWzcJtropNRv3tMZMpC5oE5ROgq-hy11R6kxhK0xAOovWx0dH9V9cAv-ASXI",
#     "psrf_qqaccess_token": "",
#     "ts_last": "y.qq.com/n/ryqq_v2/search"
# }
cookies = {
"RK": "4lPwWGrvsj",
"ptcz": "49e948ee896c00fa1fc0a55e4cd06cc092d9cac06a133298638dcf7cead17761",
"_clck": "rmouvq|1|g1a|0",
"pgv_pvid": "1879474252",
"eas_sid": "e1s7b6E3Y9J5u446X1b1r2O2n2",
"fqm_pvqid": "8479fea4-4227-4b9a-8a4d-016a5719d4a0",
"fqm_sessionid": "0f1948ed-80eb-4850-8f0c-1f38ecad2ed1",
"pgv_info": "ssid=s7458151760",
"ts_refer": "www.google.com/",
"ts_uid": "1414463114",
"_qpsvr_localtk": "0.8531743163981221",
"login_type": "1",
"music_ignore_pskey": "202306271436Hn@vBj",
"psrf_qqunionid": "349BE460788215216454C3923C682198",
"qm_keyst": "Q_H_L_63k3Ns4Ny035sQWSfnIJezHuiwJTdHHt2uSXsW90OzLN9_LLg5EsEyb-tdL8aqaiixGtan1I2sXwrXOxwblaLIPBaEoW4jA",
"euin": "oi4i7KCFoe6FNv**",
"psrf_musickey_createtime": "1773281746",
"psrf_access_token_expiresAt": "1778465746",
"wxunionid": "",
"qqmusic_key": "Q_H_L_63k3Ns4Ny035sQWSfnIJezHuiwJTdHHt2uSXsW90OzLN9_LLg5EsEyb-tdL8aqaiixGtan1I2sXwrXOxwblaLIPBaEoW4jA",
"uin": "3535680189",
"wxrefresh_token": "",
"tmeLoginType": "2",
"psrf_qqrefresh_token": "EF0528FFAB5012DE8EC892E3F4F0F548",
"psrf_qqopenid": "C07209D48834E4698C634D21363BAA65",
"psrf_qqaccess_token": "F423E3BCC8C6EA578B3756DF4822FD1B",
"wxopenid": "",
"ts_last": "y.qq.com/n/ryqq_v2/search"
}
 
def getsign(form):
    form = json.dumps(form)
    cmd = ["node", "./qq_music/qq.js", form]
    try:
        # 使用字节模式，避免编码问题
        result = subprocess.run(cmd, capture_output=True, check=True, encoding='utf-8', errors='ignore')
        stdout = result.stdout.strip()
        stderr = result.stderr.strip()

        if stderr:
            print(f"Node.js stderr: {stderr}")

        if not stdout:
            raise Exception("Node.js script returned empty output")

        lines = stdout.split('\n')
        if len(lines) < 2:
            raise Exception(f"Expected 2 lines of output, got {len(lines)}: {stdout}")

        sign = lines[0].strip()
        key = lines[1].strip()

        if not sign or not key:
            raise Exception(f"Invalid sign or key: sign='{sign}', key='{key}'")

        return sign, key
    except subprocess.CalledProcessError as e:
        print(f"Node.js process error: {e}")
        print(f"Return code: {e.returncode}")
        if e.stdout:
            print(f"Stdout: {e.stdout.decode('utf-8', errors='ignore')}")
        if e.stderr:
            print(f"Stderr: {e.stderr.decode('utf-8', errors='ignore')}")
        raise
    except Exception as e:
        print(f"Error in getsign: {e}")
        raise
 
 
 
def search(keyword,pagenum):
    form = {"comm":{"cv":4747474,"ct":24,"format":"json","inCharset":"utf-8","outCharset":"utf-8","notice":0,"platform":"yqq.json","needNewCode":1,"uin":"1152921505341343322","g_tk_new_20200303":814268477,"g_tk":814268477},"req_1":{"method":"DoSearchForQQMusicDesktop","module":"music.search.SearchCgiService","param":{"remoteplace":"txt.yqq.center","searchid":"70113558754813304","search_type":0,"query":keyword,"page_num":pagenum,"num_per_page":10}}}
    sign,key=getsign(form)
    params = {
        "_": "int(time.time() * 1000)",
        "encoding": "ag-1",
        "sign": sign
    }
    url = "https://u6.y.qq.com/cgi-bin/musics.fcg"
    response = requests.post(url, headers=headers, cookies=cookies, params=params, data=key)
    content = response.content  # 保持为bytes，不要转换为list
    with open('./qq_music/jiemi.js', 'r', encoding='utf-8') as f:
        js_code = f.read()
    ctx = execjs.compile(js_code)
    try:
        # 将bytes转换为JavaScript可以处理的格式
        import array
        content_array = array.array('B', content).tolist()
        print(f"Search - Content array length: {len(content_array)}")
        print(f"Search - First few array elements: {content_array[:10]}")

        result = ctx.call('encrypt', content_array)
        print(f"Search - JavaScript result: {result}")
        print(f"Search - JavaScript result type: {type(result)}")
        if result is None:
            raise Exception("JavaScript encrypt function returned None")
    except Exception as e:
        print(f"JavaScript execution error: {e}")
        print(f"Content length: {len(content)}")
        print(f"Content type: {type(content)}")
        print(f"First few bytes: {list(content[:20]) if content else 'Empty'}")
        raise
    song_list=result['req_1']['data']['body']['song']['list']
    tb=PrettyTable()
    num=0
    tb.field_names = ["歌曲编号", "歌曲名称", "歌手名称"]
    info=[]
    for index in song_list[1:]:
        songMID=index['mid']
        songID=index['id']
        albumMid=index['album']['mid']
        title=index['title']
        name=index['singer'][0]['name']
        dit={"songMID":songMID,"songID":songID,"albumMid":albumMid,"title":title,"name":name}
        info.append(dit)
        tb.add_row([num,title,name])
        num+=1
    print(tb)
    return info
 
 
def get_audio(songMID,songID,albumMid):
    audio_data={"comm":{"cv":4747474,"ct":24,"format":"json","inCharset":"utf-8","outCharset":"utf-8","notice":0,"platform":"yqq.json","needNewCode":1,"uin":"1152921505341343322","g_tk_new_20200303":814268477,"g_tk":814268477},"req_1":{"module":"music.musichallSong.PlayLyricInfo","method":"GetPlayLyricInfo","param":{"songMID":songMID,"songID":songID}},"req_2":{"method":"GetCommentCount","module":"music.globalComment.GlobalCommentRead","param":{"request_list":[{"biz_type":1,"biz_id":f"{songID}","biz_sub_type":0}]}},"req_3":{"module":"music.musichallAlbum.AlbumInfoServer","method":"GetAlbumDetail","param":{"albumMid":albumMid}},"req_4":{"module":"music.vkey.GetEVkey","method":"GetUrl","param":{"guid":"225418138","songmid":[songMID],"songtype":[0],"uin":"1152921505341343322","loginflag":1,"platform":"20","xcdn":1,"qdesc":"lq96kOgg"}}}
    linksign,linkkey=getsign(audio_data)
    link="https://u6.y.qq.com/cgi-bin/musics.fcg"
    link_params = {
        "_": "int(time.time() * 1000)",
        "encoding": "ag-1",
        "sign": linksign
    }
    response = requests.post(link, headers=headers, cookies=cookies, params=link_params, data=linkkey)
    content = response.content  # 保持为bytes
    with open('jiemi.js', 'r', encoding='utf-8') as f:
        js_code = f.read()
    ctx = execjs.compile(js_code)
    try:
        # 将bytes转换为JavaScript可以处理的格式
        import array
        content_array = array.array('B', content).tolist()
        result = ctx.call('encrypt', content_array)
        if result is None:
            raise Exception("JavaScript encrypt function returned None")
    except Exception as e:
        print(f"JavaScript execution error in get_audio: {e}")
        print(f"Content length: {len(content)}")
        print(f"Content type: {type(content)}")
        print(f"First few bytes: {list(content[:20]) if content else 'Empty'}")
        raise
    # print( result)
    audio_url=result['req_4']['data']['midurlinfo'][0]['xcdnurl']
    print(audio_url)
    return audio_url
 
 
 
def sanitize_filename(filename):
    # 替换Windows不支持的字符
    illegal_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    for char in illegal_chars:
        filename = filename.replace(char, '_')
    return filename.strip()
 
 
def save_song( url, name,title):
    safe_name = sanitize_filename(name)
    safe_title = sanitize_filename(title)
    data = requests.get(url, headers=headers).content
    with open(os_path +  safe_name + '--'+ safe_title  + '.mp3', 'wb') as f:
        f.write(data)
    print(f"歌曲 ：{safe_name} -{ safe_title } - - 下载完成")
 
def main():
    keyword = input("请输入你要搜索的内容( 00退出 )：")
    pagenum = input("请输入你要搜索的页数：")
    page = 1
    choose = input('批量( Y ) or 单个( N ) ：')
    while True:
        info = search(keyword, page)
        if choose == 'Y' or choose == 'y' :
            for index in info:
                audio_url = get_audio(index['songMID'], index['songID'], index['albumMid'])
                name = index['name']
                title = index['title']
                print(f"歌曲 ：{name} -{title} - - 开始下载")
                save_song(audio_url, name, title)
 
        if choose == 'N' or choose == 'n':
            if page == int(pagenum):
                num = int(input("请输入歌曲编号："))
                audio_url = get_audio(info[num]['songMID'], info[num]['songID'], info[num]['albumMid'])
                name = info[num]['name']
                title = info[num]['title']
                print(f"歌曲 ：{name} -{title} - - 开始下载")
                save_song(audio_url, name, title)
        page += 1
        if page > int(pagenum):
            break
 
# def main():
#     keyword = input("请输入你要搜索的内容( 00退出 )：")
#     pagenum = input("请输入你要搜索的页数：")
#     page = 1
#     while True:
#         info = search(keyword, page)
#         choose = input('批量( Y ) or 单个( N ) ：')
#         if choose == 'Y' or choose == 'y' :
#             for index in info:
#                 audio_url = get_audio(index['songMID'], index['songID'], index['albumMid'])
#                 name = index['name']
#                 title = index['title']
#                 print(f"歌曲 ：{name} -{title} - - 开始下载")
#                 save_song(audio_url, name, title)
#
#         if choose == 'N' or choose == 'n':
#             num = int(input("请输入歌曲编号："))
#             audio_url = get_audio(info[num]['songMID'], info[num]['songID'], info[num]['albumMid'])
#             name = info[num]['name']
#             title = info[num]['title']
#             print(f"歌曲 ：{name} -{title} - - 开始下载")
#             save_song(audio_url, name, title)
#         page += 1
#         if page > int(pagenum):
#             break
 
 
 
if __name__ == '__main__':
    main()