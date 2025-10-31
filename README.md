# 🕵️‍♂️ Infostealer Toolkit

**Autor:** Eduardo Ornellas

> Ferramenta educativa e defensiva para analistas de Threat Intelligence e DFIR — conjunto de utilitários para auxiliar na análise local de dumps e logs relacionados a infostealers. ESTE REPOSITÓRIO é voltado **apenas** para fins defensivos, pesquisa e resposta a incidentes.

---

## 📋 Conteúdo do repositório

- `keyword_scanner.py` — scanner simples que busca palavras-chave em arquivos de texto (scripts, logs, dumps). Ideal para triagem rápida.  

---

## ⚠️ Aviso de Ética e Uso

Este projeto **não** deve ser usado para fins ilícitos. É destinado a equipes de defesa, investigadores autorizados e fins educacionais. Não faça scanning, parsing ou análise de dados sem **autorização**. Se encontrar infraestrutura ou dados obviamente criminosos, documente e notifique o CSIRT/CERT ou as autoridades competentes — **não interaja** com a infraestrutura.

---

## 🛠️ Instalação rápida

Recomenda-se usar um ambiente virtual (virtualenv / venv / poetry).

```bash
# clonar (substitua SEU_USUARIO pelo seu usuário GitHub)
git clone https://github.com/SEU_USUARIO/treinamento-infostealer.git
cd treinamento-infostealer

# criar e ativar virtualenv (exemplo com venv)
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux
# .venv\Scripts\activate    # Windows PowerShell

pip install -r requirements.txt
```

`requirements.txt` mínimo inclui:
```
tqdm>=4.66.0
python-dateutil>=2.8.2
pandas>=1.5.0
```

> Nota: `keyword_scanner.py` precisa apenas de `tqdm`. `parser/parse_logs.py` usa também `pandas` e `python-dateutil` para sumarização/normalização.

---

## 🚀 Uso — `keyword_scanner.py` (varredura por palavra-chave)

Exemplo de execução:

```bash
# buscar palavra "token" no diretório atual
python keyword_scanner.py --keyword "token"

# buscar em diretório específico
python keyword_scanner.py --keyword "password" -d /home/usuario/Downloads/stealer_logs
```

Saída: lista de arquivos (relativo ao diretório base), número da linha e trecho contendo a palavra-chave. Útil para triagem inicial em grandes dumps de texto.

---
## 📚 Links úteis

> **Observação:** aqui listamos recursos legítimos de pesquisa e ferramentas orientadas à defesa.

### 🔎 Ferramentas de levantamento e análise (OSINT / infraestrutura)
- Shodan — https://www.shodan.io/  
- Censys — https://search.censys.io/  
- URLScan — https://urlscan.io/  
- VirusTotal — https://www.virustotal.com/  
- Any.Run — https://any.run/  
- Abuse.ch — https://abuse.ch/ (feeds e recursos)  
- ThreatFox (Abuse.ch) — https://threatfox.abuse.ch/

### 🧾 Feeds & Repositórios de amostras (defesa / pesquisa)
- MalwareBazaar — https://bazaar.abuse.ch/  
- VirusTotal Public API / Community — https://www.virustotal.com/  
- MISP (open-source threat sharing) — https://www.misp-project.org/  

### 🧩 Outros repositórios e APPS
- DeepDarkCTI — https://github.com/fastfire/deepdarkCTI  
- Telemetry - https://www.telemetryapp.io

---

## 💬 Contribuindo

Contribuições defensivas e melhorias são bem-vindas. Abra um _issue_ para discutir mudanças significativas antes de enviar _pull requests_.

---

## 📝 Licença

Projeto distribuído sob a licença **MIT**. Consulte o arquivo `LICENSE` para o texto completo.

---

## 📫 Contato

**Eduardo Ornellas**
GitHub: https://github.com/EduardoSartorii  
E-mail: `eduardo.ornellas@outlook.com.br`

---