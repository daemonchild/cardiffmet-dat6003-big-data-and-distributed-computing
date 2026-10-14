#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

# Configuration Variables

SSH_USER="localadmin"
MASTER_IP="10.12.0.140"
WORKER1_IP="10.12.0.141"
WORKER2_IP="10.12.0.142"
JUPYTER_IP="10.12.0.150"

SPARK_VERSION="latest"
MASTER_URL="spark://${MASTER_IP}:7077"

echo
echo "Starting Spark Cluster Deployment..."
echo

# Spark Master Node
echo "[INFO] Deploying Spark Master on ${MASTER_IP}..."
ssh ${SSH_USER}@${MASTER_IP} << EOF
    docker rm -f spark-master 2>/dev/null || true
    docker run -d \
        --name spark-master \
        --hostname spark-master \
        -p 7077:7077 \
        -p 8080:8080 \
        --network host \
        apache/spark:4.0.4 \
        /opt/spark/bin/spark-class org.apache.spark.deploy.master.Master
EOF
echo "[SUCCESS] Spark Master is running at ${MASTER_URL}"

# Spark Worker Nodes
for W_IP in "${WORKER1_IP}" "${WORKER2_IP}"; do
    echo "[INFO] Deploying Spark Worker on ${W_IP}..."
    ssh ${SSH_USER}@${W_IP} << EOF
        docker rm -f spark-worker 2>/dev/null || true
        docker run -d \
            --name spark-worker \
            --hostname spark-worker \
            -p 8081:8081 \
            --network host \
            apache/spark:${SPARK_VERSION} \
            /opt/spark/bin/spark-class org.apache.spark.deploy.worker.Worker ${MASTER_URL}
EOF
    echo "[SUCCESS] Worker deployed on ${W_IP}"
done

exit 0

# Jupyter Server Deployment
echo "[INFO] Deploying Jupyter Server on ${JUPYTER_IP}..."
ssh ${SSH_USER}@${JUPYTER_IP} << EOF
    docker rm -f jupyter-spark 2>/dev/null || true
    # Running Jupyter with PySpark pre-configured to point to your standalone cluster master
    docker run -d \
        --name jupyter-spark \
        -p 8888:8888 \
        -e SPARK_MASTER=${MASTER_URL} \
        apache/spark:${SPARK_VERSION} \
        /opt/spark/bin/spark-class org.apache.spark.deploy.master.Client \
        # Alternatively, run Jupyter notebook mapping spark context
EOF

# For standard Jupyter container, a better image or custom run command exposes port 8888 with PySpark:
# (If using base apache/spark image, we can run a jupyter command or spin up a jupyter/pyspark-notebook container)
ssh ${SSH_USER}@${JUPYTER_IP} << EOF
    docker rm -f jupyter-spark 2>/dev/null || true
    docker run -d \
        --name jupyter-spark \
        -p 8888:8888 \
        -p 4040:4040 \
        jupyter/pyspark-notebook:latest \
        start-notebook.sh --NotebookApp.token='' --NotebookApp.password=''
EOF

echo 
echo "Deployment Complete!"
echo "Spark Master UI: http://${MASTER_IP}:8080"
echo "Jupyter Notebook: http://${JUPYTER_IP}:8888"
echo 