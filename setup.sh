#!/bin/bash
python3 -m venv local_env

source local_env/bin/activate

pip install matplotlib

echo "Now use source local_env/bin/activate"