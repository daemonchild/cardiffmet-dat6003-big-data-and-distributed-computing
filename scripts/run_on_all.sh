#!/bin/bash

#
# Title:  Run Command **inside containers** on All Targets
# Author: Tom Rowan, ST20285213
#

# Configuration: (SERVER_IP CONTAINER_NAME)
TARGETS=(
    "192.168.100.150 spark-master"
    "192.168.100.150 jupyter-spark"
    "192.168.100.140 spark-worker"
    "192.168.100.141 spark-worker"
    "192.168.100.142 spark-worker"
)
# Make sure that authorized_keys are set up for passwordless SSH access to all servers in the TARGETS list.
SSH_USER="admin_user"

# ANSI Colour Codes
CYAN='\033[1;36m'
GREEN='\033[1;32m'
YELLOW='\033[1;33m'
RED='\033[1;31m'
MAGENTA='\033[1;35m'
NC='\033[0m'

# Check if a command was provided as an argument
if [ -z "$1" ]; then
    echo -e "${RED}[ERROR] No command provided!${NC}"
    echo "Usage: $0 \"your command to run inside container\""
    echo "Example: $0 \"python3 --version\""
    exit 1
fi

TARGET_COMMAND="$1"

# Loop through each target pair
for TARGET in "${TARGETS[@]}"; do
    read -r SERVER CONTAINER <<< "$TARGET"
    
    echo -e "${CYAN}--------------------------------------------------${NC}"
    echo -e "${CYAN}[INFO] Server: ${YELLOW}${SERVER}${CYAN} | Container: ${YELLOW}${CONTAINER}${NC}"
    echo -e "${CYAN}--------------------------------------------------${NC}"
    
    # SSH into the server and run docker exec
    ssh -o ConnectTimeout=5 "${SSH_USER}@${SERVER}" "docker exec ${CONTAINER} ${TARGET_COMMAND}"
    
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}[SUCCESS] Finished on ${SERVER} (${CONTAINER})${NC}\n"
    else
        echo -e "${RED}[WARNING] Command failed or container not running on ${SERVER} (${CONTAINER})${NC}\n"
    fi
done