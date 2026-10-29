import torch
from torch import nn
from torch.nn.functional import softmax
def list_to_tensor(list):
    return torch.tensor([list], dtype=torch.long)

class IntentGRU(nn.Module):
    def __init__(self, vocab_size, num_intents):
        super().__init__()
        embedding_dim = 41
        hidden_size = 64
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.gru = nn.GRU(embedding_dim, hidden_size, batch_first=True)
        self.output = nn.Linear(hidden_size, num_intents)

        self.criterion = nn.CrossEntropyLoss()
        self.optimizer = torch.optim.Adam(self.parameters(), lr=0.001)

    def forward(self, x):
        embbedded = self.embedding(x)
        output, hidden = self.gru(embbedded)
        logits = self.output(hidden[-1])

        return logits

    def train_step(self, x, y):
        self.optimizer.zero_grad()
        y_pred = self.forward(x)
        loss = self.criterion(y_pred, y)
        loss.backward()
        self.optimizer.step()
        return loss

    def predict(self, x):
        with torch.no_grad():
            logits = self.forward(x)
            probs = softmax(logits, dim=1)

        return probs

    def load(self, model_path):
        self.load_state_dict(torch.load(model_path))
        self.eval()