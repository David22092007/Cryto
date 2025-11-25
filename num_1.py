import requests
while True:
    CHAT_ID = "7531993744"

    BOT_TOKEN = "8375989233:AAHrckOR07fxa0G0gUbmcs47RaaLfcSVDkg"

    cookies = {
        'ONUS_user_id': '4kkvtfxqq7jAWICp-GZi2',
        '__Host-next-auth.csrf-token': '43b2a02940e387a87ca3bc45e1f1bee2e9c7fad255eb38ecfc1b4c7d554f56e7%7C25247e5a0fac21706a11d61125152d73375132b37a7ba608da72fb94e97d8659',
        '_ga': 'GA1.1.315539406.1764065153',
        '_tt_enable_cookie': '1',
        '_ttp': '01KAX7M4D87W72W2ZGBEH17NQY_.tt.1',
        'user-id-onus': '6277729720410466206',
        'onus-session-token-v5': 'aBNNtUVYUmnefvHgXbqlFSZEhQvyPkgB',
        'rate-usd-vnd': '24000',
        'cf_clearance': 'Ze_.Y.CEIoOWeO7z17e0vlEuW_8j26BkTrRc3yDG5P0-1764068094-1.2.1.1-_Su1WKSpptOtiAtAtBvC724dO5XGJ._J5mNqqYHC9DbW2rypLkLcKPYqJNYfhVz_YlPQVJCwQnk6KTmS7gN8J1BlL7LVhXC0klvG0yYPQH6UhzywqBahhYiKplNrdwUocOA2PZ58cMKYvdV1c8uRdWHnDT6fPlSmexEdXSr8yoj2dhRqOAF1wR2uSzSjADwVxaGkb6hN_4UBE2406jxkS4OKsiNTLDs2khfLTSNmszI',
        'access-token-onus-pro': 'eyJraWQiOiJNMTNRMHFyYU1sdDlVOXR1R015ZlJYOHlKdm5cL1VyXC9iaVh6VTlDRlR6SHM9IiwiYWxnIjoiUlMyNTYifQ.eyJzdWIiOiIzNGEwODE2NC0xMzY0LTQwNmItOTA2Yi0yNmRmZmE2MDNkYTkiLCJpc3MiOiJodHRwczpcL1wvY29nbml0by1pZHAuYXAtc291dGhlYXN0LTEuYW1hem9uYXdzLmNvbVwvYXAtc291dGhlYXN0LTFfekhxTWxQUW16IiwiY2xpZW50X2lkIjoiNWRkMGppNWlzOHU4aXNvazhmM3J1NmtjdmIiLCJvcmlnaW5fanRpIjoiOGZlMDE5MzYtYTQ0ZC00YTUzLTliODgtYzMyZDExYjVjMjg1IiwiZXZlbnRfaWQiOiIwZGIxOWJkOS00NDBkLTQ3MjgtOWQxMi01ZTc5NDA4OThmN2MiLCJ0b2tlbl91c2UiOiJhY2Nlc3MiLCJzY29wZSI6ImF3cy5jb2duaXRvLnNpZ25pbi51c2VyLmFkbWluIiwiYXV0aF90aW1lIjoxNzY0MDY4MTk2LCJleHAiOjE3NjQwNzE3OTYsImlhdCI6MTc2NDA2ODE5NiwianRpIjoiNjQ2ZDZlYjgtOTRiMC00ODJjLWFkYmEtZGYxNDY0N2UxZDc3IiwidXNlcm5hbWUiOiI2Mjc3NzI5NzIwNDEwNDY2MjA2QG9udXNwcm8uZXhjaGFuZ2UifQ.sDhqH9Ni4Szj3JUxg4B08VSNVJ_O5-fd0shXvjdgBTTN286z9mTpq_Yz8jkhBz6fnh7Wk0UIXg-ZItwVjLRH2PvgHjuhvGfX9mkkmHpeL9_24w-zYxKBQ9bsmpZljqD2V01yi_hTlXvwrM9L1b_CUlx2zZ8wmnBZJHCqPRJrVL7uX84Og6n9b6h3A82HgbvPtsc7JH1NJxXqFLAx4-nZIuLMVZUr06APLUbTHHIp8BcfANAxsd7Rk6y50gak93J7u0PG3rADjTyscTQ1LB9c1jtdS7JdKZYqig7HDRbbY_E4p8eJ6IAtYs015cmZ3FyxOj_ajVmw6HfZDF-Rz82fBA',
        '__Secure-next-auth.callback-url': 'https%3A%2F%2Fgoonus.io%2Fmarkets%3Ftab%3Dfutures',
        'onuspro-access-token': 'eyJraWQiOiJNMTNRMHFyYU1sdDlVOXR1R015ZlJYOHlKdm5cL1VyXC9iaVh6VTlDRlR6SHM9IiwiYWxnIjoiUlMyNTYifQ.eyJzdWIiOiIzNGEwODE2NC0xMzY0LTQwNmItOTA2Yi0yNmRmZmE2MDNkYTkiLCJpc3MiOiJodHRwczpcL1wvY29nbml0by1pZHAuYXAtc291dGhlYXN0LTEuYW1hem9uYXdzLmNvbVwvYXAtc291dGhlYXN0LTFfekhxTWxQUW16IiwiY2xpZW50X2lkIjoiNWRkMGppNWlzOHU4aXNvazhmM3J1NmtjdmIiLCJvcmlnaW5fanRpIjoiOGZlMDE5MzYtYTQ0ZC00YTUzLTliODgtYzMyZDExYjVjMjg1IiwiZXZlbnRfaWQiOiIwZGIxOWJkOS00NDBkLTQ3MjgtOWQxMi01ZTc5NDA4OThmN2MiLCJ0b2tlbl91c2UiOiJhY2Nlc3MiLCJzY29wZSI6ImF3cy5jb2duaXRvLnNpZ25pbi51c2VyLmFkbWluIiwiYXV0aF90aW1lIjoxNzY0MDY4MTk2LCJleHAiOjE3NjQwNzE3OTYsImlhdCI6MTc2NDA2ODE5NiwianRpIjoiNjQ2ZDZlYjgtOTRiMC00ODJjLWFkYmEtZGYxNDY0N2UxZDc3IiwidXNlcm5hbWUiOiI2Mjc3NzI5NzIwNDEwNDY2MjA2QG9udXNwcm8uZXhjaGFuZ2UifQ.sDhqH9Ni4Szj3JUxg4B08VSNVJ_O5-fd0shXvjdgBTTN286z9mTpq_Yz8jkhBz6fnh7Wk0UIXg-ZItwVjLRH2PvgHjuhvGfX9mkkmHpeL9_24w-zYxKBQ9bsmpZljqD2V01yi_hTlXvwrM9L1b_CUlx2zZ8wmnBZJHCqPRJrVL7uX84Og6n9b6h3A82HgbvPtsc7JH1NJxXqFLAx4-nZIuLMVZUr06APLUbTHHIp8BcfANAxsd7Rk6y50gak93J7u0PG3rADjTyscTQ1LB9c1jtdS7JdKZYqig7HDRbbY_E4p8eJ6IAtYs015cmZ3FyxOj_ajVmw6HfZDF-Rz82fBA',
        'onus-last-page': '/futures/BTC_VNDC',
        '_ga_B0X67FBFWY': 'GS2.1.s1764065153$o1$g1$t1764068302$j13$l0$h1658258713',
        'ttcsid': '1764065153451::4tWZ4ztXR7JR4HTeHj3r.1.1764068311848.0',
        'ttcsid_CVD86BRC77UDL07C0630': '1764065153450::usk2s10r1naQwfC1SLyl.1.1764068311848.0',
        '__Secure-next-auth.session-token.0': 'eyJhbGciOiJkaXIiLCJlbmMiOiJBMjU2R0NNIn0..7xBZ4QSxLMO1-kkr.FWOpgRfmYr8c3xe4ywWNB-6Tu0aFrv-YxD4aTfrV968_6M9RhF76NKuO3iwLQNJKyBVpEGXUkQi14hl8cwrr2T7jgqD1ku5fpiLkOv3vIRwt_FzS_xUlIm4lX5FXgTW5JbM99I1OGmi3UmVrI5TwsTpHx5S2j7zHVkGLl0iYVfLCpcoVJ_-AqCcXAeSpNvwPvas5MN8LSlW_o9jK6_DHzQEbnee7g9DZfNk9ThEQhorndT2GFVS3Yy03iU93wISWHaNfb-jcukMpHx50IrnyHQe7GFhqaZ0oeDIabl0OwGNexEqT_y29X62trXkIy4SzDBDkiMuzu9x67VuD3HSrcz-2rufEt5JYAAFEc93yDNcEhP4VBS4urQ95EVLL_sUC-uQwmqzjmQ0qVsrCM0XAtj570DZsyBkarPMcblGpvAfpWJXvhd-sJ1ILN9P047IwVwCMXrMGHcELqUjIj-lcnboy4mXEtRbUg7_SpdUuq6Tk8n2zgdLbNFFSpz_GwOs-00LOLw0B4y5k4DSROPIyl5efSpAZuP-gT5q1UV4xnyuwk-W2olN4ALAx16bV-YIL20bH19fUvWd-DN26i1vnPooDmZDK9k86MIIN3FrC6y_yLTWvDi5GBYjS8z6XA4dUeMN5-hiP-1yN96aRFlytPwlCOilCcGSjqX8PqVBRcFMNv077WUkKzNoPQbCfk8QgMghmz4Hm35tCrG7Ze7UgMmLMzMjHfiwgdkZRoNoogReH01JQVH-LHlK4Qsht8_zcFh32FPBwdce40HfU5cAEvsXSd-ytuA72sWd2uZOqKj9K_fsxotuHYqkiSkETcDQ326bvRMmaVjxKHcuBX7Ae-gok2U-eV03OvQxy9QUXrbyHI6aFTPc3t0LRYC3gpbP6ibhZCr_7foD_Ank0zhMaaWNoTz2ogp2z-8zW-BVzkAtx2cDOyOQ_fMoFL3HvBu0ILVi3p-heC8Ho_gbI3geK1EPBUNmxKlmoGsw3GFc3GUOptNlm8MvmNUMntJoxEvOyQJD6DfS1jxQL4ixZM8UEmvvMrcUdsNy5zdthkMGBRE1deMT9sqegRZdFk3rJdRU6ZNO2DrKB4N_o-CbG5xHplSOp7obTGY9kXBJuwqueRBegzk6ldyn3jSV2M7IgfCRWZfpoMjAV_1_JBMFrAdyuHWG7RXF3zwb3hTyqyk7n9C_zuKmOpeGGNpkgOdUc_qjZ6ox1CuZiJNkyohNh4eUj2Ru3evhV9dbZq9Hy3oeOguCD5L5XH-Vn0DMF2faI2zLw_7UJSeZJBDxZ7QlN7xvMJXWhQxuX5tNBe4xLQ1It-RtNtutnyidjOB4RCRauu1nQq-omK_jqoJNOIiwJpumM8497NdR0Rn2oNEre-wQU9lWwKJbZDA9ZfxqvxOx7DGftV17peN3Dkx25XUzTlkdgYVI8RPw6wLpMFnWTJoOkW0s7gDEpjWCizgXDZsc6bQmRX150YfAr-eFqDojM1gQ8D3Nqx9llwX73HJlyT0PRSehr-R54TiNkaxKP8j5OBi8QX-o6QV8sKR9rOJrekEa52F1kN2CWgYqj9fJ8Xf6UsT1XZUbFBqrav4fxip5E-ZMQtrMD98AK1C5FdtZo1cf4kGGI4sDxHYRzW3cms5c02NFDjgg4yz4hpaunY0tv8AICmtfaLsqnz6EdvkyxPSByM7GOVZIGhiQIZSVELCkYKt4rEICJDQf3qQ0fbMXxZrDEoYBRlycxLGZHVsOpqH745fEB7S30CqT4o1VtxtfcaRNci959eA1OjCyBSHDb7xFOkqDDKu7-PLo170bgxE6ujDt3rUA5nd6wIAZL-HjwqTqabJEC0XFexzEBg4P86VTJIoMPCWkyd-W1gxLqfwKe0jdbWXL4ynn_A-LgpfLqFPAtndZoOlGvoaElj0xPcrlQqGLDylU0cf6E33zE1wjezBCt3khfmzsKIrUAG87c32OdsjuLqym887kHCVzilf8ye70l4GBhdHjtroSoM3LRZpzHfKJwhA3IgRKF9P2ocpPuAL3AN-1ihYLgW9jighwL8ZbRE3jZUOZ-QN7gBgT9w86Bbb6cOn-DwvCpVq-GChBag1MU9GO1ib2ymfEEx-RxrLlw3kJ1Z0iT5GYo7EbCoPLLCxOCIyzfkvYZxdwDFUAykK5ebUKPKDYUbopmn9yRPpl03l1pSSJc2FyKpuOP9SW0YKLWio8vudBHj9Upv6a8xMbSku0cHKfzuBFoPCbNnF9287St-Ak9NWJ0xoTRCSg-I63_W3CWXTk6OUdgwTRiww5nVQBCF-o6YLyiv8Kqniq0vPxGB33UNSdh2lX1L1UUTV1P6Cca4uLcbeR39AMgo6spnY15TD9HFlfUKZUsSoP_FyA75LF_G8elN8_s0LOHkmj0yLYSqI5p_CHmSRTXW0ncgY0L-E1h4iUuTMY8QEZpm_3b1axOQmUfDpiQnNKu4_vFweto5UyRaiGDB-Ev11aT3yngWUW-l0YfTCS1LO5hZpYceLvVbcPm40h74b8TglfcvLGmXHFRKLt-DheJbIXa4kl7EP1qDHKO--4-8rSjB2mj3Og3eur4ze4C5tie2Nq_RH_y9mrpRftPy-FlU36Ndci4OfJvu_wncLKaCpbQJTpq6ss45Ym9lStEXIF-fl1FJs8b05p5CsegoRRupsvr8bIhTFV_vtunLFX3fhvurpYUBgHok1wVLBHYv0iCfXf21SY9tkwZRSp4Bbf0Lq0ydJepGjgvJXGxWCIGZBTJHG6wMNPujnEkQMZpPrl6d7MjSmUKaY-eztv8nfYHh0YmC6y2HC-GCjBHVIo1goqAsFt5NAwMLLeHn9MfJ4g0SVdok89EM-e35Q0r9ozdyEa92c85ykK_zCCHVqlVjvcQw35Qi8IlI2tDLQkeE0whj3ChCj6rMTD_5CxsU5tLQYoh6TJ5VVr0myNiwjuAh-dNL9cIEV3LbuS5Wu7Eiy8TRREum4p3qJxHnnteFlX-5NOVUdGnzse4Y7-mnSmJY6pt_807IP46JGbaqIzr3T0kdFbYCa_azKKwYQidMnLC-4SETGQAEUCTdN56Q0p_4CWwEXt_l2BDk-v0Hwvaf5SizGM2VmAemjkKwgUPlCtd8VpuzzKOuFVDJrl4d1OIl1ROTx-C6mnybiOx0hF_5ODLevZwN2dYNlVBYobYNctoNoF04tEC07sBh-Do5_eiKgg0MboCnUSg3UpKJWKyNoD9MGSzV4099gfbfRAwNRMEquxG5Sk6fBM7cS2MFA7Y2RxwTFlBMlgWXsfkDJn7sI3Lnt0L3tw0UhCufRiGkt1GcmZpb9cFySdOluGrYkMr5qoJzqf89EWNG8pLBSYRk2XzkKgvr0LfpnhZhQMRmvqO_zKFckXbjbiBWHTffRdFPYjfowF35g42TXYJqq0qK1Hs9wfpEll7d_GwYTA3b5njblnqMYdkVsKmBx0FO211qblOb72Th0Uo5d-zetPKLFdy7PWzHiTF1KvBPQnGFFh01fEc_IKR-dB6t84jpXCYrVbsF4VtSplY9uUwhiJ85Q8y3421VfAUNNAnyKM_gH-5Qi1aC6Idw0cF9eS471q7KQYplzaZv2BCDxzafCkzeN4v41B50pViKAbaepwoaoWEPubotu0w9OIOt3wINCFuqSEWMgGAdfMQ4XDxnKO_-aEDN0wUdOu2tJowtdRQQNLf_s43K0ZPTCMO5f6DFk-CPH1MLjyPBzf8240J7to1vbtqhiwhe9O1DGTREnLBgZT76Z-v3C7_cstDkJMsTDyDaCeryNTLwI8ney3a__JlEs5M5YCVzaDOi9mWBVJqOWWAlxUZohEnR_OYKTECwo6kPoT3ERYMpn1IufxNQ9RC67goklZdz6xQmSi',
        '__Secure-next-auth.session-token.1': 'wwD9s76yoCHYSWt8uLapgz24XwVkP3rtP5hM_g1p7DZfL4aRFCIO1xZl3prSfLglwZfC_6Fz0zsNJ-Qad-PLAJOLZozeF9cm6uvNCCcaZtfgZr0RRwtPf6eJr01tuiNBgXDhTw75Hk6PEYhJvEb3aqLMo1PUYFDTBF0-af1Cc7FV0sIwbIFBkjBcKIdGXtm2t3xXpKHCEO21kjsjDbojrbKv-VmbQxYoS-U4sNXxHgYSG9SzHV4fiY71Q6DZlim2AXEWqaDsuuan9DLZQyv3V9cojlZWWAGT_MTO-GfxDgNq4_ggmlQA.g6QP-ah_9tNW-9ITbQtriA',
    }

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'vi,en-US;q=0.9,en;q=0.8,fr-FR;q=0.7,fr;q=0.6',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://goonus.io/markets?tab=futures',
        'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    }

    response = requests.get('https://goonus.io/futures/BTC_VNDC', cookies=cookies, headers=headers).text;number_1=response.find('price":"');price=((response[number_1:9999])[8:response[number_1:9999].find('''",''')])
    with open ('price.txt','a') as f:
        f.write(price+'\n')
        f.close()
        


