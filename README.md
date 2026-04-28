# 🏭 Sistema de Gestão de Peças Industriais

Sistema de automação digital para controle de produção e qualidade de peças fabricadas em linha de montagem industrial.

---

## 📋 Funcionalidades

- **Cadastro de peças** com avaliação automática de qualidade
- **Critérios de aprovação:**
  - Peso entre 95g e 105g
  - Cor azul ou verde
  - Comprimento entre 10cm e 20cm
- **Armazenamento em caixas** (máx. 10 peças por caixa)
- **Fechamento automático** de caixa ao atingir capacidade
- **Relatório consolidado** com totais e taxas de aprovação

---

## ▶️ Como executar

### Pré-requisitos
- Python 3.8 ou superior instalado
- Sem dependências externas (usa apenas a biblioteca padrão)

### Passo a passo

```bash
# 1. Clone ou baixe o repositório
git clone https://github.com/seu-usuario/sistema-pecas-industriais.git

# 2. Acesse a pasta do projeto
cd sistema-pecas-industriais

# 3. Execute o programa
python sistema_pecas.py
```

> No Windows, utilize `python sistema_pecas.py`
> No Linux/Mac, utilize `python3 sistema_pecas.py`

---

## 🖥️ Exemplos de uso

### Cadastro de uma peça APROVADA

```
Escolha uma opção: 1

==================================================
  CADASTRAR NOVA PEÇA
==================================================
  ID gerado automaticamente: 1
  Peso (g): 100
  Cor: azul
  Comprimento (cm): 15

  ✅ Peça #1 APROVADA e armazenada com sucesso!
```

### Cadastro de uma peça REPROVADA

```
Escolha uma opção: 1

==================================================
  CADASTRAR NOVA PEÇA
==================================================
  ID gerado automaticamente: 2
  Peso (g): 80
  Cor: vermelho
  Comprimento (cm): 25

  ❌ Peça #2 REPROVADA pelos seguintes motivos:
     • Peso fora do intervalo (80g — esperado entre 95g e 105g)
     • Cor inválida ('vermelho' — aceitas: azul, verde)
     • Comprimento fora do intervalo (25cm — esperado entre 10cm e 20cm)
```

### Fechamento automático de caixa

```
  ✅ Peça #10 APROVADA e armazenada com sucesso!

  📦 Caixa #1 fechada com 10 peças!
```

### Relatório final

```
============================================================
         RELATÓRIO FINAL — SISTEMA DE GESTÃO DE PEÇAS
============================================================

  Total de peças cadastradas : 12
  Total de peças APROVADAS   : 9
  Total de peças REPROVADAS  : 3
  Caixas utilizadas          : 1 (0 fechada(s) + 1 em aberto)

  --- DETALHAMENTO DAS REPROVAÇÕES ---
  • Peso fora do padrão      : 1 peça(s)
  • Cor inválida             : 2 peça(s)

  Peças reprovadas (IDs):  2, 5, 8

  Taxa de aprovação          : 75.0%
============================================================
```

---

## 🗂️ Estrutura do projeto

```
sistema-pecas-industriais/
├── sistema_pecas.py   # Código-fonte principal
└── README.md          # Este arquivo
```

---

## 👨‍💻 Tecnologias utilizadas

- **Python 3** — linguagem principal
- Estruturas: listas, dicionários, funções, laços `while/for`, condicionais `if/elif/else`
- Sem bibliotecas externas necessárias
