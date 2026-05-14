import torch
from torch import nn
class IrisModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer1 = nn.Linear(in_features=4,out_features=16)
        self.layer2 = nn.Linear(in_features=16,out_features=8)
        self.layer3 = nn.Linear(in_features=8,out_features=3)
        self.relu = nn.ReLU()

    def forward (self,x):
        return self.layer3(self.relu(self.layer2(self.relu(self.layer1(x)))))