SET 'execution.runtime-mode' = 'streaming';
SET 'pipeline.name' = 'orders-to-iceberg';
SET 'parallelism.default' = '2';

CREATE CATALOG shiosai WITH (
  'type' = 'iceberg',
  'catalog-type' = 'rest',
  'uri' = 'http://polaris:8181/api/catalog',
  'warehouse' = 'shiosai',
  'credential' = '__CREDENTIAL__',
  'scope' = 'PRINCIPAL_ROLE:ALL',
  'header.X-Iceberg-Access-Delegation' = 'vended-credentials'
);
CREATE DATABASE IF NOT EXISTS shiosai.market;
CREATE TABLE IF NOT EXISTS shiosai.market.orders_stream (
  order_id BIGINT, seller_id INT, amount BIGINT, status STRING, item STRING, event_time TIMESTAMP(6)
) WITH ('format-version' = '2');

CREATE TEMPORARY TABLE orders_events (
  order_id BIGINT, seller_id INT, amount BIGINT, status STRING, item STRING, event_time TIMESTAMP(6)
) WITH (
  'connector' = 'kafka', 'topic' = 'orders-events',
  'properties.bootstrap.servers' = 'shiosai-kafka-kafka-bootstrap:9092',
  'properties.group.id' = 'orders-to-iceberg',
  'scan.startup.mode' = 'earliest-offset',
  'format' = 'json'
);
INSERT INTO shiosai.market.orders_stream SELECT * FROM orders_events;
