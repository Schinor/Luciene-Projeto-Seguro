Gemini, preciso que você faça uma API seguindo essa estrutura de pastas:
SISTEMA-SEGUROS/
├── Controllers/
│   ├── __init__.py
│   ├── proposta_controller.py      # Gerencia a criação e consulta de propostas
│   ├── usuario_controller.py       # Gerencia o CRUD de Usuários e Endereços
│   ├── corretor_controller.py      # Gerencia o CRUD de Corretores
│   ├── apolice_controller.py       # Gerencia a geração de apólices
│   └── consulta_controller.py    # Para consultas de planos, reembolsos, etc.
│
├── Models/
│   ├── __init__.py
│   ├── endereco.py               # Classe Endereco
│   ├── usuario.py                # Classe Usuario
│   ├── corretor.py               # Classe Corretor
│   ├── plano_seguro.py           # Classe PlanoSeguro
│   │
│   ├── seguro_auto.py            # Classe SeguroAuto
│   ├── seguro_residencial.py     # Classe SeguroResidencial
│   ├── seguro_vida.py            # Classe SeguroVida
│   ├── seguro_empresarial.py     # Classe SeguroEmpresarial
│   │
│   ├── proposta_seguro.py        # Classe PropostaSeguro (a mais complexa)
│   ├── apolice.py                # Classe Apolice
│   └── reembolso.py              # Classe Reembolso
│
├── Services/
│   ├── database.py               # Script de conexão com o BD (similar ao anterior)
│   └── criar_tabelas.py          # NOVO: Script para criar TODAS as 11 tabelas
│
├── Views/
│   ├── __init__.py
│   ├── view_proposta.py          # Página do Streamlit para criar/ver propostas
│   ├── view_usuario.py           # Página para cadastro de usuário
│   └── (outras views...)         # Outras páginas do Streamlit
│
├── EmpresaSeguros.db             # O arquivo do banco de dados SQLite
└── main.py                       # Ponto de entrada principal do Streamlit

Use as seguintes bibliotecas:
Streamlit
Pandas
SQLite3
ABC (Abstract Base Classes) 

Essas são as tabelas em SQL:

1. Tabela enderecos
Esta tabela centraliza as informações de endereço.
CREATE TABLE enderecos (
    endereco_id INT AUTO_INCREMENT PRIMARY KEY,
    cep VARCHAR(8),
    logradouro VARCHAR(255),
    numero VARCHAR(255),
    complemento VARCHAR(255),
    bairro VARCHAR(255),
    cidade VARCHAR(255),
    estado VARCHAR(255)
);

2. Tabela usuario
Armazena os dados dos usuários do sistema.
CREATE TABLE usuario (
    usuario_id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cpf BIGINT(11) NOT NULL UNIQUE,
    data_nascimento DATE,
    telefone VARCHAR(10),
    email VARCHAR(255) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    endereco_id INT,
    reset_token VARCHAR(255),
    reset_token_expiracao DATE,
    tus_code INT(10),
    nome_social VARCHAR(255),
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id)
);

3. Tabela corretor
Dados dos corretores de seguro.
CREATE TABLE corretor (
    id_corretor INT AUTO_INCREMENT PRIMARY KEY,
    nome_corretor VARCHAR(255),
    cnpj BIGINT(14) UNIQUE,
    endereco_id INT,
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id)
);

4. Tabela planos_seguro
Catálogo de planos de seguro disponíveis.
CREATE TABLE planos_seguro (
    nome_plano_id INT AUTO_INCREMENT PRIMARY KEY,
    nome_plano VARCHAR(255),
    valor_total DECIMAL(10, 2),
    valor_parcela DECIMAL(10, 2),
    detalhes VARCHAR(255)
);

5. Tabela seguro_auto
Informações específicas para seguros de automóveis.
CREATE TABLE seguro_auto (
    seguro_auto_id INT AUTO_INCREMENT PRIMARY KEY,
    placa VARCHAR(10),
    modelo VARCHAR(255),
    ano INT(5),
    endereco_id INT,
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id)
);

6. Tabela seguro_residencial
Informações específicas para seguros residenciais.
CREATE TABLE seguro_residencial (
    seguro_residencial_id INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(255),
    endereco_id INT,
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id)
);

7. Tabela seguro_vida
Informações específicas para seguros de vida.
CREATE TABLE seguro_vida (
    seguro_vida_id INT AUTO_INCREMENT PRIMARY KEY,
    atividade VARCHAR(255),
    endereco_id INT,
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id)
);

8. Tabela seguro_empresarial
Informações específicas para seguros empresariais.
CREATE TABLE seguro_empresarial (
    seguro_empresarial_id INT AUTO_INCREMENT PRIMARY KEY,
    atividade VARCHAR(255),
    endereco_id INT,
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id)
);

9. Tabela propostas_seguro
Tabela principal que armazena todas as propostas, ligando usuários, corretores e os tipos de seguro.
CREATE TABLE propostas_seguro (
    propostas_seguro_id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    endereco_id INT,
    seguro_auto_id INT,
    seguro_residencial_id INT,
    seguro_empresarial_id INT,
    seguro_vida_id INT,
    corretor_id INT,
    nome_plano VARCHAR(255),
    valor_parcela DECIMAL(10, 2),
    num_parcela INT(12),
    reembolso_franquia_max VARCHAR(255),
    data_proposta DATE,
    forma_pagamento VARCHAR(255),
    numero_de_parcelas INT(12),
    status_aprovacao BOOLEAN,
    numero_apolice BOOLEAN,
    vigencia_inicio DATE,
    vigencia_fim DATE,
    valor_total_pago DECIMAL(10, 2),
    cobertura_limite DECIMAL(10, 2),
    cobertura_premio DECIMAL(10, 2),
    valor_total_liquido DECIMAL(10, 2),
    valor_iof DECIMAL(10, 2),
    
    FOREIGN KEY (usuario_id) REFERENCES usuario(usuario_id),
    FOREIGN KEY (endereco_id) REFERENCES enderecos(endereco_id),
    FOREIGN KEY (seguro_auto_id) REFERENCES seguro_auto(seguro_auto_id),
    FOREIGN KEY (seguro_residencial_id) REFERENCES seguro_residencial(seguro_residencial_id),
    FOREIGN KEY (seguro_empresarial_id) REFERENCES seguro_empresarial(seguro_empresarial_id),
    FOREIGN KEY (seguro_vida_id) REFERENCES seguro_vida(seguro_vida_id),
    FOREIGN KEY (corretor_id) REFERENCES corretor(id_corretor)
);
10. Tabela apolice
Armazena as apólices geradas a partir de uma proposta aprovada.

CREATE TABLE apolice (
    apolice_id INT AUTO_INCREMENT PRIMARY KEY,
    proposta_id INT,
    FOREIGN KEY (proposta_id) REFERENCES propostas_seguro(propostas_seguro_id)
);

11. Tabela reembolso
Registros de pedidos de reembolso.
CREATE TABLE reembolso (
    reembolso_id INT AUTO_INCREMENT PRIMARY KEY,
    seguro_auto_id INT,
    nome_plano_id INT,
    valor DECIMAL(10, 2),
    
    FOREIGN KEY (seguro_auto_id) REFERENCES seguro_auto(seguro_auto_id),
    FOREIGN KEY (nome_plano_id) REFERENCES planos_seguro(nome_plano_id)
);