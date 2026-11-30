# Sistema Financeiro — POO II

Projeto desenvolvido para a disciplina de Programação Orientada a Objetos II, com o objetivo de aplicar conceitos de orientação a objetos, padrões de projeto, arquitetura em camadas, persistência de dados e testes automatizados.

O sistema permite registrar lançamentos financeiros, consultar lançamentos e gerar relatórios mensais com totais de créditos, débitos e saldo.

## Funcionalidades

- Cadastro de lançamentos financeiros.
- Classificação entre crédito e débito.
- Organização por categorias.
- Listagem de lançamentos cadastrados.
- Geração de relatórios mensais.
- Persistência dos dados utilizando SQLite.
- Importação de extratos.
- Exportação de relatórios em CSV e HTML.
- Registro de eventos de domínio.
- Auditoria e alertas para lançamentos de valor elevado.

# Decisões de projeto

## 1. No Fechamento, os lançamentos são copiados ou referenciados?

Os lançamentos são **referenciados**, e não copiados.

O Fechamento recebe uma lista de lançamentos e utiliza esses objetos para realizar os cálculos financeiros. Dessa forma, não é necessário criar novas instâncias para calcular os totais, créditos, débitos e saldo de determinado período.

## 2. Conciliação é uma classe própria ou um método de Fechamento?

A Conciliação foi criada como uma **classe própria**.

O Fechamento é responsável por organizar os lançamentos e realizar os cálculos financeiros, enquanto a Conciliação verifica se os valores estão equilibrados.

Essa separação mantém cada classe com uma responsabilidade específica.

## 3. O que acontece quando não existem lançamentos no período?

O Fechamento continua sendo válido mesmo quando não existem lançamentos.

Nesse caso, os cálculos retornam zero:

- Total: 0
- Créditos: 0
- Débitos: 0
- Saldo: 0

Essa situação não é considerada um erro, pois um período sem movimentações financeiras é válido.

## 4. E quando a conciliação não bate?

Quando os valores de créditos e débitos não estão equilibrados, o método `esta_conciliado()` retorna `False`.

Não é lançada uma exceção, pois uma divergência de valores não impede o funcionamento do sistema. Ela apenas indica que aquele fechamento não está conciliado.

## 5. Como o projeto foi organizado em camadas?

O projeto foi organizado para separar as responsabilidades e reduzir o acoplamento entre as partes do sistema.

A estrutura principal é dividida em:

- **Domínio:** contém as entidades e regras de negócio, como Lancamento, Categoria, Fechamento e Conciliacao.
- **Aplicação:** contém os casos de uso, contratos e manipuladores de eventos.
- **Infraestrutura:** contém implementações técnicas, como os repositórios SQLite e em memória e o barramento de eventos.
- **Interface:** fica no arquivo `main.py`, responsável pela interação com o usuário.

A camada de domínio não depende da aplicação nem da infraestrutura. A aplicação depende de contratos, e não diretamente das implementações de infraestrutura.

A injeção de dependências permite fornecer aos casos de uso os repositórios e outros componentes de que precisam.

O arquivo `financeiro/composicao.py` funciona como raiz de composição, sendo responsável por criar e conectar esses componentes.

## 6. Como funciona a persistência dos dados?

O projeto possui duas implementações de repositório:

- `RepositorioMemoria`: mantém os dados em memória, sendo útil principalmente para testes.
- `RepositorioSQLite`: armazena os lançamentos em um banco de dados SQLite.

A aplicação principal utiliza SQLite, por meio do arquivo `financeiro.db`.

A persistência permite fechar e executar o programa novamente sem perder os lançamentos cadastrados.

O repositório também disponibiliza operações para adicionar, obter, listar, atualizar e consultar lançamentos por período.

A escolha do repositório é feita pela raiz de composição, sem que os casos de uso precisem conhecer os detalhes da implementação.

## 7. Como funciona a comunicação por eventos?

Foi implementado um mecanismo de publicação e inscrição de eventos (publish/subscribe).

O evento `LancamentoRegistrado` é uma estrutura imutável que contém os dados do lançamento registrado.

Após salvar um lançamento, o caso de uso `RegistrarLancamento` publica esse evento por meio do contrato `BarramentoEventos`.

O barramento em memória encaminha o evento aos manipuladores inscritos.

Foram implementados dois manipuladores independentes:

- `RegistrarAuditoria`: armazena os eventos recebidos para fins de auditoria.
- `AlertarValorElevado`: registra alertas quando o valor do lançamento é igual ou superior a R$ 1.000,00.

Os manipuladores possuem responsabilidades diferentes e podem ser testados separadamente.

O mecanismo é síncrono e funciona em memória. Portanto, os registros de auditoria e os alertas não permanecem armazenados após o encerramento do programa.

## 8. O que acontece quando um manipulador de evento falha? Existe atomicidade?

Foi adotada a decisão de **propagar a exceção** quando um manipulador falha.

Nesse caso, o barramento não esconde o erro e interrompe a execução dos manipuladores seguintes.

O lançamento é persistido antes da publicação do evento. Por isso, se um manipulador falhar, o lançamento pode continuar salvo no SQLite, mesmo que a operação retorne uma exceção.

Isso significa que não existe atomicidade entre a persistência no banco de dados e a execução dos manipuladores.

Essa decisão foi considerada adequada para o tamanho e a finalidade acadêmica do projeto. Uma solução mais avançada poderia utilizar o padrão Transactional Outbox para garantir maior confiabilidade na comunicação entre persistência e eventos.

## 9. Quais padrões foram utilizados e o que seria feito diferente ao recomeçar?

Foram utilizados três padrões de projeto principais:

**Strategy**

Utilizado para permitir a substituição de comportamentos sem modificar as classes que os utilizam.

Está presente nas estratégias de juros, descontos, frete e correção.

**Factory Method**

Utilizado para centralizar a criação de objetos, como leitores, importadores e exportadores.

Assim, a aplicação não precisa conhecer diretamente todos os detalhes de criação desses componentes.

**Decorator**

Utilizado nos exportadores por meio da classe `ExportadorComLog`.

O decorador envolve um exportador existente e acrescenta o registro de logs após uma exportação concluída, sem precisar modificar as implementações CSV e HTML.

Essa escolha permite adicionar comportamentos aos exportadores sem alterar suas classes originais.

**Padrões e alternativas não adotados**

Não foi utilizado Singleton para controlar os componentes do sistema, pois a injeção de dependências e a raiz de composição já permitem controlar sua criação e compartilhamento sem introduzir estado global.

Também não foi implementado o Transactional Outbox, pois sua complexidade seria desnecessária para a solução acadêmica atual, que utiliza um barramento em memória e comunicação síncrona.

**O que seria feito diferente ao recomeçar?**

Desde o início, a estrutura seria organizada em camadas, com contratos bem definidos e dependências direcionadas para abstrações.

Também seriam planejados desde o começo os casos de uso, a persistência, os eventos e os testes de cada componente.

Essa organização facilitaria a evolução do sistema e evitaria a necessidade de reorganizar partes do código durante o desenvolvimento.

# Interface e execução

A interface de terminal está no arquivo `main.py`.

Ela permite:

1. Cadastrar um lançamento.
2. Listar os lançamentos.
3. Gerar um relatório mensal.
0. Encerrar o sistema.