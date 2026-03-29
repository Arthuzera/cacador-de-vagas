# 🕷️ Caçador de Vagas Automatizado (Job Hunter Bot)

Um projeto de automação web desenvolvido em **Python** para extrair, limpar e organizar vagas de emprego de grandes plataformas (LinkedIn e Indeed) diretamente para planilhas CSV.

## 🎯 Objetivo do Projeto
Demonstrar habilidades práticas em automação web moderna, manipulação do DOM, engenharia reversa básica de navegação e estruturação de dados. O robô simula a navegação humana para coletar informações dinâmicas sem a necessidade de APIs oficiais, lidando com páginas de carregamento complexo.

## 🚀 Tecnologias Utilizadas
* **Python 3.12+** (Linguagem principal)
* **Playwright** (Navegação Web e manipulação de elementos dinâmicos/JS)
* **Pandas** (Tratamento de dados e exportação para CSV)
* **Datetime** (Geração de logs e versionamento de arquivos)

## ⚙️ Funcionalidades
- [x] Extração de vagas públicas do **LinkedIn** filtradas pelas últimas 24 horas.
- [x] Extração de vagas do **Indeed** com montagem dinâmica de links.
- [x] Parametrização fácil: altere o cargo (ex: "Desenvolvedor Python") e o local (ex: "Brasil") diretamente nas variáveis.
- [x] Geração automática de arquivos `.csv` com carimbo de data/hora (evitando sobrescrita e erro de permissão no Windows).
- [x] Execução em ambiente virtual seguro (`venv`).

## 🛠️ Como Instalar e Rodar na sua Máquina

**1. Clone o repositório:**
```bash
git clone [https://github.com/SEU_USUARIO/cacador-de-vagas.git](https://github.com/SEU_USUARIO/cacador-de-vagas.git)
cd cacador-de-vagas