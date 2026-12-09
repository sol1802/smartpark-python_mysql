🚗 SmartPark — Sistema de Controle de Estacionamento
Sistema de gerenciamento de estacionamento desenvolvido em Python e integrado ao banco de dados MySQL via terminal. O projeto controla o fluxo de entrada e saída de veículos, monitora vagas em tempo real, calcula tarifas e armazena todas as movimentações e dados financeiros de forma permanente no banco de dados.

📋 Funcionalidades
Registrar entrada de veículo (RF01): Verifica disponibilidade de vagas e registra a entrada no banco de dados.
Registrar saída de veículo (RF02): Valida o tempo de permanência, calcula o valor a pagar e atualiza o faturamento.
Consultar vagas disponíveis (RF03): Exibe capacidade total, vagas ocupadas, disponíveis e taxa de ocupação (%).
Consultar faturamento (RF04): Mostra total arrecadado, quantidade de saídas e ticket médio por veículo.
Relatório de movimentações (RF05): Apresenta um resumo geral das operações realizadas.
Consultar tabela de preços (RF06): Simula valores de cobrança de 1 a 5 horas.
Encerrar sistema (RF07): Finaliza a execução de forma controlada exibindo o resumo final.

⚙️ Configurações do Estacionamento
Capacidade máxima: 20 vagas
Tarifa por hora: R$ 5,00
Horário de funcionamento: 06h às 22h
Permanência mínima cobrada: 1 hora

📁 Estrutura do Projeto
smartpark-python_mysql/
├── main.py # Menu principal e controle de execução
├── movimentacao.py # Regras de entrada e saída de veículos
├── financeiro.py # Cálculos de cobrança e faturamento
├── relatorios.py # Exibição de relatórios operacionais
├── config.py # Constantes e credenciais de acesso ao MySQL
├── README.md # Documentação e instruções do projeto
└── .gitignore # Configuração de arquivos ignorados pelo Git

💻 Como Configurar e Executar pelo PyCharm
1. Abrir o projeto
Abra o PyCharm e vá em File > Open.
Selecione a pasta smartpark-python_mysql e aguarde o carregamento do ambiente.
2. Instalar o conector do MySQL
No menu superior do PyCharm, acesse File > Settings (no macOS: PyCharm > Settings).
No menu lateral esquerdo, expanda Project: smartpark-python_mysql e clique em Python Interpreter.
Clique no ícone +(Install) no topo da lista de pacotes.
Pesquise por mysql-connector-python, selecione o pacote e clique em Install Package.
Aguarde a instalação concluir e clique em OK.
3. Configurar as credenciais no config.py
No painel lateral esquerdo (Project), abra o arquivo config.py.
Atualize as constantes de conexão com os dados do seu MySQL local:
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "sua_senha_aqui",
    "database": "smartpark_db"
}
4. Executar o sistema
Abra o arquivo main.py no editor.
Clique com o botão direito dentro do código e escolha Run 'main' (ou clique no botão verde ▶️ no canto superior direito).
Utilize o menu interativo no console inferior do PyCharm para operar o sistema.

👥 Integrantes da Equipe
𝘽𝙚𝙖𝙩𝙧𝙞𝙯 𝘽𝙖𝙧𝙗𝙤𝙨𝙖 𝙂𝙖𝙧𝙘𝙞𝙖 𝙙𝙚 𝙈𝙚𝙙𝙚𝙞𝙧𝙤𝙨
𝙀𝙫𝙚𝙡𝙡𝙮𝙣 𝙄𝙖𝙨𝙢𝙞𝙣 𝙉𝙤𝙗𝙧𝙚𝙜𝙖 𝘼𝙧𝙖𝙪𝙟𝙤
𝙇𝙪𝙞𝙨 𝙁𝙚𝙡𝙞𝙥𝙚 𝘾𝙖𝙧𝙙𝙤𝙨𝙤 𝙎𝙤𝙖𝙧𝙚𝙨

