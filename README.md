# File Organizer

Um script Python simples para organizar arquivos em uma pasta de origem com base em extensões definidas em `config.json`.

## 📁 Estrutura do projeto

- `organizador.py` - script principal que lê `config.json`, classifica e move os arquivos.
- `config.json` - configuração da pasta origem e regras de categoria por extensão.
- `organizar.bat` - atalho para executar o script no Windows.
- `organizador.log` - log de eventos gerado em cada execução.

## ⚙️ Requisitos

- Python 3.7+
- Sistema Windows (funciona também em outros SOs via linha de comando se o caminho da pasta for válido)

## 🛠️ Configuração

1. Edite `config.json`:
   - `origem`: caminho da pasta onde os arquivos serão organizados.
   - `regras`: mapeamento de pasta de destino para lista de extensões.

Exemplo:
```json
{
  "origem": "C:/Users/wilso/Downloads",
  "regras": {
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Compactados": [".zip", ".rar", ".tar", ".gz"],
    "Executáveis": [".exe", ".msi"],
    "Scripts": [".py", ".js", ".bat"]
  }
}
```

## ▶️ Execução

Via Python:
```bash
python organizador.py
```

Via Windows:
- Clique em `organizar.bat` ou execute no terminal:
```bash
organizar.bat
```

## 🔍 Comportamento

- Move arquivos de `origem` para subpastas com base nas extensões mapeadas.
- Ignora diretórios e extensões não listadas.
- Cria pastas de destino automaticamente, se necessário.
- Em caso de nome duplicado, renomeia para `nome (1).ext`, `nome (2).ext` etc.
- Log de ações e erros em `organizador.log`.

## 🧩 Observações

- Se `config.json` faltar ou estiver com JSON inválido, exibirá erro e não organiza.
- Verifique se tem permissão de leitura/escrita na pasta de origem.

## ✅ Melhorias sugeridas

- Suporte a mover arquivos recursivamente.
- GUI ou parâmetro via linha de comando.
- Opção para excluir/arquivar arquivos não mapeados.
