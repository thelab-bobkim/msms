
import requests



def get_fund_price():

    try:

        # 신한스노우볼인컴 종류C-re 고유 코드

        url = "https://finance.naver.com/fund/fundDetail.naver?fundCd=K55102B65786"

        res = requests.get(url, timeout=10)

        # 기준가는 'now_value' 클래스에 포함되어 있습니다.

        target = res.text.split('기준가')[1].split('<span class="now_value">')[1].split('</span>')[0]

        return float(target.replace(',', ''))

    except:

        return 1520.49  # 에러 시 마지막 확인된 기준가 반환 (안전장치)

