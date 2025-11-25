# ✅ Checklist de Instalação

Use este checklist para garantir que tudo está funcionando corretamente.

## 📋 Pré-requisitos

- [ ] Python 3.10 ou superior instalado
  ```bash
  python --version
  ```

- [ ] pip instalado e atualizado
  ```bash
  pip --version
  pip install --upgrade pip
  ```

- [ ] Git instalado (opcional)
  ```bash
  git --version
  ```

## 🔧 Setup do Projeto

- [ ] Navegou até a pasta Back-end
  ```bash
  cd Back-end
  ```

- [ ] Criou ambiente virtual
  ```bash
  python -m venv venv
  ```

- [ ] Ativou ambiente virtual
  - Windows: `venv\Scripts\activate`
  - Linux/Mac: `source venv/bin/activate`

- [ ] Instalou dependências
  ```bash
  pip install -r requirements.txt
  ```

- [ ] Criou arquivo .env
  ```bash
  # Copiar .env.example ou criar manualmente
  ```

- [ ] Criou dataset
  ```bash
  python create_dataset.py
  ```

- [ ] Verificou que o arquivo `dataset/hoteis.xlsx` foi criado
  ```bash
  ls dataset/
  ```

## 🚀 Executar API

- [ ] Iniciou o servidor
  ```bash
  uvicorn app.main:app --reload
  ```

- [ ] Viu a mensagem de sucesso no terminal
  ```
  INFO:     Uvicorn running on http://0.0.0.0:8000
  ```

## 🧪 Testar API

- [ ] Acessou http://localhost:8000
  - Deve retornar mensagem de boas-vindas

- [ ] Acessou http://localhost:8000/docs
  - Deve mostrar Swagger UI

- [ ] Acessou http://localhost:8000/redoc
  - Deve mostrar ReDoc

- [ ] Testou endpoint /health
  ```bash
  curl http://localhost:8000/health
  ```
  - Deve retornar `{"status": "ok", "version": "1.0.0"}`

- [ ] Testou endpoint /api/v1/hotels
  ```bash
  curl http://localhost:8000/api/v1/hotels
  ```
  - Deve retornar lista de hotéis

- [ ] Testou endpoint com filtros
  ```bash
  curl "http://localhost:8000/api/v1/hotels?cidade=Lisboa"
  ```
  - Deve retornar hotéis filtrados

- [ ] Testou busca por ID
  ```bash
  curl http://localhost:8000/api/v1/hotels/1
  ```
  - Deve retornar um hotel específico

## 📚 Documentação

- [ ] Leu README.md
- [ ] Leu SETUP.md
- [ ] Leu INTEGRATION.md (se for integrar com frontend)
- [ ] Consultou API_EXAMPLES.md

## 🔌 Integração Frontend (opcional)

- [ ] Configurou CORS no .env
  ```env
  BACKEND_CORS_ORIGINS=["http://localhost:3000"]
  ```

- [ ] Testou requisição do frontend
  ```javascript
  fetch('http://localhost:8000/api/v1/hotels')
    .then(res => res.json())
    .then(data => console.log(data))
  ```

## 🧪 Testes Automatizados (opcional)

- [ ] Instalou dependências de dev
  ```bash
  pip install -r requirements-dev.txt
  ```

- [ ] Executou testes
  ```bash
  pytest
  ```

- [ ] Verificou cobertura
  ```bash
  pytest --cov=app
  ```

## ✅ Verificação Final

### ✓ API está funcionando se:

1. ✅ Servidor inicia sem erros
2. ✅ http://localhost:8000 responde
3. ✅ http://localhost:8000/docs abre Swagger
4. ✅ Endpoints retornam dados JSON
5. ✅ Filtros funcionam corretamente
6. ✅ Dataset tem dados

### ❌ Problemas Comuns

#### Erro: "Module not found"
**Solução:** Reinstalar dependências
```bash
pip install -r requirements.txt
```

#### Erro: "Port already in use"
**Solução:** Usar outra porta
```bash
uvicorn app.main:app --reload --port 8001
```

#### Erro: "Dataset file not found"
**Solução:** Criar dataset
```bash
python create_dataset.py
```

#### Erro: "Python not found"
**Solução:** Verificar instalação do Python
```bash
python --version
# ou
python3 --version
```

#### Erro: "pip not found"
**Solução:** Instalar pip
```bash
python -m ensurepip --upgrade
```

## 🎉 Sucesso!

Se todos os itens estão marcados, sua API está funcionando perfeitamente!

### Próximos passos:

1. Integrar com frontend Next.js
2. Adicionar mais dados ao dataset
3. Customizar endpoints conforme necessário
4. Explorar documentação interativa em `/docs`

## 💡 Dicas

- Use `/docs` para testar endpoints interativamente
- Consulte logs do terminal para debug
- Mantenha o ambiente virtual ativado ao trabalhar
- Use `Ctrl+C` para parar o servidor

## 📞 Precisa de Ajuda?

1. Consulte SETUP.md para instruções detalhadas
2. Veja API_EXAMPLES.md para exemplos de uso
3. Confira os logs do terminal para erros específicos
4. Verifique se todos os pré-requisitos estão instalados

---

**🎊 Parabéns! Sua API está pronta para uso!**
