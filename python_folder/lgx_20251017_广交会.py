# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20251017_广交会.py
@Author  ：lgx
@Date    ：2025/10/17 11:07 
@Desc    ：
"""

# -*- coding: utf-8 -*-
import asyncio
import json
import math
import random
from httpx import AsyncClient


class SimpleAsyncSpider:
    def __init__(self, max_concurrent=1):
        self.client = AsyncClient(verify=False)
        self.semaphore = asyncio.Semaphore(max_concurrent)  # 并发控制

    async def get_contact_data(self, company_code, industry_site_id):
        url = f"https://www.cantonfair.org.cn/b2bshop/api/themeRos/public/shopExt/searchByVariables?shopCode={company_code}&industrySiteId={industry_site_id}&unbox=true&_nc=1"
        headers = {
            'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
            'Accept': "application/json, text/plain, */*",
            'accept-language': "zh-CN",
            'cache-control': "no-cache",
            'pragma': "no-cache",
            'priority': "u=1, i",
            'referer': "https://www.cantonfair.org.cn/zh-CN/shops/651471560037920",
            'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
            'sec-ch-ua-mobile': "?0",
            'sec-ch-ua-platform': "\"Windows\"",
            'sec-fetch-dest': "empty",
            'sec-fetch-mode': "cors",
            'sec-fetch-site': "same-origin",
            'x-requested-with': "XMLHttpRequest",
            'x-user-lan': "zh-CN",
            'Cookie': "_fbp=fb.2.1761017444566.97783077117009662; _qddaz=QD.380661017446707; _gcl_au=1.1.1356762100.1761017529; _gid=GA1.3.1109504265.1761017530; _scid=F7upQ2twqbp4ewi54YfnME7AZcV8gfEr; _ym_uid=1761017530552401257; _ym_d=1761017530; _ym_isad=2; _tt_enable_cookie=1; _ttp=01K82D61EDWP0YZZSQDX52E1MS_.tt.2; _clck=dajv2e%5E2%5Eg0c%5E0%5E2120; _ScCbts=%5B%5D; _pin_unauth=dWlkPVpqTmhNamM1T0dRdFlqaGhZeTAwTWpZd0xUZzVPV010TVRBNU0ySmxaRE15Wmpsag; _sctr=1%7C1760976000000; lastSE=google; _qdda=4-1.z0u7o; _ym_visorc=w; _qddab=4-zg3y37.mh064via; auth-server-sid=YmJjOGM5YjctMjNhZS00ZTZkLWFkZDgtZjMzYmQwY2JlNmUx; _authI=FL_wcLIqs9juTaaPEzSHnofohz5QBpfqevRnSj4wFkfjlSt_31IWIjSw-iQRwgb41mVMoawNE3axd660K7wWXqLeaFHj-DlL36RVHuhiloOJXdtOCBWUb2XaY6TIdLK-2xcjvtGGzq422uFjJPlg3-yKD6wRPY5fdOEIbGCe4sgmQOCqIAP2uWwqmCwJZn7MXDdXLXyBLrWBiEb7Ip5xTS0jBatUVUWcJjxes2LxYuB5P5VVXX3QFp--mS5ddR-i5l0GtVeMIXL0s-oO-UOkHWOyjNH8z5ddUE2Mios0gYhexJWGbDkgEPYCd91xY8fYLBiDKlm-R_zvIoFJhdh1jyAwSsSiD2MhUgm6qSSUvBCcnY8-IiThItQmViOB7XKa2szdiLMYpBLbEWJSDKNu-F8mnrT-vGvyAAiESnOncoG30nIrligUA09w3D6kZ-aRlgLRvUaJpLwu03V9742l5ljc6kAYn8VFkA4GuOIaTmgKGDYfB3y5nRaCyXVSGlyoZtu-5BFYRAWiKyNgZ3dp0EVd_En4H4HeJXz8xjoI85SLzZMpSEFykIG_KRLKVYLrD19i6GokQoPB2FS8EM_BTGl2r_1YE6jy4skueyPYwH_mRLmmLDZxv3cs-XAAkhz9hEaimaqcHZZYU_w5qgyC2Hl4Iv0AegiRkLriVrsINWPUxWZMQktmHBPO2tGAlRxrxT6U0JOODvULDy-IT3jh-GJjYrcQ_t8v4TJdq_fQAbOxTRVdjfhdzWvQyMlrwaH4j5Sn2Sl_FlF2TmRsl5TSfgmXMsxjHVyR_zhPDprU4yBSOYBJkLRj-QY4Ck6zW4S69jjtgT3_vbBoAktaR9hIH3EoAfGKEmGsJ4yJxlz9EuBVpjwfxyJEirLSS0fLlBsHE7-S2vJ7aWDCFCMdt2wYVZ1-qhdvRJNZPUQHzNV--GKUR2U8hJ-8M2Nin-2hHsUbgli5xsDkpr00BvT1rmdmZnuYNowVu-BHpFxkgM76-5KdxOf9faNNkYKDsAL_ZbWB-M3J8Px4oLyQ3iMRkKHxTLbS8p-QtxzyWpm5SOYGBr2U0iomLqJIIuCmDUWzz7Ar_kXCZOezzJU7CTD6MiG8JxNtpuH1Hw5MEuF5dZNXBzdzczsGai7vlLwVEAHh0X9OgYBcBmjKrnzgk4JOh5TRy0lBgeIbVX8yNqpoM-JrUbPQjT9nwRLYPQsB2i-X6YLBk6vPP46xNojYGt-ZP7QvMZOfp706HLbPVZUVDe_F1_8LsiKWINk1JksVLLvpZx-p1myxjWlNd0dxp2pkRELVGfHoCPgUU5KcXX1VsHGEBBSvlwvSV1HoFBPA-alMSs1JDjdyUkwqO631TggzDwWjSiYqw==; _ga_6RQF89EZGL=GS2.1.s1761026499$o8$g1$t1761027241$j34$l0$h0; _ga=GA1.3.673855016.1761017530; _scid_r=PDupQ2twqbp4ewi54YfnME7AZcV8gfErrH_0ig; _uetsid=868ae3d0ae2e11f0af2d730a063c9c37; _uetvid=868b2760ae2e11f0b19e27a6c2f19b82; ttcsid_C8JHEL4O0T91FSTH19IG=1761026490417::CEnx1DZ61k-9MZUsVBsg.2.1761027242280.0; ttcsid_CCR4VB3C77U6NJS8M79G=1761026490421::97mTWB7t8WW1uXBh4qXK.2.1761027242280.0; ttcsid_CFKQU03C77U208RTOGIG=1761026490422::8_TiSnKKjDjCkmEXb90R.2.1761027242280.0; ttcsid_CFKR5F3C77U6J4U0B8DG=1761026490423::CRAlTcGpC1Q36WMLsiBS.2.1761027242281.0; ttcsid_CRP77C3C77UECGAB9CVG=1761026490425::Xs0xKxJ-bpmURX1Zeu9Q.2.1761027242281.0; _clsk=1h6yqw6%5E1761027243641%5E5%5E0%5Ei.clarity.ms%2Fcollect; ttcsid_CCQGC13C77U6NJS8L1L0=1761026490420::lWxHFmnSDt3Xnd3VzloN.2.1761027246833.0; ttcsid=1761026490419::-e8jDWJHoXukXHveupXH.2.1761027246833.0; _cl_b_cus_de_uid=FUEQOBBBCBFJS0LGDO8LJRLFAMPN4HG0; tgw_l7_route=01dace40c621048f19fa7d612b63fd14"
        }

        response = await self.client.get(url, headers=headers)

        contact_data = response.json()
        return contact_data

    async def get_products_data(self, company_code, industry_site_id):
        url = f"https://www.cantonfair.org.cn/b2bshop/api/themeRos/public/shopProducts/searchByVariables?lang=zh-CN%2Cen-US&industrySiteId={industry_site_id}&shopCode={company_code}&unbox=true&page=0&size=0"

        headers = {
            'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
            'Accept': "application/json, text/plain, */*",
            'accept-language': "zh-CN",
            'cache-control': "no-cache",
            'pragma': "no-cache",
            'priority': "u=1, i",
            'referer': "https://www.cantonfair.org.cn/zh-CN/shops/910026748674688",
            'x-requested-with': "XMLHttpRequest",
            'x-user-lan': "zh-CN",
            'Cookie': "_fbp=fb.2.1761017444566.97783077117009662; _qddaz=QD.380661017446707; _gcl_au=1.1.1356762100.1761017529; _gid=GA1.3.1109504265.1761017530; _scid=F7upQ2twqbp4ewi54YfnME7AZcV8gfEr; _ym_uid=1761017530552401257; _ym_d=1761017530; _ym_isad=2; _tt_enable_cookie=1; _ttp=01K82D61EDWP0YZZSQDX52E1MS_.tt.2; _clck=dajv2e%5E2%5Eg0c%5E0%5E2120; _ScCbts=%5B%5D; _pin_unauth=dWlkPVpqTmhNamM1T0dRdFlqaGhZeTAwTWpZd0xUZzVPV010TVRBNU0ySmxaRE15Wmpsag; _sctr=1%7C1760976000000; lastSE=google; _qdda=4-1.z0u7o; _ym_visorc=w; _qddab=4-zg3y37.mh064via; auth-server-sid=YmJjOGM5YjctMjNhZS00ZTZkLWFkZDgtZjMzYmQwY2JlNmUx; _authI=FL_wcLIqs9juTaaPEzSHnofohz5QBpfqevRnSj4wFkfjlSt_31IWIjSw-iQRwgb41mVMoawNE3axd660K7wWXqLeaFHj-DlL36RVHuhiloOJXdtOCBWUb2XaY6TIdLK-2xcjvtGGzq422uFjJPlg3-yKD6wRPY5fdOEIbGCe4sgmQOCqIAP2uWwqmCwJZn7MXDdXLXyBLrWBiEb7Ip5xTS0jBatUVUWcJjxes2LxYuB5P5VVXX3QFp--mS5ddR-i5l0GtVeMIXL0s-oO-UOkHWOyjNH8z5ddUE2Mios0gYhexJWGbDkgEPYCd91xY8fYLBiDKlm-R_zvIoFJhdh1jyAwSsSiD2MhUgm6qSSUvBCcnY8-IiThItQmViOB7XKa2szdiLMYpBLbEWJSDKNu-F8mnrT-vGvyAAiESnOncoG30nIrligUA09w3D6kZ-aRlgLRvUaJpLwu03V9742l5ljc6kAYn8VFkA4GuOIaTmgKGDYfB3y5nRaCyXVSGlyoZtu-5BFYRAWiKyNgZ3dp0EVd_En4H4HeJXz8xjoI85SLzZMpSEFykIG_KRLKVYLrD19i6GokQoPB2FS8EM_BTGl2r_1YE6jy4skueyPYwH_mRLmmLDZxv3cs-XAAkhz9hEaimaqcHZZYU_w5qgyC2Hl4Iv0AegiRkLriVrsINWPUxWZMQktmHBPO2tGAlRxrxT6U0JOODvULDy-IT3jh-GJjYrcQ_t8v4TJdq_fQAbOxTRVdjfhdzWvQyMlrwaH4j5Sn2Sl_FlF2TmRsl5TSfgmXMsxjHVyR_zhPDprU4yBSOYBJkLRj-QY4Ck6zW4S69jjtgT3_vbBoAktaR9hIH3EoAfGKEmGsJ4yJxlz9EuBVpjwfxyJEirLSS0fLlBsHE7-S2vJ7aWDCFCMdt2wYVZ1-qhdvRJNZPUQHzNV--GKUR2U8hJ-8M2Nin-2hHsUbgli5xsDkpr00BvT1rmdmZnuYNowVu-BHpFxkgM76-5KdxOf9faNNkYKDsAL_ZbWB-M3J8Px4oLyQ3iMRkKHxTLbS8p-QtxzyWpm5SOYGBr2U0iomLqJIIuCmDUWzz7Ar_kXCZOezzJU7CTD6MiG8JxNtpuH1Hw5MEuF5dZNXBzdzczsGai7vlLwVEAHh0X9OgYBcBmjKrnzgk4JOh5TRy0lBgeIbVX8yNqpoM-JrUbPQjT9nwRLYPQsB2i-X6YLBk6vPP46xNojYGt-ZP7QvMZOfp706HLbPVZUVDe_F1_8LsiKWINk1JksVLLvpZx-p1myxjWlNd0dxp2pkRELVGfHoCPgUU5KcXX1VsHGEBBSvlwvSV1HoFBPA-alMSs1JDjdyUkwqO631TggzDwWjSiYqw==; _ga_6RQF89EZGL=GS2.1.s1761026499$o8$g1$t1761027241$j34$l0$h0; _ga=GA1.3.673855016.1761017530; _scid_r=PDupQ2twqbp4ewi54YfnME7AZcV8gfErrH_0ig; _uetsid=868ae3d0ae2e11f0af2d730a063c9c37; _uetvid=868b2760ae2e11f0b19e27a6c2f19b82; ttcsid_C8JHEL4O0T91FSTH19IG=1761026490417::CEnx1DZ61k-9MZUsVBsg.2.1761027242280.0; ttcsid_CCR4VB3C77U6NJS8M79G=1761026490421::97mTWB7t8WW1uXBh4qXK.2.1761027242280.0; ttcsid_CFKQU03C77U208RTOGIG=1761026490422::8_TiSnKKjDjCkmEXb90R.2.1761027242280.0; ttcsid_CFKR5F3C77U6J4U0B8DG=1761026490423::CRAlTcGpC1Q36WMLsiBS.2.1761027242281.0; ttcsid_CRP77C3C77UECGAB9CVG=1761026490425::Xs0xKxJ-bpmURX1Zeu9Q.2.1761027242281.0; _clsk=1h6yqw6%5E1761027243641%5E5%5E0%5Ei.clarity.ms%2Fcollect; ttcsid_CCQGC13C77U6NJS8L1L0=1761026490420::lWxHFmnSDt3Xnd3VzloN.2.1761027246833.0; ttcsid=1761026490419::-e8jDWJHoXukXHveupXH.2.1761027246833.0; _cl_b_cus_de_uid=FUEQOBBBCBFJS0LGDO8LJRLFAMPN4HG0; tgw_l7_route=01dace40c621048f19fa7d612b63fd14"
        }

        response = await self.client.get(url, headers=headers)

        contact_data = response.json()
        return contact_data

    async def get_total_page(self, page):
        url = "https://appservice.cantonfair.org.cn/v9/exhibition/queryshop"
        params = {'categoryId': '461147962869833728',
                  'companyType': '',
                  'pageIndex': 1,
                  'pageSize': 100,
                  'searchProductShop': 'Y',
                  'searchBooth': 'N',
                  'periodList': [page + 1],
                  'attributeList': [],
                  'countryList': [], 'productTypeList': [], 'companyTypeList': [], 'attendHistoryList': [],
                  'businessTypeList': [], 'tradeForm': [], 'targetMarket': ['俄罗斯', '中东', '澳洲', '欧盟'],
                  'isOffline': 'N'
                  }
        payload = {
            'content': json.dumps(params)
        }

        headers = {
            'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
            'Accept': "application/json, text/plain, */*",
            'Cache-Control': "no-cache",
            'Origin': "https://365.cantonfair.org.cn",
            'Pragma': "no-cache",
            'Sec-Fetch-Dest': "empty",
            'Sec-Fetch-Mode': "cors",
            'Sec-Fetch-Site': "same-site",
            'accept-language': "zh",
            'cus-os-type': "WEB",
            'deviceid': "FUEQOBBBCBFJS0LGDO8LJRLFAMPN4HG0",  # 必需要有，需要逆向
            'locale': "zh-Hans"
        }

        response = await self.client.post(url, data=payload, headers=headers)

        gongsi_data_count = response.json()['result']['totalCount']
        total_pages = math.ceil(int(gongsi_data_count) / 100)
        return total_pages


    async def get_category_id(self):

        url = "https://appservice.cantonfair.org.cn/v9/categorylist"

        payload = {
            'isContainImport': "ae/dnFUVnh8cwZ4QIOmQTg==",
            'isContainService': "+C2dttGrjBvqRfhGOfkOYg=="
        }

        headers = {
            'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
            'Accept': "application/json, text/plain, */*",
            'Cache-Control': "no-cache",
            'Origin': "https://365.cantonfair.org.cn",
            'Pragma': "no-cache",
            'accept-language': "zh",
            'cus-os-type': "WEB",
            'deviceid': "FUEQOBBBCBFJS0LGDO8LJRLFAMPN4HG0",
            'locale': "zh-Hans"
        }

        response =await self.client.post(url, data=payload, headers=headers)

        return response.json()


    async def fetch_list(self):
        """获取所有需要抓取详情的ID或URL列表"""
        # 示例：模拟从分页接口获取 job_id 列表
        id_data_result =await self.get_category_id()

        ids_category = []
        for id_data in id_data_result['result']:
            if id_data['name'] in ['电子家电','五金工具','家庭用品','健康休闲','玩具及孕婴童','建材及家具']:
                for id_data_child in id_data['childList']:
                    if id_data_child['name'] in ['家用电器','家装家纺','工具','家居用品','体育及旅游休闲用品','家具','孕婴童用品']:
                        for id_data_child_child in id_data_child['childList']:
                            if id_data_child_child['name'] in ['厨房家电','太阳能家电','小家电','洗熨家电','冷冻家电','家用取暖器','空气处理家电','手动工具','电动工具','家居电子用品','家庭装饰品','婴儿用品','室内运动','户外运动','滑板车','游乐园设施','球类运动','运动护具','育婴用品','婴童安全产品','母婴电器','童车','婴童家具','卧室家具','婴儿家具','儿童家具','厨房家具']:
                                ids_category.append(id_data_child_child['id'])
        gongsi_datas = []
        url = "https://appservice.cantonfair.org.cn/v9/exhibition/queryshop"
        for id in ids_category:
            for page in range(3):

                total_pages = await self.get_total_page(page)

                for i in range(total_pages):

                    params = {'categoryId': id,
                              'companyType': '',
                              'pageIndex': i + 1,
                              'pageSize': 100,
                              'searchProductShop': 'Y',
                              'searchBooth': 'N',
                              'periodList': [page + 1],
                              'attributeList': [],
                              'countryList': [], 'productTypeList': [], 'companyTypeList': [], 'attendHistoryList': [],
                              'businessTypeList': [], 'tradeForm': [], 'targetMarket': ['俄罗斯', '中东', '澳洲', '欧盟'],
                              'isOffline': 'N'
                              }
                    payload = {
                        'content': json.dumps(params)
                    }

                    headers = {
                        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
                        'Accept': "application/json, text/plain, */*",
                        'Cache-Control': "no-cache",
                        'Origin': "https://365.cantonfair.org.cn",
                        'Pragma': "no-cache",
                        'Sec-Fetch-Dest': "empty",
                        'Sec-Fetch-Mode': "cors",
                        'Sec-Fetch-Site': "same-site",
                        'accept-language': "zh",
                        'cus-os-type': "WEB",
                        'deviceid': "FUEQOBBBCBFJS0LGDO8LJRLFAMPN4HG0",  # 必需要有，需要逆向
                        'locale': "zh-Hans"
                    }

                    response = await self.client.post(url, data=payload, headers=headers)

                    gongsi_data_list = response.json()['result']['itemList']
                    if len(gongsi_data_list) == 0:
                        break
                    first_category = response.json()['result']['categoryList'][0]['name']
                    second_category = response.json()['result']['categoryList'][0]['childList'][0]['name']
                    for gongsi_data in gongsi_data_list:
                        gongsi_data['期次'] = page + 1
                        gongsi_data['一级分类'] = first_category
                        gongsi_data['二级分类'] = second_category
                        gongsi_datas.append(gongsi_data)
        return gongsi_datas

    async def fetch_detail(self, job_id):
        """抓取单个详情页"""
        async with self.semaphore:
            company_code = job_id['code']
            industry_site_id = job_id['industrySiteId']
            # contact page :50:1~50人,50~150:51~100人,150~500:101~500人,大于500:500人以上
            contact_data = await self.get_contact_data(company_code, industry_site_id)
            # conduct page
            conduct_data = await self.get_products_data(company_code, industry_site_id)

            # 解析字段
            companyScale = {
                '<50': "1~50人",
                '50~150': "51~100人",
                '150~500': "101~500人",
                '大于500': "500人以上",
            }
            # 可能城市没有
            try:
                city = contact_data['siteTrader']['officeAddress']['city']['name']
            except:
                city = ''
                print(company_code, '没有城市')
            # 可能没有省份
            try:
                province = contact_data['siteTrader']['officeAddress']['province']['name']
            except:
                province = ''
                print(company_code, '没有省份')
            # 可能没有贸易形式
            try:
                tradeForms = contact_data['udfs']['tradeForms']
            except:
                tradeForms = ''
                print(company_code, '没有贸易形式')

            try:
                product_data = []
                product_shop_level1 = conduct_data['aggregations']['level1']
                for product_shop_level1_item in product_shop_level1:
                    product_shop_level2 = product_shop_level1_item['aggregations']['level2']
                    for product_shop_level2_item in product_shop_level2:
                        product_shop_level3 = product_shop_level2_item['aggregations']['level3']
                        for product_shop_level3_item in product_shop_level3:
                            product_data.append(product_shop_level3_item['key'])
                product_data = ','.join(product_data)
            except Exception as e:
                print("循环获取产品数据报错", e)
                print(company_code, '没有产品数据')
                product_data = ''


            try:
                mobile_Num = contact_data['siteTrader']['tenant']['contact']['mobileNum']
                contactName = contact_data['siteTrader']['tenant']['contact']['contactName']
                if mobile_Num == '':
                    mobile_Num = contact_data['udfs']['mobilePhone']
                    contactName = contact_data['udfs']['contactPerson']
            except Exception as e:
                print("获取联系方式报错", e)
                print(company_code, '没有联系方式')
                mobile_Num = ''
                contactName = ''

            return {
                "期次": job_id['期次'],
                "一级分类": job_id['一级分类'],
                "二级分类": job_id['二级分类'],
                "企业名称": job_id['name'],
                "企业官网": contact_data['udfs']['website'] if contact_data['udfs']['website'] else f'https://www.cantonfair.org.cn/zh-CN/shops/{company_code}#/',
                "企业类型": contact_data['udfs']['typeOfCompany'] if contact_data['udfs']['typeOfCompany'] else print(company_code, '没有企业类型'),
                "贸易形式": ','.join(tradeForms) if tradeForms else '',
                "主营展品": product_data if product_data else print(company_code, '没有产品数据'),
                "企业规模": companyScale.get(contact_data['udfs']['companyScale'], '') if contact_data['udfs']['companyScale'] else print(company_code, '没有企业规模'),
                "省份": province,
                "城市": city,
                "地址": contact_data['siteTrader']['officeAddress']['detailAddress']  if contact_data['siteTrader']['officeAddress']['detailAddress'] else print(company_code, '没有地址'),
                "联系方式": mobile_Num,
                "负责人": contactName,
                "目标市场": "俄罗斯, 中东, 澳洲, 欧盟"
            }

    async def run_tasks(self):
        """主流程：先拿列表，再并发抓详情"""
        # 获取列表数据
        job_ids = await self.fetch_list()

        # 并发抓取详情
        tasks = [self.     fetch_detail(job_id) for job_id in job_ids]
        results = await asyncio.gather(*tasks)

        return results


if __name__ == "__main__":
    spider = SimpleAsyncSpider(max_concurrent=1)
    results = asyncio.run(spider.run_tasks())
    for r in results:
        print(r)
    print(results)
    print("职位数：", len(results))
    import pandas as pd

    # 创建 DataFrame

    df = pd.DataFrame(results)

    # 将 DataFrame 导出为 Excel 文件

    excel_file_path = 'zzzz.xlsx'
    df.to_excel(excel_file_path, index=False, sheet_name='招聘信息')

    print(f"数据已成功写入 {excel_file_path}")
