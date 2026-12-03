#!/bin/bash

#
# Title: Deploy Physical Spark Cluster and Jupyter Notebook
# Author: Tom Rowan, ST20285213
#

# Exit immediately if a command exits with a non-zero status
set -e

# ANSI Colour Codes
CYAN='\033[1;36m'
GREEN='\033[1;32m'
YELLOW='\033[1;33m'
RED='\033[1;31m'
MAGENTA='\033[1;35m'
NC='\033[0m'

# Configuration Variables
# Make sure that authorized_keys are set up for passwordless SSH access to all servers.
SSH_USER="admin_user"
JUPYTER_IP="192.168.100.10"
MASTER_IP="${JUPYTER_IP}"  # Master runs on the Jupyter server node

# Worker IPs
WORKER_IPS=("192.168.100.1" "192.168.100.2" "192.168.100.3")

SPARK_VERSION="3.5.0"
JUPYTER_IMAGE="daemonchild/jupyter-spark:spark-${SPARK_VERSION}"
MASTER_URL="spark://${MASTER_IP}:7077"
NFS_DATA_DIR="/mnt/nfs/sparkdata/DAT6003-Citibike"

echo -e "${CYAN}--------------------------------------------------${NC}"
echo -e "${YELLOW}Starting Spark Cluster & Jupyter Deployment...${NC}"
echo -e "${CYAN}--------------------------------------------------${NC}"

echo -e "${YELLOW}[INFO] Spark Version: ${SPARK_VERSION}${NC}"
echo -e "${YELLOW}[INFO] Jupyter Image: ${JUPYTER_IMAGE}${NC}"
echo -e "${YELLOW}[INFO] NFS Data Directory: ${NFS_DATA_DIR}${NC}"

# Spark Master & Jupyter Server Node Combined
echo -e "${YELLOW}[INFO] Deploying Spark Master and Jupyter on ${JUPYTER_IP}...${NC}"
ssh ${SSH_USER}@${JUPYTER_IP} << EOF
    # Stop existing containers if present
docker rm -f spark-master 2>/dev/null || true

docker run -d \
    --name spark-master \
    --network host \
    -v ${NFS_DATA_DIR}/data:/opt/spark/data \
    -e SPARK_LOCAL_IP=${JUPYTER_IP} \
    -e SPARK_MASTER_HOST=${JUPYTER_IP} \
    -e SPARK_MASTER_PORT=7077 \
    apache/spark:${SPARK_VERSION} \
    /opt/spark/bin/spark-class org.apache.spark.deploy.master.Master

    echo -e "${YELLOW}[INFO] Starting Python 3.8-compatible Jupyter Notebook...${NC}"
    docker rm -f jupyter-spark  2>/dev/null || true
    docker run -d \
        --name jupyter-spark \
        --network host \
        -v ${NFS_DATA_DIR}/data:/opt/spark/data \
        -v ${NFS_DATA_DIR}/notebooks:/home/jovyan/work \
        -e SPARK_LOCAL_IP=${JUPYTER_IP} \
        -e PYSPARK_PYTHON=python3 \
        ${JUPYTER_IMAGE} \
        start-notebook.sh --NotebookApp.token='' --NotebookApp.password=''
EOF

echo -e "${GREEN}[SUCCESS] Spark Master and Jupyter running on ${JUPYTER_IP}${NC}"


# Spark Worker Nodes
for W_IP in "${WORKER_IPS[@]}"; do
    echo -e "${YELLOW}[INFO] Re-deploying Spark Worker on ${W_IP} without custom hostname...${NC}"
    ssh admin_user@${W_IP} << EOF
        docker rm -f spark-worker 2>/dev/null || true
        docker run -d \
            --name spark-worker \
            --network host \
            -e SPARK_LOCAL_IP=${W_IP} \
            -e PYSPARK_PYTHON=python3 \
            -v ${NFS_DATA_DIR}/data:/opt/spark/data \
            apache/spark:${SPARK_VERSION} \
            /opt/spark/bin/spark-class org.apache.spark.deploy.worker.Worker ${MASTER_URL}
EOF
done

echo -e "${CYAN}--------------------------------------------------${NC}"
echo -e "${GREEN}[SUCCESS] Deployment Completed${NC}"
echo -e "${YELLOW}[INFO] Spark Master UI: http://${MASTER_IP}:8080${NC}"
echo -e "${YELLOW}[INFO] Jupyter Notebook: http://${JUPYTER_IP}:8888${NC}"
echo -e "${CYAN}--------------------------------------------------${NC}"