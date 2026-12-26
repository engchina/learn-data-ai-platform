# Spark に、読んだ表と書いた表を知らせる OpenLineage の部品を足す
FROM shiosai-spark:4.1.4
ADD --chmod=644 https://repo1.maven.org/maven2/io/openlineage/openlineage-spark_2.13/1.56.0/openlineage-spark_2.13-1.56.0.jar /opt/spark/jars/
