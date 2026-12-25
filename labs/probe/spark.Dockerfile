FROM apache/spark:4.1.4-scala2.13-java17-python3-ubuntu
COPY iceberg-spark-runtime-4.1_2.13-1.12.0.jar iceberg-aws-bundle-1.12.0.jar /opt/spark/jars/
