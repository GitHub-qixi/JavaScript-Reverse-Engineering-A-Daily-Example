import requests


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "pragma": "no-cache",
    "cache-control": "no-cache",
    "bx_et": "gvSnjF9qGw8QtwF9WGtQ8grOwM4tdHtW1_nJw3dz7CR12wd8Ru2ksL0ra0WyZ_f91BQ8FJTPsppEzbRy4hlwHKuETTSJUgf6YU_pwBdkqT10BSEYD96BVHPYMohNMNqWDDkEwQlZ73ple-d5q96BV3ktarQNdujq6kKe4_-w7KpJ4D8PaCuw1L9rTLoUIRA6Fpoe82JabLpjT3-PaOyMFCJe4e5PQxwb8BsPbGPR-VTy9_JVjpYHgO4j40vEDeO2jCizgGvnGIWes0oygOHfuOXLtm69ATfDH6EZxsXVUitd28gwOGvctUjTeVvOkO_ypGySJCCCQMLNY8HvCa51qHKmUkWMxBYVYFDUdsWGUZLGX-rXxHRFyH6-nWBGx6BCjTHr7HxdSEjH0oGewNBcqLj7Nlfc3TSXvgeS7BsMUgRq7q7DV09aeGuSPeJ6IIeF_80vIDd7ER2iu8TeCpOYIR0SPeJ6IIegIqrW8d9BM",
    "sec-ch-ua-platform": "\"Windows\"",
    "bx-pp": "78623a63616639336437383238613138366636613164653035643661393861313339653a307c307c617c313736363332313737343832377c6d64357c7177656173647a7863677c317c317c7c55495a47554863415a456342727649537c303a55495a47554863415a456342727649533a303a6363323839613037306266613561623532663365633964336533353239393232656539666463653031326136633963666137363466366464386165326365636163306333646532356133323265346133626461663864393431656631346662383a307c44526c314742344d436b51354b79787a426c5245616d4d32576e784953534e4d5455704f4168354d5358427a52413d3d7c62397a4f49644c69365645434164396f5538724137706b33",
    "sec-ch-ua": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-fetch-site": "same-origin",
    "sec-fetch-mode": "cors",
    "sec-fetch-dest": "empty",
    "referer": "https://detail.1688.com/offer/986840175457.html",
    "accept-language": "zh-CN,zh;q=0.9",
    "priority": "u=1, i"
}
cookies = {
    "arms_uid": "f8cec0cc-f18a-4979-a94e-cf4b6e4387bb",
    "cna": "b9zOIdLi6VECAd9oU8rA7pk3",
    "tfstk": "g0sjjwmdZjcfgcttCE2rNlexCHK1h8reDA9OKOnqBnKvCc6h1t-NBE3-eKAP0IW2D1g1O69wMqntyYpHBKhvHCn-wQ1xbE5Nfam1KOj4nhyDmtxMXWPUYG6cnh20ZFEaLQEREphxWz8Y5EbHDWPUYkzxehNbTtScL5FWIQpvBKLTFQp6wm3O6IL-wp9HXhC9M3dJQKitHEnxw89MwCK9X1K8FdRJ6xsUNL4XMtwUXtABU-WOHQitXiEMlBtS7coNVKTfXtdWULSWhEOp5sRPziCPBiSDrShXjT7C1NCTGmJl8sSDzZG81BQViixcbWuwqZCVVEXuOmAfysf90MeESLY6GaIvPAnOFnO1tN1bGqAAu_THeUH_xL5ewtjAPRcRH6RXDLLzvJ6JWaSD-iP-cHQh3n7O6Si2Ew5VmU7jGgRnYBMt2VMW-c9WT8wSSVYSi1Agk_M1HEpkUMy7FjgMkLvWT8wSSVYvEL8UF8GjS"
}
url = "https://detail.1688.com/offer/page/detail.htm/_____tmd_____/slide"
params = {
    "slidedata": "{\"a\":\"X82Y__0e1748d45e9398849fd9ba9e6eb0c705\",\"t\":\"f6843ea8998ab5e58dd889506546c0e2\",\"n\":\"234!5YveKDa4eeP4mKAs7eW4ykCT48zJRd8FTTr55qiMD9dRMylkWqLZJ9XCiiEkfQCNgMUtt3oKnZXSue0fL5YiRX/ogZGEy4rBJ8njG3gIigqYHNnsR/3QyS69Wg7xRCuRd7XWIZNQg5I/I2XE1pc0zjFQxFKlIVL5wB35B5yirXRyYSw99kkcutnNpyPL7HFe85HWkRoqrRgcR/yf/pY/Co4gDdChT6hOcwDfZ7xTUxdN+BvHc0Q8dGWJEmx12AmFJOp7NO38ByWryO4WCfzeLz7T0FFo8Gd+sELZn3UH9AJ7hwNAOHcOCdeImgU5OoYNirLZZ3wH9idThpoZnkp/cAjenL5cQCyN7scZn3UH924pl7uZnks/c24HeZoHOQeNhstZZ3wd9iJTCP2ZQkksgsJH+nodOQPNhs5lZH+d9iyZCvv+/kp/csrEePCHQQVmCrcZZ3UH3s6Hwe4tOa2vgs5TZ3oHQQLihxWZZ06H5y+thLZZQks/cs47VsJOftDxhx4TZ3UH9BdomJwZQllsRMF3+ao73CVQvQqZf3pC9AJThLoZQkpvcs5zbTQAsGNuBaPBSLUH9AJ7hIZZ3MlOc247nZodLV4s4fJ6ePkwdwVqss91BDPrtjXvaAmMWz5RHdrQXKlf+ZkSPjtTAE/SajN2fTmzDNcY2xY98phaJFxbU4tTVOg9aFrk+matOJlmKUoAirqwdQnp2e4+PjfyeZNAWRmqtqvqEwEUPrhpW7ORUHDEGzcb57eG4pCT+NvyE1J1SjqAmjqSpWItFuciE1rGfHGuO0cTKbmkyub1zzxBukr5ACJ4MGV6GfgHXBjR48cga/Jdsi70WS3aL9kUAxQQwXplMJ6kx9I7Te54quhqDkDOTOyWGSgoRs5R13B4X1qBdmxkqfUuAQqh6ocK0+KCQMyfONAWtD3bMFoFX9u8lQs20hhzjBC97DZU0E2Y6iRLyq0yq+UfLfoWKUL+pN0jfVIriZZ2elIjYNvkaIXpqtPaQ2F3RNAqRHtE5Qi5JLTevyUB1GJDmoUGNMSHV1CxURelxFr/EZ1oQqBAN49H/uYDpv0KXN7Dy+K6uA6l80dMnXv9HMpGlVlX9OSDfOkynLWCkVcMYNxuFSYPT4lx5ErhB3vkiQq4e4UITd74BqOUn9LhSIzInet8RNyn+L3YHqvJuAV5SiRfsqFhnwZKrsrfPIen8jdMW2IaotTEu8yP4/ijD5s0hzpaYRu+q0Dc74Yos1yEwYL9q5Vird1XJI9EinfjqS4MNEx4qDzdOQvUdvxMfAirS6wZcgfEkUo39aaK9XRHcXn+VAV8wWEU61KtsirZiapcbWEHhPGfqfGZ2j2LbgLNXGSqP/LpfHxnTvLz/rGLXxQOS0/cCaASTvxvKno32ndfBxDhI4GOptNlbUfhBsBTL8DDXc2Lh2AmPo0s+B0780pypqNJkoGRIF9cX2T23dCihSb7XIPK7bxEx2fxwWfhATm7K/IDVL5BneauD9P8UnMTrEvf6u6RvJflPkUjLmWQs46DsTwbw3i01CsPcVawVEUf6usDBWgMLEIKqsUNVh8tf6DlDkSv1ZupDju+U5R3rP/yJ4RFC00+aCayuo66WoEdZVUUg3vLtJ==\",\"p\":\"{\\\"ncbtn\\\":\\\"17|456.20001220703125|41.60000228881836|29.600000381469727|456.20001220703125|485.800012588501|17|58.60000228881836\\\",\\\"umidToken\\\":\\\"T2gASFglrpps18F_cL8Uzyb4QJm9UKINWwl8jwzpdvAx6c_FYKylbk3cV9Kxn-ZnoJE=\\\",\\\"ncSessionID\\\":\\\"63ff71cb76c\\\",\\\"et\\\":\\\"1\\\"}\",\"scene\":\"register\",\"asyn\":0,\"lang\":\"cn\",\"v\":1}",
    "x5secdata": "xg8ed3e6ce60c583b7jaf6843ea8998ab5e58dd889506546c0e21766321774a-1109984729a88757878abazc2aaa33bd995a39c164aa332069e9081e4dd0b2b__bx__detail.1688.com:443/offer/page/detail.htm",
    "ppt": "2",
    "_rand": "PEEMQY8q9K1rADv8LNrx9wKJ97PVSyavm-mCuckGaUnMiefBqNfLJHzvFke3kTIa5VRZaseEv8qhzynJjV7QytYDBWUL6LXayaGGiy3Ia_CUw3Go",
    "landscape": "1",
    "ts": "1766321787299",
    "v": "00613714607521475"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

print(response.text)
print(response)