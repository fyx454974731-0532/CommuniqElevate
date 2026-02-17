import xml.etree.ElementTree as ET
# This is a sample Python script.
# 变量

from builtins import Exception, str, bytes

import websocket
import datetime
import hashlib
import base64
import hmac
import json
from urllib.parse import urlencode
import time
import ssl
from wsgiref.handlers import format_date_time
from datetime import datetime
from time import mktime

host_url = "ws://ise-api.xfyun.cn/v2/open-ise"
appid = "4a992bc8"  # 控制台获取
api_secret = "NzFiOWMxMWExZGQzMzA0MmE5ZTNlNDhm"
api_key = "33c5e181a52dc49cea37bc294bca503c"
audio_file = "./1.mp3"


def product_url(api_secret, api_key):
    now_time = datetime.now()
    now_date = format_date_time(mktime(now_time.timetuple()))
    # print(now_date)
    # 拼接鉴权原始餐宿
    # now_date = "Fri, 18 Oct 2024 07:39:19 GMT"
    origin_base = "host: " + "ise-api.xfyun.cn" + "\n"
    origin_base += "date: " + now_date + "\n"
    origin_base += "GET " + "/v2/open-ise " + "HTTP/1.1"
    # print(origin_base)
    # sha256加密
    signature_sha = hmac.new(api_secret.encode('utf-8'), origin_base.encode('utf-8'),
                             digestmod=hashlib.sha256).digest()
    signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')
    print(signature_sha)
    authorization_origin = "api_key=\"%s\", algorithm=\"%s\", headers=\"%s\", signature=\"%s\"" % (
        api_key, "hmac-sha256", "host date request-line", signature_sha)
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')
    print(authorization)
    # 将请求的鉴权参数组合为字典
    dict_data = {
        "authorization": authorization,
        "date": now_date,
        "host": "ise-api.xfyun.cn"
    }
    ws_url = host_url + '?' + urlencode(dict_data)
    # print(ws_url)
    return ws_url


def evaluate_audio(file_path, question_content, question_type):
    result = {}

    # 定义一个内部函数，处理 WebSocket 消息
    def on_message(ws, message):
        nonlocal result
        status = json.loads(message)["data"]["status"]
        if status == 2:
            xml = base64.b64decode(json.loads(message)["data"]["data"])
            xml_str = xml.decode("utf-8")
            ws.close()
            result.update(parse_xml_result(xml_str))  # 保存解析后的评分结果

    def on_error(ws, error):
        print(f"Error: {error}")

    def on_close(ws, close_status_code, close_msg):
        print(f"WebSocket connection closed")

    def on_open(ws):
        send_dict = {
            "common": {
                "app_id": appid
            },
            "business": {
                "category": question_type,
                "rstcd": "utf8",
                "sub": "ise",
                "group": "pupil",
                "ent": "en_vip",
                "tte": "utf-8",
                "cmd": "ssb",
                "auf": "audio/L16;rate=16000",
                "aue": "lame",
                "text": '\uFEFF' + f"[content]\n{question_content}"
            },
            "data": {
                "status": 0,
                "data": ""
            }
        }
        ws.send(json.dumps(send_dict))
        with open(file_path, "rb") as f:
            while True:
                chunk = f.read(1280)
                if not chunk:
                    final_frame = {"business": {"cmd": "auw", "aus": 4, "aue": "lame"},
                                   "data": {"status": 2, "data": str(base64.b64encode(b'').decode())}}
                    ws.send(json.dumps(final_frame))
                    time.sleep(1)
                    break
                send_frame = {
                    "business": {"cmd": "auw", "aus": 1, "aue": "lame"},
                    "data": {"status": 1, "data": str(base64.b64encode(chunk).decode()), "data_type": 1, "encoding": "raw"}
                }
                ws.send(json.dumps(send_frame))
                time.sleep(0.04)

    # 开始连接
    websocket.enableTrace(False)
    ws_url = product_url(api_secret, api_key)
    ws_app = websocket.WebSocketApp(ws_url, on_message=on_message, on_error=on_error, on_close=on_close, on_open=on_open)

    # 启动 WebSocket，直到结束
    ws_app.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})

    return result


def parse_xml_result(xml_str):
    result = {}
    
    # print(xml_str)
    root = ET.fromstring(xml_str)
    read_chapter = root.find(".//read_chapter")
    # print(xml_str)
    result['is_rejected'] = read_chapter.attrib.get("is_rejected")
    if result['is_rejected'] == 'true':
        a = 0
    else:
        a = 1

    sentence = read_chapter.find("sentence")
    
    sentence_scores = {
        "total_score": a*round(float(sentence.attrib.get("total_score")), 1),
        "accuracy_score": a*round(float(sentence.attrib.get("accuracy_score")), 1),
        "fluency_score": a*round(float(sentence.attrib.get("fluency_score")), 1),
        "standard_score": a*round(float(sentence.attrib.get("standard_score")), 1),
    }

    words = []
    for word in sentence.findall("word"):
        word_info = {
            "content": word.attrib.get("content"),
            "total_score": a*round(float(word.attrib.get("total_score")), 1)
        }
        words.append(word_info)

    result["sentence_scores"] = sentence_scores
    result["word_scores"] = words
    
    return result