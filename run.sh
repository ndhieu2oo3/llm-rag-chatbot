#!/bin/bash
set -e

echo "======================================"
echo " LLM RAG Chatbot - Run Script"
echo "======================================"

# -------- CONFIG --------
ENV_NAME="chatbot"
PYTHON_VERSION="3.10"

MODEL_PATH="./model/Qwen3-4B-Instruct-2507"
MODEL_NAME="Qwen3-4B-Instruct-2507"

VLLM_PORT=8001
APP_PORT=8000

CUDA_DEVICE=${DEVICE:-1}

# Disable unused backends in transformers (VERY IMPORTANT)
export TRANSFORMERS_NO_TF=1
export TRANSFORMERS_NO_FLAX=1
# ------------------------

echo "[1/7] Checking conda environment..."

if ! conda info --envs | grep -q "$ENV_NAME"; then
  echo "Conda env not found. Creating $ENV_NAME..."
  conda create -n $ENV_NAME python=$PYTHON_VERSION -y
else
  echo "Conda env $ENV_NAME already exists."
fi

echo "[2/7] Activating conda environment..."
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate $ENV_NAME
export PYTHONPATH="$(pwd)"
python -m pip install --upgrade pysqlite3-binary

echo "[3/7] Installing dependencies..."
python -m pip install --upgrade pip

# Defensive cleanup (TensorFlow should NEVER be here)
# pip uninstall -y tensorflow tensorflow-cpu >/dev/null 2>&1 || true

python -m pip install -r requirements.txt > ./log/install.log 2>&1

echo "Dependencies installed."

echo "[4/7] Running setup script (download model if needed)..."
python set_up.py

echo "[5/7] Checking vLLM server..."

set +e
curl -s http://localhost:$VLLM_PORT/v1/models > /dev/null
VLLM_RUNNING=$?
set -e

if [ $VLLM_RUNNING -eq 0 ]; then
  echo "vLLM server already running on port $VLLM_PORT. Reusing it."
else
  echo "vLLM not running. Starting vLLM server..."

  mkdir -p log

  CUDA_VISIBLE_DEVICES=$CUDA_DEVICE \
  python -m vllm.entrypoints.openai.api_server \
    --model $MODEL_PATH \
    --served-model-name $MODEL_NAME \
    --port $VLLM_PORT \
    --gpu-memory-utilization 0.8 \
    --max-model-len 1000 \
    > ./log/vllm.log 2>&1 &

  VLLM_PID=$!
  echo "vLLM started (PID=$VLLM_PID)"
  echo "Waiting for vLLM to be ready..."
  sleep 10
fi

echo "[6/7] Starting Streamlit app..."

STREAMLIT_PORT=$APP_PORT \
streamlit run app/main.py \
  --server.port $APP_PORT \
  --server.address 0.0.0.0 \
  > ./log/app.log 2>&1 &

APP_PID=$!
sleep 3

echo "[7/7] All services started"

echo "======================================"
echo " 🚀 RAG Chatbot is running"
echo "--------------------------------------"
echo " LLM API   : http://localhost:$VLLM_PORT"
echo " Web UI    : http://localhost:$APP_PORT"
echo " vLLM log  : ./log/vllm.log"
echo " App log   : ./log/app.log"
echo "--------------------------------------"
echo " Press Ctrl+C to stop"
echo "======================================"

trap "echo 'Stopping...'; kill $VLLM_PID $APP_PID" SIGINT SIGTERM
wait