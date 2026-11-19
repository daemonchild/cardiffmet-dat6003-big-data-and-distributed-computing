#
# Title: Jupyter Spark 4.2.0 Dockerfile
# Author: Tom Rowan, ST20285213
#

# Start from Jupyter's standard Python/Notebook base image with Python 3.10
FROM jupyter/base-notebook:python-3.10

# Switch to root to install system dependencies (Java)
USER root

# Install OpenJDK 17
RUN DEBIAN_FRONTEND=noninteractive apt-get update && \
    apt-get install -y --no-install-recommends openjdk-17-jdk && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Set JAVA_HOME environment variable
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="$JAVA_HOME/bin:$PATH"

# Switch back to the jovyan user used by Jupyter
USER jovyan

# Install PySpark 4.2.0 and utility packages via pip
RUN pip install --no-cache-dir pyspark==4.2.0 findspark

# Expose Jupyter port
EXPOSE 8888