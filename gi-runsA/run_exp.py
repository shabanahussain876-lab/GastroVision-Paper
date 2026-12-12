import sys
sys.path.insert(0, '/kaggle/input/datasets/rija00/gi-code')
import config, train_dual
name = sys.argv[1]
train_dual.run_dual(name, config.EXPERIMENTS[name])
