"""Phần dùng chung: kết nối RabbitMQ, lưu trạng thái, vòng lặp nhận message."""
import argparse
import json
import os
import sys

import pika

EXCHANGE = "dang_ky_mon"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def ket_noi():
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
    ch = conn.channel()
    ch.exchange_declare(EXCHANGE, exchange_type="fanout", durable=True)
    return conn, ch


def doc(ten, mac_dinh):
    try:
        with open(os.path.join(DATA, ten), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return mac_dinh


def ghi(ten, du_lieu):
    # ghi ra file tạm rồi đổi tên, để file không bị hỏng nếu tắt giữa chừng
    os.makedirs(DATA, exist_ok=True)
    tam = os.path.join(DATA, ten + ".tmp")
    with open(tam, "w", encoding="utf-8") as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
    os.replace(tam, os.path.join(DATA, ten))


def tham_so(them=None):
    p = argparse.ArgumentParser()
    p.add_argument("--hang-doi", help="đọc từ hàng đợi có tên khác (câu 2)")
    p.add_argument("--tam", action="store_true",
                   help="hàng đợi tạm, bị xóa khi tắt chương trình (câu 3)")
    if them:
        them(p)
    return p.parse_args()


def nhan(ten_hang_doi, xu_ly, args):
    conn, ch = ket_noi()
    if args.tam:
        q = ch.queue_declare("", exclusive=True).method.queue
        loai = "TẠM"
    else:
        q = args.hang_doi or ten_hang_doi
        ch.queue_declare(q, durable=True)          # hàng đợi bền
        loai = "durable"
    ch.queue_bind(q, EXCHANGE)
    ch.basic_qos(prefetch_count=1)

    def callback(ch, method, props, body):
        xu_ly(props.message_id, json.loads(body))
        ch.basic_ack(method.delivery_tag)          # ack sau khi xử lý xong

    ch.basic_consume(q, callback)
    print(f"Đang chờ ở hàng đợi {q} ({loai})", flush=True)
    try:
        ch.start_consuming()
    except KeyboardInterrupt:
        sys.exit(0)
