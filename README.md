# Agente Inteligente de Conscientização em Segurança de Redes

## Descrição

O projeto consiste em um agente inteligente desenvolvido em Python com foco em conscientização sobre segurança de redes e segurança digital.

O sistema conversa com o usuário através de um site e fornece:

* Orientações sobre golpes virtuais;
* Identificação de possíveis ataques;
* Recomendações de segurança;
* Educação digital;
* Boas práticas de segurança da informação.

O objetivo principal é educacional, podendo ser utilizado em:

* Projetos de extensão;
* Aulas de segurança da informação;
* TCC;
* Laboratórios de IA;

---

# Tecnologias Utilizadas

## Linguagem

* Python 3.12+

## Inteligência Artificial

* PyTorch
* Scikit-Learn
* NumPy
* Pandas

## Visualização de Dados

* Seaborn
* Matplotlib

## Backend Web

* Flask

## Frontend

* HTML5
* CSS3
* JavaScript

---

# Estrutura do Projeto

```text
agente-seguranca/
│
├── app.py
├── train_model.py
│
├── data/
│   └── cybersecurity_dataset.csv
│
├── model/
│   └── security_model.pth
│
├── utils/
│   ├── chatbot_engine.py
│   └── preprocess.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── requirements.txt
```

---

# Pré-requisitos

Antes de começar, instale:

* Python 3.12 ou superior;
* VS Code;
* Git (opcional).

---

# Instalação do Python

## Windows

Baixe o Python:

* [https://www.python.org/downloads/](https://www.python.org/downloads/)

Durante a instalação:

Marque a opção:

```text
Add Python to PATH
```

Depois confirme:

```bash
python --version
```

---

# Criando o Ambiente Virtual

Dentro da pasta do projeto:

```bash
python -m venv venv
```

---

# Ativando o Ambiente Virtual

## Windows

```bash
venv\Scripts\activate
```

## Linux

```bash
source venv/bin/activate
```

Quando ativado aparecerá:

```text
(venv)
```

no terminal.

---

# Instalando Dependências

## Instalação Individual

```bash
pip install numpy
pip install pandas
pip install torch
pip install scikit-learn
pip install seaborn
pip install matplotlib
pip install flask
```

---

# Instalação Completa

Você também pode instalar tudo de uma vez:

```bash
pip install numpy pandas torch scikit-learn seaborn matplotlib flask
```

---

# Criando o requirements.txt

Crie um arquivo chamado:

```text
requirements.txt
```

Conteúdo:

```text
numpy
pandas
torch
scikit-learn
seaborn
matplotlib
flask
```

---

# Instalando Dependências via requirements.txt

```bash
pip install -r requirements.txt
```

---

# Explicação das Bibliotecas

| Biblioteca   | Função                         |
| ------------ | ------------------------------ |
| NumPy        | Operações matemáticas e arrays |
| Pandas       | Manipulação de datasets        |
| Torch        | Inteligência Artificial        |
| Torch.nn     | Construção de redes neurais    |
| Scikit-Learn | Machine Learning               |
| Seaborn      | Visualização de dados          |
| Matplotlib   | Geração de gráficos            |
| Flask        | Servidor Web                   |

---

# Dataset

Crie o arquivo:

```text
/data/cybersecurity_dataset.csv
```

Exemplo:

```csv
mensagem,categoria
Clique aqui para atualizar sua senha,phishing
Seu computador foi bloqueado,ransomware
Atualização crítica disponível,malware
Rede Wi-Fi pública detectada,wifi
Senha fraca encontrada,senha
```

---

# Corrigindo Importações

## Importações Corretas

```python
import numpy as np
import pandas as pd

import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

import seaborn as sns
import matplotlib.pyplot as plt
```

---

# Treinando o Modelo

Execute:

```bash
python train_model.py
```

Se tudo funcionar corretamente aparecerá:

```text
Modelo treinado com sucesso!
```

E será criado:

```text
/model/security_model.pth
```

---

# Executando o Sistema Web

Execute:

```bash
python app.py
```

Saída esperada:

```text
Running on http://127.0.0.1:5000
```

---

# Acessando o Site

Abra o navegador:

```text
http://127.0.0.1:5000
```

---

# Exemplos de Perguntas

## Exemplo 1

```text
Recebi um e-mail pedindo minha senha.
```

Resposta:

```text
Possível tentativa de phishing.
Nunca informe senhas pessoais.
```

---

## Exemplo 2

```text
Conectei em um Wi-Fi público.
```

Resposta:

```text
Evite redes públicas sem VPN.
```

---

# Possíveis Melhorias

## Inteligência Artificial

Adicionar:

* BERT;
* Transformers;
* LLM;
* LangChain;
* RAG;
* IA generativa.

---

## Segurança

Adicionar:

* Login;
* Criptografia;
* Scanner de URLs;
* Detecção de phishing em tempo real;
* Upload de imagens suspeitas;
* Banco de dados.

---

# Problemas Comuns

## Erro: TfidfVectorizer

Solução:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
```

---

## Erro: No module named torch

Solução:

```bash
pip install torch
```

---

## Erro: No module named flask

Solução:

```bash
pip install flask
```

---

# Executando no VS Code

## Abrir Projeto

```text
Arquivo → Abrir Pasta
```

Selecione:

```text
agente-seguranca
```

---

# Selecionar Interpretador Python

No VS Code:

```text
CTRL + SHIFT + P
```

Digite:

```text
Python: Select Interpreter
```

Selecione:

```text
venv
```

---

# Objetivo Educacional

Este projeto demonstra:

* Inteligência Artificial;
* Machine Learning;
* NLP;
* Desenvolvimento Web;
* Segurança da Informação;
* Integração entre IA e aplicações Web.

---

# Licença

Projeto educacional.

Uso livre para fins acadêmicos.
