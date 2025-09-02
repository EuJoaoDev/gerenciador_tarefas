# 📋 Projeto Básico de Lista de Tarefas em Python

Este é um pequeno projeto em **Python** que demonstra o uso de **tuplas** e **listas** para gerenciar uma lista de tarefas de forma simples.  

O objetivo é praticar conceitos fundamentais de estruturas de dados, como **imutabilidade** das tuplas e **mutabilidade** das listas.

---

## 🚀 Funcionalidades

- Criar tarefas representadas como **tuplas** no formato:

  ```
  (nome_da_tarefa, categoria, status)
  ```

  - `nome_da_tarefa`: descrição da atividade (ex: `"Aprender Python"`)
  - `categoria`: área relacionada (ex: `"Estudo"`, `"Casa"`, `"Trabalho"`)
  - `status`: indica se a tarefa foi concluída ou não (`True`, `False`, `"Pendente"`, etc.)

- Armazenar várias tarefas em uma **lista mutável**.
- Adicionar novas tarefas à lista.
- Percorrer a lista e imprimir as tarefas de forma **formatada**.

---

## 📂 Estrutura do Código

```python
# Uma tupla para representar uma única tarefa
minha_tarefa = ('Aprender Python', 'Estudo', 'Pendente')

# Uma lista para armazenar várias tarefas
lista_de_tarefas = [minha_tarefa]

# Criando outras tarefas
tarefa_compras = ('Fazer compras', 'Casa', False)
tarefa_email = ('Enviar e-mail para o chefe', 'Trabalho', True)

# Adicionando as novas tarefas à lista
lista_de_tarefas.append(tarefa_compras)
lista_de_tarefas.append(tarefa_email)

# Imprime a lista completa
print(lista_de_tarefas)

# Imprime cada tarefa formatada
for tarefa in lista_de_tarefas:
    print(f'Tarefa: {tarefa[0]} | Categoria: {tarefa[1]} | Concluída: {tarefa[2]}')
```

---

## 📌 Exemplo de Saída

Ao rodar o programa, a saída será algo como:

```
[('Aprender Python', 'Estudo', 'Pendente'), ('Fazer compras', 'Casa', False), ('Enviar e-mail para o chefe', 'Trabalho', True)]
Tarefa: Aprender Python | Categoria: Estudo | Concluída: Pendente
Tarefa: Fazer compras | Categoria: Casa | Concluída: False
Tarefa: Enviar e-mail para o chefe | Categoria: Trabalho | Concluída: True
```

---

## 🛠️ Tecnologias Utilizadas

- [Python 3](https://www.python.org/) 🐍

---

## 🎯 Objetivo do Projeto

Este projeto foi criado com fins **educacionais**, servindo como introdução a:

- Estruturas de dados em Python (`tuple` e `list`);
- Percorrer listas com `for`;
- Uso de **f-strings** para formatação de texto.

---

## 📖 Possíveis Melhorias

- Trocar o status da tarefa (`True`/`False`) por algo mais legível (ex: `"Concluída"` ou `"Pendente"`).
- Criar funções para adicionar, remover ou atualizar tarefas.
- Utilizar **dicionários** ao invés de tuplas para maior clareza.
- Criar uma versão interativa onde o usuário digite suas tarefas.

---

👨‍💻 Autor: *João Victor*
