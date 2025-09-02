# Uma tupla para representar uma única tarefa. Tuplas são imutáveis.
minha_tarefa = ('Aprender Python', 'Estudo', 'Pendente')

# Uma lista para armazenar várias tarefas. Listas são mutáveis.
lista_de_tarefas = [minha_tarefa]

# Criando outras tuplas para novas tarefas.
tarefa_compras = ('Fazer compras', 'Casa', False)
tarefa_email = ('Enviar e-mail para o chefe', 'Trabalho', True)

# Adicionando as novas tuplas à lista.
lista_de_tarefas.append(tarefa_compras)
lista_de_tarefas.append(tarefa_email)

# Imprime a lista completa.
print(lista_de_tarefas)

# Percorre a lista e imprime cada tarefa de forma formatada.
for tarefa in lista_de_tarefas:
    # A f-string (string formatada) permite inserir valores de variáveis
    # diretamente em uma string.
    # No loop, a variável 'tarefa' é uma tupla. Usamos os índices para
    # acessar cada elemento da tupla:
    # 'tarefa[0]' acessa o nome ('Aprender Python', 'Fazer compras', etc.).
    # 'tarefa[1]' acessa a categoria ('Estudo', 'Casa', etc.).
    # 'tarefa[2]' acessa o status ('Pendente', False, etc.).
    print(f'Tarefa: {tarefa[0]} | Categoria: {tarefa[1]} | Concluída: {tarefa[2]}')