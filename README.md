<div align="center">

<img src="assets/banner.png" alt="Merge PDFs Banner" width="100%\" />

# 📎 Merge PDFs

Um script Python **simples, limpo e amigável para iniciantes** que junta dois arquivos PDF em um só.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![pypdf](https://img.shields.io/badge/lib-pypdf-4B8BBE)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

## ✨ O que ele faz

Recebe **dois PDFs** como entrada e gera **um único PDF** com todas as páginas, na ordem em que foram informados. Tudo isso em pouquíssimas linhas de código, usando a biblioteca [`pypdf`](https://pypi.org/project/pypdf/).

## 🚀 Como usar

### 1. Instale a dependência

```bash
pip install -r requirements.txt
```

### 2. Rode o script

**Modo linha de comando:**

```bash
python merge_pdfs.py arquivo1.pdf arquivo2.pdf saida.pdf
```

**Modo interativo** (sem argumentos, ele pergunta os caminhos):

```bash
python merge_pdfs.py
```

## 📂 Estrutura

```
.
├── merge_pdfs.py     →   # Script principal
├── requirements.txt  →   # Dependência (pypdf)
├── .gitignore        →   # Arquivos ignorados pelo Git
├── LICENSE           →   # Licença do projeto
└── README.md         →    # Documentação e instruções de uso
```

## 🧠 Como funciona (resumo)

1. Lê cada PDF com `PdfReader`.
2. Copia as páginas para um `PdfWriter`.
3. Salva o resultado em um novo arquivo `.pdf`.

> O código está todo comentado em português para facilitar o aprendizado. 👇

## 📜 Licença

MIT — sinta-se livre para usar, modificar e compartilhar.
