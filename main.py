import torch

device = 'cuda' if torch.cuda.is_available() else 'xpu' if torch.xpu.is_available() else 'cpu'

if __name__ == '__main__':
    print(device)