#!/bin/bash
#SBATCH --job-name=backtest_optimized
#SBATCH --output=prod_%j.out
#SBATCH --error=prod_%j.err
#SBATCH --time=24:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G

# Print job info
echo "Job started at: $(date)"
echo "Running on node: $(hostname)"
echo "Job ID: $SLURM_JOB_ID"
echo "Memory allocated: $SLURM_MEM_PER_NODE MB"
echo "CPUs allocated: $SLURM_CPUS_PER_TASK"

# Load any necessary modules (adjust as needed for your cluster)
# module load python

# Install psutil if not already installed (for memory monitoring)
pip install --user psutil 2>/dev/null || true

# Run the Python script
python /home/stiten/Documents/sf-quant-labs/labs/backtest_optimized.py

echo "Job finished at: $(date)"