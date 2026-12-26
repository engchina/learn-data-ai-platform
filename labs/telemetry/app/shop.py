"""注文の受付（第49章）。注文を、トピック orders-live に流す"""
import json
import logging
import os
import time

from confluent_kafka import Producer
from fastapi import FastAPI
from opentelemetry import metrics, trace
from opentelemetry.propagate import inject
from pydantic import BaseModel

import kafka

log = logging.getLogger("shop")
tracer = trace.get_tracer("shop")
orders = metrics.get_meter("shop").create_counter("shiosai.orders", description="受け付けた注文の数")
LABELS = os.environ.get("ORDER_LABELS", "category").split(",")   # 指標に付ける種類

app = FastAPI()
producer = Producer(kafka.connect("shop", **{"enable.idempotence": True}))


class Order(BaseModel):
    order_id: int
    user_id: int
    seller_id: int
    category: str
    amount: int


@app.post("/orders", status_code=202)
def accept(order: Order):
    body = order.model_dump() | {"ordered_at": time.time()}
    with tracer.start_as_current_span("orders-live publish", kind=trace.SpanKind.PRODUCER,
                                      attributes={"messaging.destination.name": "orders-live",
                                                  "shiosai.order_id": order.order_id}):
        headers = {}
        inject(headers)                      # いまのトレースの番号を、traceparent に書く
        result = []                          # 届けば None、だめなら理由が入る
        producer.produce("orders-live", key=str(order.order_id), value=json.dumps(body),
                         headers=list(headers.items()), on_delivery=lambda e, m: result.append(e))
        producer.flush(10)
        if result != [None]:                 # 10 秒待っても空なら、届いたかどうか分からない
            raise RuntimeError(str(result or "10 秒以内に、届いたと確かめられない"))
    orders.add(1, {k: str(getattr(order, k)) for k in LABELS})
    log.info("注文 %d を受け付けました（%d 円）", order.order_id, order.amount)
    return {"order_id": order.order_id}


@app.get("/healthz")
def healthz():
    return "ok"
