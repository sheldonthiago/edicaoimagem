# 🖼️ Processador de Imagens em Massa

Redimensiona imagens para **1200×1200px** com fundo branco, preservando a proporção original.

## ✅ Formatos suportados
JPG, PNG, WEBP, BMP, TIFF

---

## 🚀 Como usar no GitHub Codespaces

### 1. Abrir o Codespace
No seu repositório GitHub, clique em:
```
Code → Codespaces → Create codespace on main
```

### 2. Fazer upload das imagens
No painel de arquivos do VS Code (Codespaces), arraste suas imagens para a pasta `imagens/` — ou crie a pasta e faça upload por ela.

### 3. Rodar o script

```bash
# Processar todas as imagens da pasta imagens/
python processar_imagens.py imagens/

# Processar a pasta atual
python processar_imagens.py

# Processar arquivos específicos
python processar_imagens.py foto1.jpg foto2.png
```

### 4. Baixar os resultados
As imagens processadas ficam em `imagens/processadas_1200x1200/`.

Clique com o botão direito na pasta → **Download** para baixar tudo como .zip.

---

## ⚙️ O que o script faz
- Preserva a proporção original (sem distorcer)
- Centraliza a imagem no canvas 1200×1200
- Preenche as bordas com **fundo branco**
- Remove transparência (PNG transparente → fundo branco)
- Salva em JPG com qualidade 95
