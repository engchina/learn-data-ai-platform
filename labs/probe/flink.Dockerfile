FROM flink:2.2.2-scala_2.12-java17
COPY --chown=flink:flink iceberg-flink-runtime-2.2-1.12.0.jar iceberg-aws-bundle-1.12.0.jar \
     flink-sql-connector-kafka-5.1.0-2.2.jar \
     hadoop-client-api-3.4.3.jar hadoop-client-runtime-3.4.3.jar /opt/flink/lib/
