# Fundamentos de Segurança

## Conceitos Base
- **Vulnerabilidade:** é uma falha ou fraqueza no código, na configuração ou no sistema que deixa uma porta aberta para problemas
- **Ameaça:** é quem ou o que pode se aproveitar dessa fraqueza (como um atacante tentando invadir o login).
- **Risco:** é a chance de isso acontecer combinada com o tamanho do prejuízo se der errado.

## Tríade CIA
- **Confidencialidade:** só quem tem permissão vê os dados.
- **Integridade:** os dados não são alterados sem autorização.
- **Disponibilidade:** o sistema continua no ar quando precisa ser usado.

## Boas Práticas
- Banco de dados / SQL: Sempre usar consultas parametrizadas em vez de juntar texto do usuário direto no comando SQL.
- Senhas ou acessos: usar o princípio do menor privilégio e nunca guardar senhas em texto puro.
- Manter o sistema seguro: manter o sistema operacional e os programas sempre atualizados para corrigir falhas já conhecidas.