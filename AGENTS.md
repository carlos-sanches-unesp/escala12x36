# Regras de desenvolvimento

- Leia `SPEC.md` antes de trabalhar e siga a especificação.
- Mantenha a solução simples e modifique apenas o necessário.
- Obtenha autorização antes de alterar o modelo científico, as equações
  ou o método numérico.
- Use `.venv` para o ambiente do projeto. Instalações de pacotes são locais
  à `.venv`. Novas dependências exigem aprovação.
- Use os comandos do Makefile. Execute `make format` e depois `make check`
  antes de concluir. Use `make run` para executar a escala quando a
  implementação estiver disponível.

A task is not complete while `make check` is failing.
