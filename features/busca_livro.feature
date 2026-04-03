# language: pt
Funcionalidade: Busca de disponibilidade

  Cenário: Usuário busca livro existente
    Dado que o sistema possui o livro "Dom Casmurro" com preço "R$ 25,00"
    Quando o usuário pesquisa por "Dom Casmurro"
    Então o sistema deve retornar "Disponível" e o preço "R$ 25,00"