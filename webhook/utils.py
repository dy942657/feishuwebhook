import logging
import requests
from django.conf import settings


logger = logging.getLogger('default')


def format_data(data):
    count = len(data["alerts"])
    alertname = data["groupLabels"].get("alertname", "")
    status = data["status"]
    fire_header = f"😭 {count} alerts for alertname={alertname} {status} 😭"
    resolved_header = f"😀 {count} alerts for alertname={alertname} {status} 😀"
    color = "red" if status == "firing" else "green"
    header = fire_header if status == "firing" else resolved_header

    elements = f"**[{count}] Firing**\n\n"
    for alert in data["alerts"]:
        labels = ""
        for k, v in alert["labels"].items():
            labels += f"{k} = {v} \n"
        annotations = ""
        for k, v in alert["annotations"].items():
            annotations += f"{k} = {v} \n"
        elements += f"**Annotations:**\n{annotations}**Labels:**\n{labels}**StartAt: **{alert["startsAt"]}\n[Source]({alert["generatorURL"]})\n\n"
        
    body = {
        "msg_type": "interactive",
        "card": {
            "elements": [{
                "tag": "div",
                "text": {
                        "content": elements,
                        "tag": "lark_md"
                }
            }],
            "header": {
                "template": color,
                "title": {
                        "content": header,
                        "tag": "plain_text"
                }
            }
        }
    }
    return body

def push_event(data):
    headers = {
        "Content-Type": "application/json"
    }
    resp = requests.post(settings.LARK_URL, headers=headers, json=data, timeout=5)
    logger.info(resp.status_code)
    if resp.status_code != 200:
        data = {
            "msg_type": "text",
            "content": {
                "text": f"报警发送失败\n code:{resp.status_code} body: {resp.body}"
            }
        }
        resp = requests.post(settings.LARK_URL, headers=headers, json=data, timeout=5)

    return resp