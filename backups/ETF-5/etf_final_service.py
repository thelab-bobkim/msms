
import requests, threading, time, json, datetime, os

from flask import Flask, jsonify

from fund_tool import get_fund_price



app = Flask(__name__)

CFG_PATH = '/home/ubuntu/etf_config.json'



def get_combined_data():

    try:

        with open(CFG_PATH, 'r', encoding='utf-8') as f: cfg = json.load(f)

        # 1. AI반도체 실시간 시세

        u = f"https://polling.finance.naver.com/api/realtime?query=SERVICE_ITEM:{cfg['ITEMS'][0]['code']}"

        p_ai = requests.get(u).json()['result']['areas'][0]['datas'][0]['nv']

        v_ai = p_ai * cfg['ITEMS'][0]['qty']


        # 2. 펀드 자동 수집 및 계산

        p_sh = get_fund_price() # 네이버에서 자동 수집

        q_sh = cfg['ITEMS'][1].get('qty', 83200534)

        v_sh = int((p_sh / 1000) * q_sh) # 기준가는 1000좌당 가격이므로 보정

        

        t = v_ai + v_sh

        pw = t - cfg['P_RAW']

        r = round((pw / cfg['P_RAW']) * 100, 2)

        st = "목표 달성!" if r >= 20.0 else "안정적 흐름"

        return {'s':'OK','p_ai':p_ai,'v_ai':v_ai,'p_sh':p_sh,'v_sh':v_sh,'t':t,'r':r,'pw':pw,'st':st,'cfg':cfg}

    except Exception as e: return {'s':'ERR','msg':str(e)}


def worker():

    while True:

        n = datetime.datetime.now()

        if n.minute in [0, 30] and 0 <= n.second < 10:

            d = get_combined_data()

            if d['s'] == 'OK':

                c = d['cfg']

                s, m, u, b = chr(0x1F4E2), chr(0x1F4B0), chr(0x1F4C8), chr(0x1F4A1)

                ps = f"+{d['pw']:,}" if d['pw'] > 0 else f"{d['pw']:,}"

                msg = f"{s} [ ETF-7 자동 수집 보고 ]\n\n■ 1. KODEX AI반도체\n- 현재가: {d['p_ai']:,}원\n- 평가액: {d['v_ai']:,}원\n\n■ 2. 신한스노우볼인컴\n- 기준가: {d['p_sh']:,}원\n- 평가액: {d['v_sh']:,}원\n━━━━━━━━━━━━━━\n{m} 총 자산: {d['t']:,}원\n{u} 수익률: {d['r']}% ({ps}원)\n━━━━━━━━━━━━━━\n{b} 제미나이 의견: {d['st']}"

                requests.post(f"https://api.telegram.org/bot{c['TELEGRAM']['token']}/sendMessage", data={'chat_id':c['TELEGRAM']['chat_id'], 'text':msg})

                time.sleep(15)

        time.sleep(5)

@app.route('/api/check')

def check(): return jsonify(result=get_combined_data())

if __name__ == '__main__':

    threading.Thread(target=worker, daemon=True).start()

    app.run(host='0.0.0.0', port=5000)

