import pandas as pd
import numpy as np

import torch
import torch.nn as nn
import torch.optim as optim

from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

# carregar dataset
df = pd.read_csv('data/cybersecurity_dataset.csv')

# verificar dados
print(df.head())

# vetorização
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(df['mensagem']).toarray()

# transformar categorias em números
encoder = LabelEncoder()

y = encoder.fit_transform(df['categoria'])

# Divisão

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Tensores

X_train = torch.tensor(X_train, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.long)

# Modelo

class SecurityModel(nn.Module):

    def __init__(self, input_size, hidden_size, output_size):
        super(SecurityModel, self).__init__()

        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)
        return x

model = SecurityModel(
    input_size=X_train.shape[1],
    hidden_size=128,
    output_size=len(set(y))
)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Treinamento

for epoch in range(200):

    outputs = model(X_train)

    loss = criterion(outputs, y_train)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 20 == 0:
        print(f'Epoch {epoch} | Loss: {loss.item()}')

# Salvar modelo

torch.save(model.state_dict(), 'model/security_model.pth')

print('Modelo treinado com sucesso!')