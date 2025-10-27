#!/bin/bash
#SBATCH --job-name=backtest.py
#SBATCH --output=prod_%j.out
#SBATCH --error=prod_%j.err
#SBATCH --time=24:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G

# Load any necessary modules (adjust as needed for your cluster)
# module load python

# Run the Python script
python /home/stiten/Documents/sf-quant-labs/labs/backtest.py