from behave import given, when, then

# Simulação do Banco de Dados (O que o TDD validaria)
banco_dados = []

@given('que o sistema possui o livro "{titulo}" com preço "{preco}"')
def step_impl(context, titulo, preco):
    banco_dados.append({"titulo": titulo, "preco": preco, "status": "Disponível"})

@when('o usuário pesquisa por "{pesquisa}"')
def step_impl(context, pesquisa):
    # Lógica de busca
    context.resultado = next((item for item in banco_dados if item["titulo"] == pesquisa), None)

@then('o sistema deve retornar "Disponível" e o preço "{preco_esperado}"')
def step_impl(context, preco_esperado):
    assert context.resultado is not None
    assert context.resultado["status"] == "Disponível"
    assert context.resultado["preco"] == preco_esperado